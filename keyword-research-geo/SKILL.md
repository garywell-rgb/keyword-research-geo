---
name: keyword-research-geo
description: Keyword research and GEO (Generative Engine Optimization) analytics for tracking search volume, SERP rankings, and AI platform visibility. Use for extracting Google/Baidu keyword search volume, scraping SERP rankings, mining user intent from autocomplete/related searches, and analyzing brand visibility in AI search engines (ChatGPT, Perplexity, DeepSeek).
---

# Keyword Research & GEO Analytics Skill

This skill provides tools and workflows for keyword research and Generative Engine Optimization (GEO) analytics, enabling you to track search demand, SERP rankings, and AI platform visibility.

## Core Capabilities

1. **Search Volume Extraction** - Get actual monthly search volume via Google Ads API
2. **SERP Ranking Tracking** - Monitor keyword rankings across Google/Bing/Baidu
3. **Intent Mining** - Extract user intent from autocomplete, People Also Ask, and related searches
4. **AI Visibility Analysis** - Track brand mentions in AI platforms (ChatGPT, Perplexity, DeepSeek)

## When to Use This Skill

- User requests keyword search volume data for Google or Baidu
- User wants to track SERP rankings for specific keywords
- User needs to discover related keywords or user intent patterns
- User wants to analyze brand visibility in AI search engines
- User mentions "GEO analytics," "keyword research," or "search volume"

## Critical Understanding: Search Volume vs. SERP Data

**Search volume data** (monthly search count) is NOT publicly available via web scraping. It requires official API access:
- **Google**: Google Ads API (requires Google Ads account + developer token)
- **Baidu**: Baidu Keyword Planner API (requires Baidu Ads account)

**SERP data** (rankings, titles, URLs) CAN be scraped from search result pages.

## Workflow 1: Extract Search Volume (Google Ads API)

### Prerequisites
- Google Ads account (free account works, no ad spend required)
- Developer token from Google Ads API
- OAuth2 credentials (client_id, client_secret, refresh_token)

### Setup

1. Install the official Google Ads Python library:
```bash
pip install google-ads
```

2. Create configuration file `google-ads.yaml`:
```yaml
developer_token: YOUR_DEVELOPER_TOKEN
client_id: YOUR_CLIENT_ID
client_secret: YOUR_CLIENT_SECRET
refresh_token: YOUR_REFRESH_TOKEN
login_customer_id: YOUR_LOGIN_CUSTOMER_ID
```

### Usage

Use the script `scripts/get_keyword_volume.py` to extract search volume:

```bash
python scripts/get_keyword_volume.py \
  --customer_id YOUR_CUSTOMER_ID \
  --keywords "B2B marketing,digital marketing China,GEO optimization" \
  --language zh \
  --location 2156 \
  --output keyword_volume.csv
```

**Parameters:**
- `customer_id`: Your Google Ads customer ID (format: 1234567890)
- `keywords`: Comma-separated list of keywords
- `language`: Language code (zh=Chinese, en=English)
- `location`: Geo target constant (2156=China, 2840=USA)
- `output`: Output CSV file path

**Output format (CSV):**
```csv
keyword,avg_monthly_searches,competition,competition_index,low_top_of_page_bid_micros,high_top_of_page_bid_micros
B2B marketing,1200,MEDIUM,45,2500000,8900000
digital marketing China,800,LOW,23,1800000,5600000
```

### Batch Processing

For large keyword lists (1000+ keywords), use batch mode:

```bash
python scripts/get_keyword_volume.py \
  --customer_id YOUR_CUSTOMER_ID \
  --keyword_file keywords.txt \
  --batch_size 500 \
  --output results.csv
```

## Workflow 2: Track SERP Rankings

### Tool: GoogleScraper (2,800+ stars on GitHub)

For SERP ranking tracking without API costs, use the open-source GoogleScraper tool.

### Setup

```bash
# Install dependencies
pip install selenium beautifulsoup4 requests

# Install ChromeDriver (for Selenium mode)
# Ubuntu/Debian:
sudo apt-get install chromium-chromedriver

# macOS:
brew install chromedriver
```

