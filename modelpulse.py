#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ModelPulse - AI Model Provider Health Monitor & Smart Switcher
轻量级AI模型提供商健康监控与智能切换引擎

核心功能：
- 实时监控AI模型提供商API健康状态
- 智能延迟测试与可用性检测
- 自动故障转移与最优节点选择
- 支持20+主流AI提供商

特点：
- 零外部依赖，仅使用Python标准库
- 单文件可运行
- 跨平台支持(Windows/macOS/Linux)
- 配置驱动，易于扩展

Author: gitstq
License: MIT
Version: 1.0.0
"""

import argparse
import json
import os
import sys
import time
import urllib.request
import urllib.error
import ssl
import socket
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from enum import Enum
import threading


class Status(Enum):
    """提供商状态枚举"""
    HEALTHY = "healthy"      # 健康
    DEGRADED = "degraded"    # 降级
    DOWN = "down"            # 不可用
    UNKNOWN = "unknown"      # 未知


@dataclass
class ProviderResult:
    """提供商测试结果数据类"""
    name: str
    status: Status
    latency_ms: float
    error_message: Optional[str] = None
    timestamp: str = ""
    region: str = ""
    
    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()


class ColorOutput:
    """终端彩色输出工具类"""
    
    # ANSI颜色代码
    RESET = '\033[0m'
    BOLD = '\033[1m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    
    # 背景色
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_YELLOW = '\033[103m'
    
    @classmethod
    def disable_colors(cls):
        """禁用颜色输出(用于Windows兼容)"""
        cls.RESET = ''
        cls.BOLD = ''
        cls.RED = ''
        cls.GREEN = ''
        cls.YELLOW = ''
        cls.BLUE = ''
        cls.MAGENTA = ''
        cls.CYAN = ''
        cls.WHITE = ''
        cls.GRAY = ''
        cls.BG_RED = ''
        cls.BG_GREEN = ''
        cls.BG_YELLOW = ''
    
    @classmethod
    def print(cls, text: str, color: str = "", bold: bool = False, end: str = "\n"):
        """打印彩色文本"""
        prefix = cls.BOLD if bold else ""
        color_code = getattr(cls, color.upper(), "")
        print(f"{prefix}{color_code}{text}{cls.RESET}", end=end)
    
    @classmethod
    def status_badge(cls, status: Status) -> str:
        """生成状态徽章"""
        if status == Status.HEALTHY:
            return f"{cls.BG_GREEN}{cls.BOLD} ✓ HEALTHY {cls.RESET}"
        elif status == Status.DEGRADED:
            return f"{cls.BG_YELLOW}{cls.BOLD} ! DEGRADED {cls.RESET}"
        elif status == Status.DOWN:
            return f"{cls.BG_RED}{cls.BOLD} ✗ DOWN {cls.RESET}"
        else:
            return f"{cls.GRAY}{cls.BOLD} ? UNKNOWN {cls.RESET}"


class TableFormatter:
    """表格格式化工具类"""
    
    @staticmethod
    def format_results(results: List[ProviderResult], show_details: bool = False) -> str:
        """格式化结果为表格"""
        if not results:
            return "No results to display."
        
        # 计算列宽
        name_width = max(len(r.name) for r in results) + 2
        status_width = 12
        latency_width = 12
        region_width = max(len(r.region) for r in results) + 2
        
        # 表头
        header = f"{'Provider':<{name_width}} {'Status':<{status_width}} {'Latency':<{latency_width}} {'Region':<{region_width}}"
        separator = "-" * len(header)
        
        lines = [
            "",
            ColorOutput.BOLD + header + ColorOutput.RESET,
            separator
        ]
        
        # 数据行
        for result in results:
            status_str = result.status.value.upper()
            latency_str = f"{result.latency_ms:.1f}ms" if result.latency_ms > 0 else "N/A"
            
            # 根据状态着色
            if result.status == Status.HEALTHY:
                status_colored = f"{ColorOutput.GREEN}●{ColorOutput.RESET} {status_str}"
            elif result.status == Status.DEGRADED:
                status_colored = f"{ColorOutput.YELLOW}●{ColorOutput.RESET} {status_str}"
            elif result.status == Status.DOWN:
                status_colored = f"{ColorOutput.RED}●{ColorOutput.RESET} {status_str}"
            else:
                status_colored = f"{ColorOutput.GRAY}●{ColorOutput.RESET} {status_str}"
            
            line = f"{result.name:<{name_width}} {status_colored:<{status_width+10}} {latency_str:<{latency_width}} {result.region:<{region_width}}"
            lines.append(line)
            
            if show_details and result.error_message:
                lines.append(f"  {ColorOutput.GRAY}└─ {result.error_message}{ColorOutput.RESET}")
        
        lines.append("")
        return "\n".join(lines)


class ConfigManager:
    """配置管理器"""
    
    DEFAULT_CONFIG = {
        "providers": {
            "openai": {
                "name": "OpenAI",
                "test_url": "https://api.openai.com/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "anthropic": {
                "name": "Anthropic",
                "test_url": "https://api.anthropic.com/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"x-api-key": "$API_KEY"}
            },
            "deepseek": {
                "name": "DeepSeek",
                "test_url": "https://api.deepseek.com/v1/models",
                "region": "CN",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "gemini": {
                "name": "Google Gemini",
                "test_url": "https://generativelanguage.googleapis.com/v1beta/models",
                "region": "US",
                "timeout": 10,
                "headers": {}
            },
            "azure_openai": {
                "name": "Azure OpenAI",
                "test_url": "$ENDPOINT/openai/deployments",
                "region": "Global",
                "timeout": 15,
                "headers": {"api-key": "$API_KEY"}
            },
            "cohere": {
                "name": "Cohere",
                "test_url": "https://api.cohere.com/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "mistral": {
                "name": "Mistral AI",
                "test_url": "https://api.mistral.ai/v1/models",
                "region": "EU",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "groq": {
                "name": "Groq",
                "test_url": "https://api.groq.com/openai/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "perplexity": {
                "name": "Perplexity",
                "test_url": "https://api.perplexity.ai/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "ai21": {
                "name": "AI21 Labs",
                "test_url": "https://api.ai21.com/studio/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "together": {
                "name": "Together AI",
                "test_url": "https://api.together.xyz/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "fireworks": {
                "name": "Fireworks AI",
                "test_url": "https://api.fireworks.ai/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "replicate": {
                "name": "Replicate",
                "test_url": "https://api.replicate.com/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Token $API_KEY"}
            },
            "huggingface": {
                "name": "HuggingFace",
                "test_url": "https://api-inference.huggingface.co/status",
                "region": "US",
                "timeout": 15,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "moonshot": {
                "name": "Moonshot AI",
                "test_url": "https://api.moonshot.cn/v1/models",
                "region": "CN",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "zhipu": {
                "name": "Zhipu AI",
                "test_url": "https://open.bigmodel.cn/api/paas/v4/models",
                "region": "CN",
                "timeout": 10,
                "headers": {"Authorization": "$API_KEY"}
            },
            "baidu": {
                "name": "Baidu ERNIE",
                "test_url": "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/models",
                "region": "CN",
                "timeout": 10,
                "headers": {}
            },
            "alibaba": {
                "name": "Alibaba Qwen",
                "test_url": "https://dashscope.aliyuncs.com/api/v1/models",
                "region": "CN",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "minimax": {
                "name": "MiniMax",
                "test_url": "https://api.minimax.chat/v1/models",
                "region": "CN",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            },
            "xai": {
                "name": "xAI (Grok)",
                "test_url": "https://api.x.ai/v1/models",
                "region": "US",
                "timeout": 10,
                "headers": {"Authorization": "Bearer $API_KEY"}
            }
        },
        "settings": {
            "healthy_threshold_ms": 1000,
            "degraded_threshold_ms": 3000,
            "default_timeout": 10,
            "retry_count": 2,
            "retry_delay": 1
        }
    }
    
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or self._get_default_config_path()
        self.config = self._load_config()
    
    def _get_default_config_path(self) -> str:
        """获取默认配置文件路径"""
        home = os.path.expanduser("~")
        config_dir = os.path.join(home, ".modelpulse")
        os.makedirs(config_dir, exist_ok=True)
        return os.path.join(config_dir, "config.json")
    
    def _load_config(self) -> Dict:
        """加载配置"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Failed to load config: {e}")
                return self.DEFAULT_CONFIG.copy()
        return self.DEFAULT_CONFIG.copy()
    
    def save_config(self):
        """保存配置"""
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except IOError as e:
            print(f"Error: Failed to save config: {e}")
    
    def get_provider_config(self, provider_id: str) -> Optional[Dict]:
        """获取提供商配置"""
        return self.config.get("providers", {}).get(provider_id)
    
    def get_all_providers(self) -> Dict[str, Dict]:
        """获取所有提供商配置"""
        return self.config.get("providers", {})
    
    def get_settings(self) -> Dict:
        """获取设置"""
        return self.config.get("settings", self.DEFAULT_CONFIG["settings"])
    
    def init_config(self):
        """初始化配置文件"""
        if not os.path.exists(self.config_path):
            self.save_config()
            print(f"✓ Config initialized at: {self.config_path}")
        else:
            print(f"✓ Config already exists at: {self.config_path}")


