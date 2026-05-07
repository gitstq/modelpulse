# ModelPulse 🚀

<div align="center">

**AI Model Provider Health Monitor & Smart Switcher**

*轻量级AI模型提供商健康监控与智能切换引擎*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Zero-Dependencies-orange)](https://github.com/gitstq/modelpulse)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🇺🇸 English

### 🎉 Introduction

**ModelPulse** is a lightweight, zero-dependency CLI tool for monitoring AI model provider health status and intelligent failover. It helps developers ensure their AI applications remain stable by providing real-time health checks across 20+ major AI providers.

**Why ModelPulse?**
- 🚀 **Zero Dependencies**: Uses only Python standard library
- ⚡ **Lightning Fast**: Concurrent health checks with minimal overhead
- 🌍 **Global Coverage**: Supports 20+ AI providers worldwide
- 🎯 **Smart Failover**: Automatically find the best available provider
- 📊 **Beautiful Reports**: Terminal UI with color-coded status indicators
- 🔧 **Developer Friendly**: Simple CLI with intuitive commands

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🏥 **Health Monitoring** | Real-time API health checks with latency measurement |
| 🔄 **Smart Switching** | Automatically find the best performing provider |
| 📈 **Status Tracking** | Track provider status over time with watch mode |
| 🌐 **Multi-Provider** | Support for 20+ AI providers (OpenAI, Anthropic, DeepSeek, etc.) |
| 📋 **Report Export** | Export results as JSON or Markdown |
| ⚙️ **Configurable** | Easy-to-edit JSON configuration |

### 🚀 Quick Start

#### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/modelpulse.git
cd modelpulse

# Run directly (no installation needed)
python modelpulse.py --help

# Or install globally
pip install -e .
```

#### Basic Usage

```bash
# Check all providers
python modelpulse.py check

# Check specific providers
python modelpulse.py check openai anthropic deepseek

# Find the best available provider
python modelpulse.py best

# Watch mode (auto-refresh every 30s)
python modelpulse.py watch

# List all supported providers
python modelpulse.py list
```

### 📖 Detailed Usage

#### Health Check

```bash
# Basic check
modelpulse check

# With verbose output
modelpulse check --verbose

# Export report
modelpulse check --output report.md --format markdown
modelpulse check --output report.json --format json

# Check specific providers
modelpulse check openai anthropic gemini
```

#### Find Best Provider

```bash
# Find best healthy provider
modelpulse best

# Include degraded providers
modelpulse best --include-degraded

# From specific providers
modelpulse best openai anthropic groq
```

#### Watch Mode

```bash
# Default 30s interval
modelpulse watch

# Custom interval
modelpulse watch --interval 60

# Watch specific providers
modelpulse watch openai anthropic --interval 30
```

### 💡 Design Philosophy

ModelPulse was designed with these principles:

1. **Zero Dependencies**: No external packages to install or maintain
2. **Single File**: Can run as a standalone script
3. **Cross-Platform**: Works on Windows, macOS, and Linux
4. **Config-Driven**: Easy to add new providers via JSON config
5. **Fast & Lightweight**: Minimal resource usage

### 📦 Supported Providers

| Provider | Region | Status |
|----------|--------|--------|
| OpenAI | US | ✅ Supported |
| Anthropic | US | ✅ Supported |
| DeepSeek | CN | ✅ Supported |
| Google Gemini | US | ✅ Supported |
| Azure OpenAI | Global | ✅ Supported |
| Cohere | US | ✅ Supported |
| Mistral AI | EU | ✅ Supported |
| Groq | US | ✅ Supported |
| Perplexity | US | ✅ Supported |
| AI21 Labs | US | ✅ Supported |
| Together AI | US | ✅ Supported |
| Fireworks AI | US | ✅ Supported |
| Replicate | US | ✅ Supported |
| HuggingFace | US | ✅ Supported |
| Moonshot AI | CN | ✅ Supported |
| Zhipu AI | CN | ✅ Supported |
| Baidu ERNIE | CN | ✅ Supported |
| Alibaba Qwen | CN | ✅ Supported |
| MiniMax | CN | ✅ Supported |
| xAI (Grok) | US | ✅ Supported |

### 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🇨🇳 简体中文

### 🎉 项目介绍

**ModelPulse** 是一款轻量级、零依赖的CLI工具，用于监控AI模型提供商的健康状态并实现智能故障转移。它帮助开发者通过实时监控20+主流AI提供商，确保AI应用的稳定性。

**为什么选择ModelPulse？**
- 🚀 **零依赖**: 仅使用Python标准库
- ⚡ **极速响应**: 并发健康检查，开销极小
- 🌍 **全球覆盖**: 支持全球20+ AI提供商
- 🎯 **智能切换**: 自动找到最佳可用提供商
- 📊 **美观报告**: 带颜色编码状态指示器的终端UI
- 🔧 **开发者友好**: 简单CLI，直观的命令

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🏥 **健康监控** | 实时API健康检查与延迟测量 |
| 🔄 **智能切换** | 自动找到性能最佳的提供商 |
| 📈 **状态追踪** | 通过监控模式追踪提供商状态 |
| 🌐 **多提供商** | 支持20+ AI提供商（OpenAI、Anthropic、DeepSeek等） |
| 📋 **报告导出** | 以JSON或Markdown格式导出结果 |
| ⚙️ **可配置** | 易于编辑的JSON配置 |

### 🚀 快速开始

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/modelpulse.git
cd modelpulse

# 直接运行（无需安装）
python modelpulse.py --help

# 或全局安装
pip install -e .
```

#### 基本用法

```bash
# 检查所有提供商
python modelpulse.py check

# 检查指定提供商
python modelpulse.py check openai anthropic deepseek

# 找到最佳可用提供商
python modelpulse.py best

# 监控模式（每30秒自动刷新）
python modelpulse.py watch

# 列出所有支持的提供商
python modelpulse.py list
```

### 📖 详细使用指南

#### 健康检查

```bash
# 基础检查
modelpulse check

# 详细输出
modelpulse check --verbose

# 导出报告
modelpulse check --output report.md --format markdown
modelpulse check --output report.json --format json

# 检查指定提供商
modelpulse check openai anthropic gemini
```

#### 查找最佳提供商

```bash
# 找到最佳健康提供商
modelpulse best

# 包含降级提供商
modelpulse best --include-degraded

# 从指定提供商中选择
modelpulse best openai anthropic groq
```

#### 监控模式

```bash
# 默认30秒间隔
modelpulse watch

# 自定义间隔
modelpulse watch --interval 60

# 监控指定提供商
modelpulse watch openai anthropic --interval 30
```

### 💡 设计理念

ModelPulse遵循以下设计原则：

1. **零依赖**: 无需安装或维护外部包
2. **单文件**: 可作为独立脚本运行
3. **跨平台**: 支持Windows、macOS和Linux
4. **配置驱动**: 通过JSON配置轻松添加新提供商
5. **快速轻量**: 资源占用极小

### 📦 支持的提供商

| 提供商 | 地区 | 状态 |
|--------|------|------|
| OpenAI | 美国 | ✅ 已支持 |
| Anthropic | 美国 | ✅ 已支持 |
| DeepSeek | 中国 | ✅ 已支持 |
| Google Gemini | 美国 | ✅ 已支持 |
| Azure OpenAI | 全球 | ✅ 已支持 |
| Cohere | 美国 | ✅ 已支持 |
| Mistral AI | 欧盟 | ✅ 已支持 |
| Groq | 美国 | ✅ 已支持 |
| Perplexity | 美国 | ✅ 已支持 |
| AI21 Labs | 美国 | ✅ 已支持 |
| Together AI | 美国 | ✅ 已支持 |
| Fireworks AI | 美国 | ✅ 已支持 |
| Replicate | 美国 | ✅ 已支持 |
| HuggingFace | 美国 | ✅ 已支持 |
| Moonshot AI | 中国 | ✅ 已支持 |
| Zhipu AI | 中国 | ✅ 已支持 |
| 百度文心 | 中国 | ✅ 已支持 |
| 阿里通义 | 中国 | ✅ 已支持 |
| MiniMax | 中国 | ✅ 已支持 |
| xAI (Grok) | 美国 | ✅ 已支持 |

### 🤝 贡献指南

欢迎贡献！请随时提交Pull Request。

1. Fork本仓库
2. 创建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开Pull Request

### 📄 开源协议

本项目采用MIT协议开源 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🇹