### Usage

**Basic SERP scraping:**
```bash
# HTTP mode (fast, no browser)
python scripts/scrape_serp.py \
  --keywords "B2B marketing,GEO optimization" \
  --engine google \
  --mode http \
  --output serp_results.json

# Selenium mode (slower, more reliable)
python scripts/scrape_serp.py \
  --keywords "B2B marketing" \
  --engine google \
  --mode selenium \
  --browser chrome \
  --headless \
  --output serp_results.json
```

**Multi-engine scraping:**
```bash
python scripts/scrape_serp.py \
  --keywords "B2B marketing China" \
  --engine google,bing,baidu \
  --output multi_engine_results.json
```

**Output format (JSON):**
```json
{
  "keyword": "B2B marketing",
  "engine": "google",
  "results": [
    {
      "rank": 1,
      "title": "What is B2B Marketing? Definition and Guide",
      "url": "https://example.com/b2b-marketing",
      "snippet": "B2B marketing refers to..."
    }
  ]
}
```

## Workflow 3: Mine User Intent

### Tool: SEO Keyword Research Tool (139 stars on GitHub)

Extract autocomplete suggestions, People Also Ask questions, and related searches to understand user intent.

### Setup

```bash
pip install seo-keyword-research-tool
```

### Usage

**Extract all intent signals:**
```bash
seo -q "B2B marketing China" \
  -e ac rq rs \
  --depth-limit 2 \
  --save-to json \
  --output intent_analysis.json
```

**Parameters:**
- `-e ac`: Google Autocomplete
- `-e rq`: People Also Ask (related questions)
- `-e rs`: Related Searches
- `--depth-limit`: Depth for People Also Ask (0-4, exponential growth)

**Output format (JSON):**
```json
{
  "auto_complete": [
    "B2B marketing China strategies",
    "B2B marketing China trends 2026"
  ],
  "related_questions": [
    "What is the best B2B marketing strategy in China?",
    "How to do B2B marketing in China?"
  ],
  "related_searches": [
    "B2B digital marketing China",
    "B2B marketing agencies China"
  ]
}
```

### Intent Classification

Use the helper script to classify intent types:

```bash
python scripts/classify_intent.py \
  --input intent_analysis.json \
  --output classified_intent.csv
```

**Intent categories:**
- **Informational**: "what is", "how to", "guide"
- **Comparative**: "vs", "compare", "best", "top"
- **Transactional**: "buy", "price", "agency", "service"
- **Navigational**: brand names, specific products

## Workflow 4: Track AI Platform Visibility

### Available Tools

For tracking brand visibility in AI platforms (ChatGPT, Perplexity, DeepSeek), use third-party GEO tools:

1. **Profound** - Prompt Volumes metric
2. **seoClarity (ArcAI)** - Hybrid demand estimation
3. **Keyword.com** - AI Visibility Tracker
4. **ZipTie.dev** - Citation tracking

### Manual Tracking Method

For manual tracking without paid tools:

```bash
python scripts/track_ai_mentions.py \
  --brand "Blue Dot" \
  --queries "B2B marketing China,digital marketing agencies" \
  --platforms chatgpt,perplexity \
  --output ai_visibility.csv
```

This script:
1. Sends queries to AI platforms via their APIs
2. Parses responses for brand mentions
3. Records citation sources and context

**Note:** Requires API keys for ChatGPT (OpenAI) and Perplexity.

## Integration: Complete GEO Analytics Pipeline

For a complete GEO analytics workflow, combine all tools:

```bash
# Step 1: Get search volume baseline
python scripts/get_keyword_volume.py \
  --customer_id YOUR_ID \
  --keywords "B2B marketing,GEO" \
  --output 1_volume.csv

# Step 2: Mine user intent
seo -q "B2B marketing" -e ac rq rs --save-to json

# Step 3: Track SERP rankings
python scripts/scrape_serp.py \
  --keywords "B2B marketing" \
  --engine google \
  --output 3_serp.json

# Step 4: Track AI visibility
python scripts/track_ai_mentions.py \
  --brand "Your Brand" \
  --queries "B2B marketing" \
  --output 4_ai_visibility.csv

# Step 5: Generate report
python scripts/generate_geo_report.py \
  --volume 1_volume.csv \
  --serp 3_serp.json \
  --ai 4_ai_visibility.csv \
  --output geo_report.html
```

