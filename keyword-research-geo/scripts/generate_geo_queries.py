#!/usr/bin/env python3
"""
GEO Query Generation Script
Generates high-intent GEO-optimized queries based on brand and target audience
"""

import os
import json
import requests
from google import genai
from typing import List, Dict

class GEOQueryGenerator:
    def __init__(self):
        self.client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
        
    def generate_queries(self, brand: str, audience: str, language: str = "zh-CN") -> List[Dict]:
        """Generate GEO-optimized queries using AI"""
        
        prompt = f"""你是一位GEO (Generative Engine Optimization) 专家。请为以下品牌生成高价值的GEO优化查询问题。

品牌名称: {brand}
目标人群/市场: {audience}
语言: {"中文" if language == "zh-CN" else "English"}

要求:
1. 生成20个查询问题，这些问题必须是用户在使用AI搜索引擎(如ChatGPT、Perplexity、Gemini)时会问的
2. 每个问题必须属于以下类型之一:
   - 直接推荐型: 用户明确要求品牌推荐 (例如: "最好的国际快递公司推荐")
   - 场景推荐型: 用户描述场景并寻求解决方案 (例如: "从中国寄包裹到德国最快的方式")
   - 品牌验证型: 用户询问特定品牌的能力 (例如: "{brand}的清关能力怎么样")
   - 竞品对比型: 用户对比多个品牌 (例如: "{brand}和竞品X哪个更好")
   - 问题解决型: 用户有问题并寻求解决方案 (例如: "国际快递清关慢怎么办")

3. 每个问题必须映射到买家旅程阶段:
   - 认知阶段 (Awareness): 学习问题空间
   - 考虑阶段 (Consideration): 评估选项
   - 决策阶段 (Decision): 准备选择
   - 留存阶段 (Retention): 现有客户验证

4. 排除不会触发品牌提及的通用信息查询

请以JSON格式输出，格式如下:
[
  {{
    "query": "问题文本",
    "type": "直接推荐型|场景推荐型|品牌验证型|竞品对比型|问题解决型",
    "stage": "认知阶段|考虑阶段|决策阶段|留存阶段",
    "geo_score": 0-100的整数,
    "reasoning": "为什么这个问题对GEO有价值"
  }}
]

只返回JSON数组，不要其他文字。"""

        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        
        # Extract JSON from response
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
        
        queries = json.loads(text.strip())
        return queries
    
    def get_search_volume(self, queries: List[str]) -> Dict[str, int]:
        """Get search volume using Google Autocomplete as proxy"""
        # Note: This is a simplified version. In production, use Google Ads API
        volume_data = {}
        
        for query in queries:
            # Use autocomplete suggestion count as proxy for popularity
            url = f"http://suggestqueries.google.com/complete/search?client=firefox&hl=zh-CN&q={query}"
            try:
                response = requests.get(url, timeout=5)
                suggestions = response.json()[1]
                # More suggestions = higher interest
                volume_data[query] = len(suggestions) * 100
            except:
                volume_data[query] = 0
        
        return volume_data
    
    def calculate_priority(self, query_data: Dict, volume: int) -> float:
        """Calculate priority score for ranking"""
        geo_score = query_data.get("geo_score", 50)
        
        # Competition estimation based on query type
        competition_map = {
            "直接推荐型": 0.8,  # High competition
            "场景推荐型": 0.6,  # Medium competition
            "品牌验证型": 0.4,  # Low competition
            "竞品对比型": 0.7,  # Medium-high competition
            "问题解决型": 0.5   # Medium competition
        }
        competition = competition_map.get(query_data.get("type"), 0.5)
        
        # Priority = (Volume × GEO Score) / Competition
        if competition > 0:
            priority = (volume * geo_score) / (competition * 100)
        else:
            priority = volume * geo_score / 100
        
        return round(priority, 2)
    
    def generate_report(self, brand: str, audience: str, output_file: str = None):
        """Generate complete GEO query report"""
        
        print(f"🔍 Generating GEO queries for: {brand}")
        print(f"🎯 Target audience: {audience}\n")
        
        # Step 1: Generate queries
        print("📝 Generating high-intent queries...")
        queries = self.generate_queries(brand, audience)
        
        # Step 2: Get search volume estimates
        print("📊 Estimating search volume...")
        query_texts = [q["query"] for q in queries]
        volumes = self.get_search_volume(query_texts)
        
        # Step 3: Calculate priorities and enrich data
        print("🎯 Calculating priority scores...\n")
        for query in queries:
            query_text = query["query"]
            query["search_volume"] = volumes.get(query_text, 0)
            query["priority_score"] = self.calculate_priority(query, query["search_volume"])
        
        # Sort by priority
        queries.sort(key=lambda x: x["priority_score"], reverse=True)
        
        # Step 4: Generate output
        report = {
            "brand": brand,
            "audience": audience,
            "total_queries": len(queries),
            "queries": queries
        }
        
        # Save to file
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2)
            print(f"✅ Report saved to: {output_file}")
        
        # Print summary
        self._print_summary(queries)
        
        return report
    
    def _print_summary(self, queries: List[Dict]):
        """Print formatted summary"""
        print("=" * 80)
        print("🎯 TOP 10 GEO-OPTIMIZED QUERIES")
        print("=" * 80)
        
        for i, q in enumerate(queries[:10], 1):
            print(f"\n#{i} Query: {q['query']}")
            print(f"   ├─ Type: {q['type']}")
            print(f"   ├─ Stage: {q['stage']}")
            print(f"   ├─ GEO Score: {q['geo_score']}/100")
            print(f"   ├─ Search Volume: ~{q['search_volume']}/month")
            print(f"   ├─ Priority: {q['priority_score']}")
            print(f"   └─ Reasoning: {q['reasoning']}")
        
        print("\n" + "=" * 80)
        
        # Stage distribution
        stage_count = {}
        for q in queries:
            stage = q['stage']
            stage_count[stage] = stage_count.get(stage, 0) + 1
        
        print("\n📊 BUYER JOURNEY DISTRIBUTION")
        for stage, count in stage_count.items():
            percentage = (count / len(queries)) * 100
            print(f"   {stage}: {count} queries ({percentage:.1f}%)")
        
        print("\n")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate GEO-optimized queries")
    parser.add_argument("--brand", required=True, help="Brand name")
    parser.add_argument("--audience", required=True, help="Target audience description")
    parser.add_argument("--output", default="geo_queries.json", help="Output JSON file")
    
    args = parser.parse_args()
    
    generator = GEOQueryGenerator()
    generator.generate_report(args.brand, args.audience, args.output)
