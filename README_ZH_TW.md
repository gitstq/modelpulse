# ModelPulse 🚀

<div align="center">

**AI Model Provider Health Monitor & Smart Switcher**

*輕量級AI模型提供商健康監控與智能切換引擎*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Zero-Dependencies-orange)](https://github.com/gitstq/modelpulse)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)]()

[English](README.md) | [简体中文](README_ZH_CN.md) | [繁體中文](README_ZH_TW.md)

</div>

---

## 🎉 專案介紹

**ModelPulse** 是一款輕量級、零依賴的CLI工具，用於監控AI模型提供商的健康狀態並實現智能故障轉移。它幫助開發者通過實時監控20+主流AI提供商，確保AI應用的穩定性。

**為什麼選擇ModelPulse？**
- 🚀 **零依賴**: 僅使用Python標準庫
- ⚡ **極速響應**: 並發健康檢查，開銷極小
- 🌍 **全球覆蓋**: 支持全球20+ AI提供商
- 🎯 **智能切換**: 自動找到最佳可用提供商
- 📊 **美觀報告**: 帶顏色編碼狀態指示器的終端UI
- 🔧 **開發者友好**: 簡單CLI，直觀的命令

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🏥 **健康監控** | 實時API健康檢查與延遲測量 |
| 🔄 **智能切換** | 自動找到性能最佳的提供商 |
| 📈 **狀態追蹤** | 通過監控模式追蹤提供商狀態 |
| 🌐 **多提供商** | 支持20+ AI提供商（OpenAI、Anthropic、DeepSeek等） |
| 📋 **報告導出** | 以JSON或Markdown格式導出結果 |
| ⚙️ **可配置** | 易於編輯的JSON配置 |

## 🚀 快速開始

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/modelpulse.git
cd modelpulse

# 直接運行（無需安裝）
python modelpulse.py --help

# 或全局安裝
pip install -e .
```

### 基本用法

```bash
# 檢查所有提供商
python modelpulse.py check

# 檢查指定提供商
python modelpulse.py check openai anthropic deepseek

# 找到最佳可用提供商
python modelpulse.py best

# 監控模式（每30秒自動刷新）
python modelpulse.py watch

# 列出所有支持的提供商
python modelpulse.py list
```

## 📖 詳細使用指南

### 健康檢查

```bash
# 基礎檢查
modelpulse check

# 詳細輸出
modelpulse check --verbose

# 導出報告
modelpulse check --output report.md --format markdown
modelpulse check --output report.json --format json

# 檢查指定提供商
modelpulse check openai anthropic gemini
```

### 查找最佳提供商

```bash
# 找到最佳健康提供商
modelpulse best

# 包含降級提供商
modelpulse best --include-degraded

# 從指定提供商中選擇
modelpulse best openai anthropic groq
```

### 監控模式

```bash
# 默認30秒間隔
modelpulse watch

# 自定義間隔
modelpulse watch --interval 60

# 監控指定提供商
modelpulse watch openai anthropic --interval 30
```

## 💡 設計理念

ModelPulse遵循以下設計原則：

1. **零依賴**: 無需安裝或維護外部包
2. **單文件**: 可作為獨立腳本運行
3. **跨平台**: 支持Windows、macOS和Linux
4. **配置驅動**: 通過JSON配置輕鬆添加新提供商
5. **快速輕量**: 資源占用極小

## 📦 支持的提供商

| 提供商 | 地區 | 狀態 |
|--------|------|------|
| OpenAI | 美國 | ✅ 已支持 |
| Anthropic | 美國 | ✅ 已支持 |
| DeepSeek | 中國 | ✅ 已支持 |
| Google Gemini | 美國 | ✅ 已支持 |
| Azure OpenAI | 全球 | ✅ 已支持 |
| Cohere | 美國 | ✅ 已支持 |
| Mistral AI | 歐盟 | ✅ 已支持 |
| Groq | 美國 | ✅ 已支持 |
| Perplexity | 美國 | ✅ 已支持 |
| AI21 Labs | 美國 | ✅ 已支持 |
| Together AI | 美國 | ✅ 已支持 |
| Fireworks AI | 美國 | ✅ 已支持 |
| Replicate | 美國 | ✅ 已支持 |
| HuggingFace | 美國 | ✅ 已支持 |
| Moonshot AI | 中國 | ✅ 已支持 |
| Zhipu AI | 中國 | ✅ 已支持 |
| 百度文心 | 中國 | ✅ 已支持 |
| 阿里通義 | 中國 | ✅ 已支持 |
| MiniMax | 中國 | ✅ 已支持 |
| xAI (Grok) | 美國 | ✅ 已支持 |

## 🤝 貢獻指南

歡迎貢獻！請隨時提交Pull Request。

1. Fork本倉庫
2. 創建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打開Pull Request

## 📄 開源協議

本專案採用MIT協議開源 - 詳見 [LICENSE](LICENSE) 文件。
