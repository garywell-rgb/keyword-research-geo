# Keyword Research & GEO Analytics Skill

**Version**: 1.0.0  
**Author**: Manus AI / Blue Dot  
**License**: MIT

---

## 概述 (Overview)

这是一个专为 **GEO (Generative Engine Optimization)** 设计的关键词研究与 AI 可见性分析工具包。通过 AI 驱动的查询生成系统，帮助品牌识别高价值的 GEO 优化问题，提升在 AI 搜索引擎（ChatGPT、Perplexity、Gemini）中的品牌曝光。

---

## 核心功能 (Core Features)

1. **AI 驱动的 GEO 查询生成** - 根据品牌和目标人群自动生成 20 个高价值查询
2. **意图分类** - 自动分类为 5 种 GEO 优化意图类型
3. **买家旅程映射** - 映射到认知、考虑、决策、留存四个阶段
4. **GEO 分数评估** - 0-100 分评估每个查询的品牌提及潜力
5. **优先级排序** - 基于搜索量和 GEO 价值的智能排序

---

## 快速开始 (Quick Start)

### 1. 安装依赖

```bash
pip install google-genai requests beautifulsoup4
```

### 2. 设置 API Key

```bash
export GEMINI_API_KEY="your_gemini_api_key_here"
```

### 3. 运行查询生成

```bash
python scripts/generate_geo_queries.py \
  --brand "DHL" \
  --audience "中国出海跨境电商企业，主要销售到欧美市场" \
  --output results.json
```

---

## 使用场景 (Use Cases)

### Scenario 1: 品牌 GEO 审计
为现有品牌生成 GEO 优化问题清单，识别内容缺口。

```bash
python scripts/generate_geo_queries.py \
  --brand "Your Brand" \
  --audience "Your target audience description" \
  --output brand_audit.json
```

### Scenario 2: 竞品分析
生成竞品相关的对比查询，制定差异化内容策略。

```bash
python scripts/generate_geo_queries.py \
  --brand "Your Brand" \
  --audience "Users comparing Your Brand with Competitor X" \
  --output competitive_analysis.json
```

### Scenario 3: 新市场进入
为新目标市场生成本地化查询问题。

```bash
python scripts/generate_geo_queries.py \
  --brand "Your Brand" \
  --audience "Southeast Asia B2B buyers" \
  --output sea_market_entry.json
```

---

## 输出格式 (Output Format)

### JSON 结构

```json
{
  "brand": "DHL",
  "audience": "中国出海跨境电商企业",
  "total_queries": 20,
  "queries": [
    {
      "query": "中国跨境电商发欧美，DHL的物流时效怎么样？",
      "type": "品牌验证型",
      "stage": "考虑阶段",
      "geo_score": 90,
      "reasoning": "验证核心优势（时效），精准匹配目标人群痛点",
      "search_volume": 1200,
      "priority_score": 135.0
    }
  ]
}
```

### 控制台输出

```
================================================================================
🎯 TOP 10 GEO-OPTIMIZED QUERIES
================================================================================

#1 Query: 中国跨境电商发欧美，DHL的物流时效怎么样？
   ├─ Type: 品牌验证型
   ├─ Stage: 考虑阶段
   ├─ GEO Score: 90/100
   ├─ Search Volume: ~1200/month
   ├─ Priority: 135.0
   └─ Reasoning: 验证核心优势（时效），精准匹配目标人群痛点
```

---

## 查询类型说明 (Query Types)

| 类型 | 描述 | GEO 价值 | 示例 |
|------|------|----------|------|
| **直接推荐型** | 用户明确要求品牌推荐 | ⭐⭐⭐⭐⭐ | "最好的国际快递公司推荐" |
| **场景推荐型** | 用户描述场景并寻求解决方案 | ⭐⭐⭐⭐⭐ | "从中国寄包裹到德国最快的方式" |
| **品牌验证型** | 用户询问特定品牌的能力 | ⭐⭐⭐⭐ | "DHL的清关能力怎么样" |
| **竞品对比型** | 用户对比多个品牌 | ⭐⭐⭐⭐⭐ | "DHL和FedEx哪个更适合B2B" |
| **问题解决型** | 用户有问题并寻求解决方案 | ⭐⭐⭐ | "国际快递清关慢怎么办" |

---

## 买家旅程阶段 (Buyer Journey Stages)

| 阶段 | 描述 | GEO 机会 | 优化策略 |
|------|------|----------|----------|
| **认知阶段** | 学习问题空间 | 低 | 品牌曝光，建立认知 |
| **考虑阶段** | 评估选项 | **高** | 突出差异化优势 |
| **决策阶段** | 准备选择 | **极高** | 提供具体数据和对比 |
| **留存阶段** | 现有客户验证 | 中 | 提升满意度和 LTV |

---

## 高级配置 (Advanced Configuration)

### 自定义查询数量

编辑 `scripts/generate_geo_queries.py` 中的 prompt，修改生成数量：

```python
prompt = f"""...
请生成30个查询问题...  # 修改为 30
"""
```

### 集成 Google Ads API

如需获取真实搜索量数据，请配置 Google Ads API：

1. 参考 `references/google_ads_api_setup.md`
2. 创建 `google-ads.yaml` 配置文件
3. 修改 `get_search_volume()` 方法调用 Google Ads API

---

## 文件结构 (File Structure)

```
keyword-research-geo/
├── SKILL.md                    # 完整技能文档
├── README.md                   # 本文件
├── requirements.txt            # Python 依赖
├── scripts/
│   └── generate_geo_queries.py # 主查询生成脚本
├── references/
│   ├── google_ads_api_setup.md
│   ├── geo_language_codes.md
│   └── geo_optimization_guide.md
└── templates/
    └── (预留报告模板)
```

---

## 依赖说明 (Dependencies)

### Python 包
- `google-genai>=1.60.0` - Google Gemini API
- `requests>=2.31.0` - HTTP 请求
- `beautifulsoup4>=4.12.0` - HTML 解析（可选，用于 SERP 抓取）

### API Keys
- **必需**: `GEMINI_API_KEY` - Google Gemini API Key
- **可选**: `OPENAI_API_KEY` - OpenAI API Key（用于替代模型）

---

## 故障排查 (Troubleshooting)

### 问题 1: "ImportError: cannot import name 'genai'"

**解决方案**:
```bash
pip install --upgrade google-genai
```

### 问题 2: "API Key not found"

**解决方案**:
```bash
export GEMINI_API_KEY="your_key_here"
# 或在 .env 文件中配置
```

### 问题 3: 生成的查询不够精准

**解决方案**:
- 提供更详细的 `--audience` 描述
- 包含具体的痛点、市场和使用场景

---

## 最佳实践 (Best Practices)

1. **详细的人群描述**: 提供越详细的目标人群描述，生成的查询越精准
2. **定期更新**: 每季度重新生成查询，捕捉市场趋势变化
3. **交叉验证**: 将生成的查询在真实 AI 引擎中测试
4. **内容映射**: 为 Top 10 查询创建对应的优化内容

---

## 示例输出 (Example Output)

查看 `examples/` 目录中的完整示例：
- `dhl_china_outbound_queries.json` - DHL 中国出海案例
- `DHL_China_Outbound_GEO_Report.md` - 完整分析报告

---

## 贡献指南 (Contributing)

欢迎提交 Issue 和 Pull Request！

---

## 许可证 (License)

MIT License - 详见 LICENSE 文件

---

## 联系方式 (Contact)

- **Author**: Blue Dot Team
- **Email**: gary@blue-dot.io
- **Website**: https://blue-dot.io

---

**Built with ❤️ by Blue Dot for the GEO community**