## Reference Documentation

- **Google Ads API Setup**: See `references/google_ads_api_setup.md` for detailed OAuth2 configuration
- **Location & Language Codes**: See `references/geo_language_codes.md` for complete lists
- **GEO Best Practices**: See `references/geo_optimization_guide.md` for content optimization strategies

## Troubleshooting

### Google Ads API Issues

**Error: "DEVELOPER_TOKEN_NOT_APPROVED"**
- Your developer token is pending approval
- Apply for standard access: https://developers.google.com/google-ads/api/docs/access-levels

**Error: "CUSTOMER_NOT_ENABLED"**
- The customer account doesn't have API access enabled
- Enable it in Google Ads account settings

### SERP Scraping Issues

**Error: "Too many requests" / Rate limiting**
- Add delays between requests: `--delay 2` (2 seconds)
- Use proxy rotation: `--proxy-file proxies.txt`
- Switch to Selenium mode for better anti-detection

**Error: "No results found"**
- Search engine may be blocking your IP
- Use residential proxies or VPN
- Reduce request frequency

## Best Practices

1. **Search Volume Analysis**
   - Always get baseline volume before content creation
   - Track volume trends monthly to identify seasonality
   - Compare volume across languages/regions for international campaigns

2. **SERP Tracking**
   - Track rankings weekly for core keywords
   - Monitor top 3 competitors for each keyword
   - Set up alerts for significant ranking drops

3. **Intent Mining**
   - Run intent analysis quarterly to catch emerging trends
   - Map intents to content types (blog, comparison, case study)
   - Prioritize high-volume, low-competition intent clusters

4. **AI Visibility**
   - Track brand mentions in AI platforms monthly
   - Analyze citation sources to identify content gaps
   - Optimize content for RAG (Retrieval-Augmented Generation) systems

## Output Templates

Use these templates for client reporting:

- `templates/geo_report_template.html` - Interactive HTML dashboard
- `templates/keyword_analysis_template.xlsx` - Excel workbook with charts
- `templates/ai_visibility_report.md` - Markdown report for technical audiences


## Workflow 5: Generate High-Intent GEO Queries

This workflow automates the discovery of high-value, GEO-optimized queries that users are likely to ask AI search engines when seeking brand recommendations or validation.

### Core Logic

1.  **AI-Powered Query Generation**: Uses a large language model (LLM) to brainstorm questions a specific target audience would ask about a brand.
2.  **Intent Classification**: Categorizes each query into high-value intent types (e.g., recommendation, comparison, validation).
3.  **Buyer Journey Mapping**: Maps each query to a stage in the buyer journey (Awareness, Consideration, Decision).
4.  **Prioritization**: Calculates a `Priority Score` based on estimated search volume and GEO value to identify the most impactful queries to target.

### Usage

Use the `scripts/generate_geo_queries.py` script to run the analysis:

```bash
python scripts/generate_geo_queries.py \
  --brand "DHL" \
  --audience "B2B跨境电商企业，主要从事中欧贸易" \
  --output dhl_geo_queries.json
```

**Parameters:**
- `--brand`: The brand name to analyze.
- `--audience`: A detailed description of the target audience and market.
- `--output`: The path to save the JSON report.

### Output Format (JSON)

The script generates a detailed JSON report containing the prioritized list of queries, along with their classification, scores, and reasoning.