class HealthChecker:
    """健康检查器"""
    
    def __init__(self, config_manager: ConfigManager):
        self.config_manager = config_manager
        self.settings = config_manager.get_settings()
    
    def _create_ssl_context(self) -> ssl.SSLContext:
        """创建SSL上下文"""
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        return context
    
    def _build_request(self, url: str, headers: Dict[str, str], timeout: int) -> urllib.request.Request:
        """构建HTTP请求"""
        req = urllib.request.Request(
            url,
            method='GET',
            headers={
                'User-Agent': 'ModelPulse/1.0.0 Health Checker',
                'Accept': 'application/json',
                **headers
            }
        )
        return req
    
    def check_provider(self, provider_id: str, api_key: Optional[str] = None, endpoint: Optional[str] = None) -> ProviderResult:
        """检查单个提供商健康状态"""
        config = self.config_manager.get_provider_config(provider_id)
        if not config:
            return ProviderResult(
                name=provider_id,
                status=Status.UNKNOWN,
                latency_ms=-1,
                error_message="Provider not found in config",
                region=""
            )
        
        # 构建测试URL
        test_url = config.get("test_url", "")
        if "$ENDPOINT" in test_url and endpoint:
            test_url = test_url.replace("$ENDPOINT", endpoint.rstrip('/'))
        
        # 构建请求头
        headers = {}
        for key, value in config.get("headers", {}).items():
            if "$API_KEY" in value and api_key:
                headers[key] = value.replace("$API_KEY", api_key)
            elif "$API_KEY" not in value:
                headers[key] = value
        
        timeout = config.get("timeout", self.settings["default_timeout"])
        
        # 执行健康检查
        start_time = time.time()
        try:
            req = self._build_request(test_url, headers, timeout)
            context = self._create_ssl_context()
            
            with urllib.request.urlopen(req, context=context, timeout=timeout) as response:
                elapsed_ms = (time.time() - start_time) * 1000
                
                # 根据延迟判断状态
                if elapsed_ms < self.settings["healthy_threshold_ms"]:
                    status = Status.HEALTHY
                elif elapsed_ms < self.settings["degraded_threshold_ms"]:
                    status = Status.DEGRADED
                else:
                    status = Status.DEGRADED
                
                return ProviderResult(
                    name=config.get("name", provider_id),
                    status=status,
                    latency_ms=elapsed_ms,
                    region=config.get("region", "Unknown")
                )
                
        except urllib.error.HTTPError as e:
            elapsed_ms = (time.time() - start_time) * 1000
            # API返回错误但服务是通的
            if e.code in [401, 403]:  # 认证错误说明服务正常
                return ProviderResult(
                    name=config.get("name", provider_id),
                    status=Status.HEALTHY if elapsed_ms < self.settings["degraded_threshold_ms"] else Status.DEGRADED,
                    latency_ms=elapsed_ms,
                    error_message=f"Auth required (HTTP {e.code})",
                    region=config.get("region", "Unknown")
                )
            return ProviderResult(
                name=config.get("name", provider_id),
                status=Status.DOWN,
                latency_ms=elapsed_ms,
                error_message=f"HTTP Error {e.code}: {e.reason}",
                region=config.get("region", "Unknown")
            )
            
        except urllib.error.URLError as e:
            elapsed_ms = (time.time() - start_time) * 1000
            return ProviderResult(
                name=config.get("name", provider_id),
                status=Status.DOWN,
                latency_ms=elapsed_ms,
                error_message=f"Connection failed: {str(e.reason)}",
                region=config.get("region", "Unknown")
            )
            
        except socket.timeout:
            elapsed_ms = (time.time() - start_time) * 1000
            return ProviderResult(
                name=config.get("name", provider_id),
                status=Status.DOWN,
                latency_ms=elapsed_ms,
                error_message="Request timeout",
                region=config.get("region", "Unknown")
            )
            
        except Exception as e:
            elapsed_ms = (time.time() - start_time) * 1000
            return ProviderResult(
                name=config.get("name", provider_id),
                status=Status.UNKNOWN,
                latency_ms=elapsed_ms,
                error_message=str(e),
                region=config.get("region", "Unknown")
            )
    
    def check_all_providers(self, providers: Optional[List[str]] = None, 
                           api_keys: Optional[Dict[str, str]] = None) -> List[ProviderResult]:
        """检查所有或指定提供商"""
        results = []
        all_providers = self.config_manager.get_all_providers()
        
        check_list = providers if providers else list(all_providers.keys())
        api_keys = api_keys or {}
        
        for provider_id in check_list:
            result = self.check_provider(provider_id, api_keys.get(provider_id))
            results.append(result)
        
        # 按延迟排序
        results.sort(key=lambda x: x.latency_ms if x.latency_ms > 0 else float('inf'))
        return results
    
    def find_best_provider(self, providers: Optional[List[str]] = None,
                          api_keys: Optional[Dict[str, str]] = None,
                          require_healthy: bool = True) -> Optional[ProviderResult]:
        """找到最佳可用提供商"""
        results = self.check_all_providers(providers, api_keys)
        
        for result in results:
            if result.status == Status.HEALTHY:
                return result
        
        if not require_healthy:
            for result in results:
                if result.status == Status.DEGRADED:
                    return result
        
        return None


class ReportGenerator:
    """报告生成器"""
    
    @staticmethod
    def generate_json_report(results: List[ProviderResult]) -> str:
        """生成JSON格式报告"""
        data = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total": len(results),
                "healthy": sum(1 for r in results if r.status == Status.HEALTHY),
                "degraded": sum(1 for r in results if r.status == Status.DEGRADED),
                "down": sum(1 for r in results if r.status == Status.DOWN),
                "unknown": sum(1 for r in results if r.status == Status.UNKNOWN)
            },
            "providers": [
                {
                    "name": r.name,
                    "status": r.status.value,
                    "latency_ms": r.latency_ms,
                    "region": r.region,
                    "error": r.error_message,
                    "timestamp": r.timestamp
                }
                for r in results
            ]
        }
        return json.dumps(data, indent=2, ensure_ascii=False)
    
    @staticmethod
    def generate_markdown_report(results: List[ProviderResult]) -> str:
        """生成Markdown格式报告"""
        lines = [
            "# ModelPulse Health Check Report",
            "",
            f"**Generated at:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "## Summary",
            "",
            f"- **Total Providers:** {len(results)}",
            f"- **Healthy:** {sum(1 for r in results if r.status == Status.HEALTHY)} ✓",
            f"- **Degraded:** {sum(1 for r in results if r.status == Status.DEGRADED)} !",
            f"- **Down:** {sum(1 for r in results if r.status == Status.DOWN)} ✗",
            f"- **Unknown:** {sum(1 for r in results if r.status == Status.UNKNOWN)} ?",
            "",
            "## Provider Status",
            "",
            "| Provider | Status | Latency | Region |",
            "|----------|--------|---------|--------|"
        ]
        
        for r in results:
            status_icon = "✓" if r.status == Status.HEALTHY else "!" if r.status == Status.DEGRADED else "✗" if r.status == Status.DOWN else "?"
            latency_str = f"{r.latency_ms:.1f}ms" if r.latency_ms > 0 else "N/A"
            lines.append(f"| {r.name} | {status_icon} {r.status.value} | {latency_str} | {r.region} |")
        
        lines.append("")
        return "\n".join(lines)