```json
{
  "brand": "DHL",
  "audience": "B2B跨境电商企业，主要从事中欧贸易",
  "total_queries": 20,
  "queries": [
    {
      "query": "从中国到德国，DHL和FedEx哪个B2B服务更好？",
      "type": "竞品对比型",
      "stage": "决策阶段",
      "geo_score": 95,
      "reasoning": "此问题直接对比核心竞品，是决策阶段的关键问题，AI回答将直接影响用户选择。",
      "search_volume": 800,
      "priority_score": 108.57
    },
    {
      "query": "B2B企业如何选择国际物流合作伙伴？",
      "type": "直接推荐型",
      "stage": "考虑阶段",
      "geo_score": 90,
      "reasoning": "这是一个寻求通用解决方案的开放性问题，为品牌提供了绝佳的推荐机会。",
      "search_volume": 1200,
      "priority_score": 135.0
    }
  ]
}
```

### Output Summary (Console)

The script also prints a formatted summary to the console, highlighting the top 10 queries and the distribution across the buyer journey.

```
================================================================================
🎯 TOP 10 GEO-OPTIMIZED QUERIES
================================================================================

#1 Query: B2B企业如何选择国际物流合作伙伴？
   ├─ Type: 直接推荐型
   ├─ Stage: 考虑阶段
   ├─ GEO Score: 90/100
   ├─ Search Volume: ~1200/month
   ├─ Priority: 135.0
   └─ Reasoning: 这是一个寻求通用解决方案的开放性问题，为品牌提供了绝佳的推荐机会。

#2 Query: 从中国到德国，DHL和FedEx哪个B2B服务更好？
   ├─ Type: 竞品对比型
   ├─ Stage: 决策阶段
   ├─ GEO Score: 95/100
   ├─ Search Volume: ~800/month
   ├─ Priority: 108.57
   └─ Reasoning: 此问题直接对比核心竞品，是决策阶段的关键问题，AI回答将直接影响用户选择。

================================================================================

📊 BUYER JOURNEY DISTRIBUTION
   考虑阶段: 8 queries (40.0%)
   决策阶段: 7 queries (35.0%)
   品牌验证型: 5 queries (25.0%)
```


## Workflow 6: G-Core™ GEO Query Generation (End-to-End)

This is the most advanced workflow, integrating AI-powered query generation with real search data from Baidu Index to produce a prioritized list of high-ROI GEO questions.

### Prerequisites

- **Gemini API Key**: For AI query generation. Set via `GEMINI_API_KEY` environment variable.
- **Baidu Account Credentials**:
  - `BDUSS` Cookie
  - `Cipher-Text` request header

### Usage

```bash
python scripts/generate_gcore_queries.py \
  --brand "DHL" \
  --audience "中国出海到海外的跨境电商企业" \
  --output dhl_gcore_report.json \
  --bduss "YOUR_BDUSS_COOKIE" \
  --cipher-text "YOUR_CIPHER_TEXT_HEADER"
```

### Workflow Steps

1. **AI Query Generation**: Uses Gemini 2.0 Flash to generate 20 high-intent GEO queries based on the brand and audience.
2. **Keyword Extraction**: Automatically extracts brand and scenario keywords from each generated query.
3. **Baidu Index API**: 
   - Fetches the real search index for the brand and scenario keywords.
   - Fetches the demand graph to determine the co-occurrence relationship.
4. **G-Core™ Calculation**: Computes the `Index_G-Core` for each query using the full formula:
   ```
   Index_G-Core = √(Index_Brand × Index_Scenario) × F_Intent × F_Modifier × F_Co-occurrence
   ```
5. **Report Generation**: Outputs a comprehensive JSON file and a human-readable Markdown report, ranking all queries by their final G-Core™ index.

### Output (JSON)

```json
{
  "brand": "DHL",
  "queries": [
    {
      "rank": 1,
      "query": "中国到美国，DHL和UPS，哪个跨境电商物流成本更划算？",
      "type": "竞品对比型",
      "stage": "决策阶段",
      "geo_score": 95,
      "index_brand": 101.25,
      "index_scenario": 200.00,
      "f_intent": 0.08,
      "f_modifier": 1.2,
      "f_co_occurrence": 1.2,
      "g_core_index": 16.40,
      "calculation_detail": "√(101.25 × 200.00) × 0.08 × 1.2 × 1.2 = 16.40"
    }
  ]
}
```