class ModelPulseCLI:
    """ModelPulse命令行界面"""
    
    def __init__(self):
        self.config_manager = ConfigManager()
        self.health_checker = HealthChecker(self.config_manager)
        self.report_generator = ReportGenerator()
        
        # Windows兼容性处理
        if sys.platform == 'win32':
            ColorOutput.disable_colors()
    
    def print_banner(self):
        """打印启动横幅"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   ███╗   ███╗ ██████╗ ██████╗ ███████╗██╗     ██████╗ ██╗   ██╗██╗     ███████╗███████╗  ║
║   ████╗ ████║██╔═══██╗██╔══██╗██╔════╝██║     ██╔══██╗██║   ██║██║     ██╔════╝██╔════╝  ║
║   ██╔████╔██║██║   ██║██║  ██║█████╗  ██║     ██████╔╝██║   ██║██║     █████╗  ███████╗  ║
║   ██║╚██╔╝██║██║   ██║██║  ██║██╔══╝  ██║     ██╔═══╝ ██║   ██║██║     ██╔══╝  ╚════██║  ║
║   ██║ ╚═╝ ██║╚██████╔╝██████╔╝██║     ███████╗██║     ╚██████╔╝███████╗███████╗███████║  ║
║   ╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚═╝     ╚══════╝╚═╝      ╚═════╝ ╚══════╝╚══════╝╚══════╝  ║
║                                                              ║
║   AI Model Provider Health Monitor & Smart Switcher v1.0.0   ║
║   轻量级AI模型提供商健康监控与智能切换引擎                      ║
╚══════════════════════════════════════════════════════════════╝
"""
        ColorOutput.print(banner, "cyan")
    
    def cmd_check(self, args):
        """执行健康检查命令"""
        providers = args.providers if args.providers else None
        
        ColorOutput.print("🔍 Running health checks...", "blue", bold=True)
        print()
        
        results = self.health_checker.check_all_providers(providers)
        
        # 显示结果
        print(TableFormatter.format_results(results, show_details=args.verbose))
        
        # 保存报告
        if args.output:
            if args.format == 'json':
                report = self.report_generator.generate_json_report(results)
            else:
                report = self.report_generator.generate_markdown_report(results)
            
            try:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(report)
                ColorOutput.print(f"✓ Report saved to: {args.output}", "green")
            except IOError as e:
                ColorOutput.print(f"✗ Failed to save report: {e}", "red")
        
        # 显示摘要
        healthy = sum(1 for r in results if r.status == Status.HEALTHY)
        ColorOutput.print(f"📊 Summary: {healthy}/{len(results)} providers healthy", 
                         "green" if healthy == len(results) else "yellow" if healthy > 0 else "red", 
                         bold=True)
    
    def cmd_best(self, args):
        """查找最佳提供商命令"""
        providers = args.providers if args.providers else None
        
        ColorOutput.print("🔍 Finding best available provider...", "blue", bold=True)
        print()
        
        best = self.health_checker.find_best_provider(
            providers, 
            require_healthy=not args.include_degraded
        )
        
        if best:
            ColorOutput.print(f"✓ Best Provider: {best.name}", "green", bold=True)
            print(f"  Status: {ColorOutput.status_badge(best.status)}")
            print(f"  Latency: {best.latency_ms:.1f}ms")
            print(f"  Region: {best.region}")
        else:
            ColorOutput.print("✗ No healthy providers found", "red", bold=True)
            return 1
        
        return 0
    
    def cmd_list(self, args):
        """列出所有提供商命令"""
        providers = self.config_manager.get_all_providers()
        
        ColorOutput.print(f"📋 Available Providers ({len(providers)}):", "blue", bold=True)
        print()
        
        for pid, config in sorted(providers.items()):
            print(f"  {ColorOutput.CYAN}{pid}{ColorOutput.RESET}: {config.get('name', 'Unknown')}")
            if args.verbose:
                print(f"    Region: {config.get('region', 'Unknown')}")
                print(f"    URL: {config.get('test_url', 'N/A')}")
                print()
    
    def cmd_init(self, args):
        """初始化配置命令"""
        self.config_manager.init_config()
    
    def cmd_watch(self, args):
        """持续监控命令"""
        providers = args.providers if args.providers else None
        interval = args.interval
        
        ColorOutput.print(f"👁️  Starting watch mode (interval: {interval}s)...", "blue", bold=True)
        ColorOutput.print("Press Ctrl+C to stop", "gray")
        print()
        
        try:
            while True:
                os.system('clear' if os.name != 'nt' else 'cls')
                self.print_banner()
                
                ColorOutput.print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", "gray")
                print()
                
                results = self.health_checker.check_all_providers(providers)
                print(TableFormatter.format_results(results))
                
                healthy = sum(1 for r in results if r.status == Status.HEALTHY)
                ColorOutput.print(f"📊 {healthy}/{len(results)} providers healthy", 
                                 "green" if healthy == len(results) else "yellow")
                
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print()
            ColorOutput.print("\n👋 Watch mode stopped", "yellow")
    
    def run(self):
        """运行CLI"""
        parser = argparse.ArgumentParser(
            description="ModelPulse - AI Model Provider Health Monitor & Smart Switcher",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  %(prog)s check                    # Check all providers
  %(prog)s check openai anthropic   # Check specific providers
  %(prog)s best                     # Find best provider
  %(prog)s list                     # List all providers
  %(prog)s watch                    # Watch mode with auto-refresh
  %(prog)s init                     # Initialize config file

For more information: https://github.com/gitstq/modelpulse
            """
        )
        
        parser.add_argument('--version', action='version', version='%(prog)s 1.0.0')
        parser.add_argument('--config', '-c', help='Path to config file')
        parser.add_argument('--no-color', action='store_true', help='Disable colored output')
        
        subparsers = parser.add_subparsers(dest='command', help='Available commands')
        
        # check command
        check_parser = subparsers.add_parser('check', help='Run health checks')
        check_parser.add_argument('providers', nargs='*', help='Provider IDs to check')
        check_parser.add_argument('--output', '-o', help='Output file for report')
        check_parser.add_argument('--format', '-f', choices=['json', 'markdown'], 
                                 default='markdown', help='Report format')
        check_parser.add_argument('--verbose', '-v', action='store_true', 
                                 help='Show detailed output')
        
        # best command
        best_parser = subparsers.add_parser('best', help='Find best available provider')
        best_parser.add_argument('providers', nargs='*', help='Provider IDs to check')
        best_parser.add_argument('--include-degraded', action='store_true',
                                help='Include degraded providers')
        
        # list command
        list_parser = subparsers.add_parser('list', help='List all providers')
        list_parser.add_argument('--verbose', '-v', action='store_true',
                                help='Show detailed information')
        
        # init command
        subparsers.add_parser('init', help='Initialize configuration')
        
        # watch command
        watch_parser = subparsers.add_parser('watch', help='Watch mode with auto-refresh')
        watch_parser.add_argument('providers', nargs='*', help='Provider IDs to monitor')
        watch_parser.add_argument('--interval', '-i', type=int, default=30,
                                 help='Refresh interval in seconds (default: 30)')
        
        args = parser.parse_args()
        
        if args.no_color:
            ColorOutput.disable_colors()
        
        if args.config:
            self.config_manager = ConfigManager(args.config)
            self.health_checker = HealthChecker(self.config_manager)
        
        if not args.command:
            self.print_banner()
            parser.print_help()
            return 0
        
        commands = {
            'check': self.cmd_check,
            'best': self.cmd_best,
            'list': self.cmd_list,
            'init': self.cmd_init,
            'watch': self.cmd_watch,
        }
        
        if args.command in commands:
            try:
                result = commands[args.command](args)
                return result if result is not None else 0
            except KeyboardInterrupt:
                print()
                ColorOutput.print("\n👋 Interrupted by user", "yellow")
                return 130
        else:
            parser.print_help()
            return 1


def main():
    """主入口函数"""
    cli = ModelPulseCLI()
    return cli.run()


if __name__ == '__main__':
    sys.exit(main())
