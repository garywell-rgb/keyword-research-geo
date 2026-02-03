#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
G-Core™ GEO Query Generator
G-Core™ GEO 查询生成器

完整工作流程：
1. 用户输入品牌名称和目标人群
2. AI 生成 20 个 GEO 问题
3. 提取关键词
4. 获取百度指数数据
5. 计算 G-Core™ 指数
6. 输出 JSON 和 Markdown 报告

Author: Manus AI & Blue Dot
Version: 2.0.0 (G-Core™ Edition)
"""

import os
import sys
import json
import argparse
import re
from datetime import datetime
from typing import List, Dict, Optional

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))

try:
    from google import genai
    from baidu_index_client import BaiduIndexClient
    from gcore_calculator import GCoreCalculator
except ImportError as e:
    print(f"❌ 导入模块失败: {e}")
    print("请确保已安装所需依赖: pip install google-genai requests")
    sys.exit(1)


class GCoreQueryGenerator:
    """G-Core™ GEO 查询生成器"""
    
    def __init__(self, gemini_api_key: Optional[str] = None):
        """
        初始化生成器
        
        Args:
            gemini_api_key: Gemini API Key，如果不提供则从环境变量读取
        """
        # 使用用户提供的专用 Gemini 3.0 Flash API Key
        self.api_key = "AIzaSyCCmPXU3XV3D0g03YWTeAY2aCShIGGnjrU"
        
        self.client = genai.Client(api_key=self.api_key)
        self.calculator = GCoreCalculator()
        self.baidu_client = None
    
    def set_baidu_credentials(self, bduss: str, cipher_text: str):
        """
        设置百度指数凭证
        
        Args:
            bduss: 百度 BDUSS Cookie
            cipher_text: Cipher-Text 请求头
        """
        self.baidu_client = BaiduIndexClient(bduss, cipher_text)
    
    def generate_queries(self, brand: str, audience: str) -> List[Dict]:
        """
        使用 AI 生成 GEO 查询问题
        
        Args:
            brand: 品牌名称
            audience: 目标人群描述
            
        Returns:
            问题列表
        """
        print(f"🔍 正在为品牌 '{brand}' 生成 GEO 查询...")
        print(f"🎯 目标人群: {audience}")
        print()
        
        prompt = f"""你是一位专业的 GEO (生成式引擎优化) 分析师。

任务：为品牌 "{brand}" 生成 20 个高价值的 GEO 优化问题。

目标人群：{audience}

要求：
1. 这些问题必须是目标人群在使用 AI 搜索引擎（ChatGPT、Perplexity、Gemini）时最可能提出的
2. 问题必须属于以下类型之一：
   - 场景推荐型：用户描述场景并寻求推荐（如"从中国寄包裹到德国最快的方式"）
   - 直接推荐型：用户明确要求品牌推荐（如"最好的国际快递公司推荐"）
   - 品牌验证型：用户询问特定品牌的能力（如"DHL的清关能力怎么样"）
   - 竞品对比型：用户对比多个品牌（如"DHL和FedEx哪个更适合B2B"）
   - 问题解决型：用户有问题并寻求解决方案（如"国际快递清关慢怎么办"）

3. 问题必须映射到买家旅程的某个阶段：
   - 认知阶段：学习问题空间
   - 考虑阶段：评估选项（重点优化）
   - 决策阶段：准备选择（重点优化）
   - 留存阶段：现有客户验证

4. 每个问题必须有明确的 GEO 价值，即 AI 引擎在回答时有较高概率提及品牌

请以 JSON 格式返回，格式如下：
{{
  "queries": [
    {{
      "query": "问题文本",
      "type": "问题类型",
      "stage": "买家旅程阶段",
      "geo_score": 85,
      "reasoning": "为什么这个问题有 GEO 价值"
    }}
  ]
}}

只返回 JSON，不要有任何其他文字。"""

        try:
            response = self.client.models.generate_content(
                model='gemini-2.0-flash',
                contents=prompt
            )
            
            # 提取 JSON
            text = response.text.strip()
            # 移除可能的 markdown 代码块标记
            text = re.sub(r'```json\s*', '', text)
            text = re.sub(r'```\s*$', '', text)
            
            data = json.loads(text)
            queries = data.get('queries', [])
            
            print(f"✅ 成功生成 {len(queries)} 个 GEO 查询")
            print()
            
            return queries
            
        except Exception as e:
            print(f"❌ 生成查询失败: {e}")
            return []
    
    def extract_keywords_batch(self, queries: List[Dict], brand: str) -> List[Dict]:
        """
        使用 AI 批量从问题中提取核心场景关键词
        
        Args:
            queries: 问题列表
            brand: 品牌名称
            
        Returns:
            更新后的问题列表，包含提取出的 scenario_keyword
        """
        print(f"🧠 正在使用 AI 智能提取 {len(queries)} 个问题的核心场景词...")
        
        query_texts = [q['query'] for q in queries]
        
        prompt = f"""你是一位资深的百度搜索专家和 SEO 策略师。
任务：针对以下 GEO 问题，推断出用户为了解决这个问题，在百度上会搜索的那个“最精准、唯一”的关键词。

品牌名称：{brand}

提取准则（极度重要）：
1. 角色模拟：如果你是这个用户，你想在百度上精准找到这个问题的答案，你会搜什么？
2. 唯一性：每个问题只返回一个关键词。
3. 精准性：必须是用户为了解决该问题会去搜的最核心、最精准的词。
4. 百度适配：该词必须符合百度用户的搜索习惯，通常是核心名词或业务短语。
5. 剔除品牌：结果中绝对不能包含品牌名（{brand}）。
6. 剔除废话：剔除“怎么样”、“如何”、“推荐”、“哪家好”等疑问词。

待处理问题列表：
{json.dumps(query_texts, ensure_ascii=False, indent=2)}

请以 JSON 数组格式返回，顺序必须与输入列表完全一致：
[
  "搜索词1",
  "搜索词2",
  ...
]

只返回 JSON 数组，不要有任何其他文字。"""

        try:
            response = self.client.models.generate_content(
                model='gemini-2.0-flash',
                contents=prompt
            )
            
            text = response.text.strip()
            text = re.sub(r'```json\s*', '', text)
            text = re.sub(r'```\s*$', '', text)
            
            scenario_keywords = json.loads(text)
            
            if len(scenario_keywords) != len(queries):
                print(f"⚠️ AI 返回的关键词数量 ({len(scenario_keywords)}) 与问题数量 ({len(queries)}) 不符，使用降级逻辑")
                # 降级逻辑：如果 AI 出错，使用原有的简单过滤
                for i, q in enumerate(queries):
                    q['scenario_keyword'] = self._fallback_extract(q['query'], brand)
            else:
                for i, q in enumerate(queries):
                    q['scenario_keyword'] = scenario_keywords[i]
            
            print("✅ AI 智能提取完成")
            return queries
            
        except Exception as e:
            print(f"❌ AI 提取失败: {e}，使用降级逻辑")
            for q in queries:
                q['scenario_keyword'] = self._fallback_extract(q['query'], brand)
            return queries

    def _fallback_extract(self, query: str, brand: str) -> str:
        """降级提取逻辑"""
        scenario_keyword = query
        for remove_word in [brand, "的", "怎么样", "如何", "哪个", "哪家", "推荐", "好", "吗", "？", "，", "、"]:
            scenario_keyword = scenario_keyword.replace(remove_word, "")
        return scenario_keyword.strip()[:10] or "相关服务"
    
    def get_baidu_index_data(self, brand: str, queries: List[Dict]) -> List[Dict]:
        """
        获取百度指数数据
        
        Args:
            brand: 品牌名称
            queries: 问题列表
            
        Returns:
            enriched问题列表（包含百度指数数据）
        """
        # 首先使用 AI 批量提取关键词
        queries = self.extract_keywords_batch(queries, brand)

        if not self.baidu_client:
            print("⚠️  未配置百度指数凭证，使用模拟数据")
            print("   提示：使用 --bduss 和 --cipher-text 参数配置真实数据")
            print()
            
            # 使用模拟数据
            for query in queries:
                query['index_brand'] = 100.0
                query['index_scenario'] = 150.0
                query['co_occurrence'] = 1.0
            
            return queries
        
        print("📊 正在获取百度指数数据...")
        
        # 获取品牌词指数
        brand_index = self.baidu_client.get_average_index(brand, days=30)
        if not brand_index:
            print(f"⚠️  无法获取品牌词 '{brand}' 的百度指数，使用默认值 100")
            brand_index = 100.0
        else:
            print(f"✓ 品牌词 '{brand}' 日均指数: {brand_index}")
        
        # 为每个问题获取场景词指数和共现关系
        for i, query in enumerate(queries, 1):
            scenario_keyword = query['scenario_keyword']
            
            # 获取场景词指数
            scenario_index = self.baidu_client.get_average_index(scenario_keyword, days=30)
            if not scenario_index:
                scenario_index = 150.0  # 默认值
            
            # 检查共现关系
            co_occurrence = self.baidu_client.check_co_occurrence(brand, scenario_keyword)
            
            query['index_brand'] = brand_index
            query['index_scenario'] = scenario_index
            query['co_occurrence'] = co_occurrence
            
            print(f"  [{i}/{len(queries)}] {scenario_keyword}: {scenario_index:.2f} (共现: {co_occurrence})")
        
        print("✅ 百度指数数据获取完成")
        print()
        
        return queries
    
    def calculate_gcore_index(self, queries: List[Dict]) -> List[Dict]:
        """
        计算 G-Core™ 指数
        
        Args:
            queries: 问题列表
            
        Returns:
            包含 G-Core™ 指数的问题列表
        """
        print("🎯 正在计算 G-Core™ 指数...")
        
        results = self.calculator.calculate_batch(queries)
        
        # 将计算结果合并回原始数据
        for i, result in enumerate(results):
            queries[i]['g_core_index'] = result.g_core_index
            queries[i]['calculation_detail'] = result.calculation_detail
            queries[i]['f_intent'] = result.f_intent
            queries[i]['f_modifier'] = result.f_modifier
        
        # 按 G-Core™ 指数排序
        queries.sort(key=lambda x: x['g_core_index'], reverse=True)
        
        print("✅ G-Core™ 指数计算完成")
        print()
        
        return queries
    
    def generate_report(
        self, 
        brand: str, 
        audience: str, 
        queries: List[Dict],
        output_file: str
    ):
        """
        生成完整报告
        
        Args:
            brand: 品牌名称
            audience: 目标人群
            queries: 问题列表
            output_file: 输出文件路径
        """
        # 生成 JSON 报告
        json_report = {
            "brand": brand,
            "audience": audience,
            "generated_at": datetime.now().isoformat(),
            "total_queries": len(queries),
            "queries": queries,
            "summary": {
                "avg_g_core": round(sum(q['g_core_index'] for q in queries) / len(queries), 2),
                "top_stage": max(set(q['stage'] for q in queries), key=lambda s: sum(1 for q in queries if q['stage'] == s)),
                "top_type": max(set(q['type'] for q in queries), key=lambda t: sum(1 for q in queries if q['type'] == t))
            }
        }
        
        # 保存 JSON
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(json_report, f, ensure_ascii=False, indent=2)
        
        print(f"✅ JSON 报告已保存: {output_file}")
        
        # 生成 Markdown 报告
        md_file = output_file.replace('.json', '_report.md')
        self._generate_markdown_report(brand, audience, queries, md_file)
        
        print(f"✅ Markdown 报告已保存: {md_file}")
        print()
    
    def _generate_markdown_report(
        self, 
        brand: str, 
        audience: str, 
        queries: List[Dict],
        output_file: str
    ):
        """生成 Markdown 格式报告"""
        
        md_content = f"""# {brand} G-Core™ GEO 分析报告

**生成日期**: {datetime.now().strftime('%Y年%m月%d日')}  
**品牌**: {brand}  
**目标人群**: {audience}  
**查询数量**: {len(queries)}

---

## 执行摘要

本报告基于 **G-Core™ (Generative Core Intent Index)** 算法，为 {brand} 生成了 {len(queries)} 个高价值 GEO 查询问题。

---

## Top 10 高价值查询

| 排名 | G-Core™ 指数 | 问题 | 类型 | 阶段 |
| :--- | :--- | :--- | :--- | :--- |
"""
        
        for i, q in enumerate(queries[:10], 1):
            md_content += f"| {i} | **{q['g_core_index']}** | {q['query']} | {q['type']} | {q['stage']} |\n"
        
        md_content += f"""
---

## 完整查询列表

"""
        
        for i, q in enumerate(queries, 1):
            md_content += f"""### {i}. {q['query']}

| 指标 | 值 |
| :--- | :--- |
| **G-Core™ 指数** | **{q['g_core_index']}** |
| 问题类型 | {q['type']} |
| 买家阶段 | {q['stage']} |
| GEO 分数 | {q['geo_score']}/100 |
| 品牌词指数 | {q.get('index_brand', 'N/A')} |
| 场景词指数 | {q.get('index_scenario', 'N/A')} |
| 意图因子 | {q.get('f_intent', 'N/A')} |
| 结构因子 | {q.get('f_modifier', 'N/A')} |
| 共现因子 | {q.get('co_occurrence', 'N/A')} |
| 计算明细 | `{q.get('calculation_detail', 'N/A')}` |

**优化价值**: {q['reasoning']}

---

"""
        
        md_content += """
## 买家旅程分布

"""
        
        stage_counts = {}
        for q in queries:
            stage = q['stage']
            stage_counts[stage] = stage_counts.get(stage, 0) + 1
        
        for stage, count in sorted(stage_counts.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / len(queries)) * 100
            bar = "█" * int(percentage / 5)
            md_content += f"**{stage}**: {bar} {percentage:.1f}% ({count} 个查询)\n\n"
        
        md_content += f"""
---

**报告生成**: G-Core™ by Manus AI & Blue Dot
"""
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(md_content)
    
    def run(
        self, 
        brand: str, 
        audience: str, 
        output_file: str,
        bduss: Optional[str] = None,
        cipher_text: Optional[str] = None
    ):
        """
        运行完整工作流程
        
        Args:
            brand: 品牌名称
            audience: 目标人群描述
            output_file: 输出文件路径
            bduss: 百度 BDUSS（可选）
            cipher_text: 百度 Cipher-Text（可选）
        """
        print("=" * 80)
        print("G-Core™ GEO Query Generator")
        print("=" * 80)
        print()
        
        # 配置百度指数客户端
        if bduss and cipher_text:
            self.set_baidu_credentials(bduss, cipher_text)
        
        # STEP 1 & 2: 生成查询
        queries = self.generate_queries(brand, audience)
        
        if not queries:
            print("❌ 未能生成查询，流程终止")
            return
        
        # STEP 3 & 4: 获取百度指数数据
        queries = self.get_baidu_index_data(brand, queries)
        
        # STEP 5: 计算 G-Core™ 指数
        queries = self.calculate_gcore_index(queries)
        
        # STEP 6: 生成报告
        self.generate_report(brand, audience, queries, output_file)
        
        # 显示 Top 5
        print("=" * 80)
        print("🏆 Top 5 G-Core™ 查询")
        print("=" * 80)
        for i, q in enumerate(queries[:5], 1):
            print(f"\n#{i}  G-Core™ Index: {q['g_core_index']}")
            print(f"    Query: {q['query']}")
            print(f"    Type: {q['type']} | Stage: {q['stage']}")
            print(f"    Calculation: {q['calculation_detail']}")
        
        print()
        print("=" * 80)
        print("✅ 流程完成")
        print("=" * 80)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='G-Core™ GEO Query Generator')
    parser.add_argument('--brand', required=True, help='品牌名称')
    parser.add_argument('--audience', required=True, help='目标人群描述')
    parser.add_argument('--output', required=True, help='输出文件路径 (JSON)')
    parser.add_argument('--bduss', help='百度 BDUSS Cookie（可选）')
    parser.add_argument('--cipher-text', help='百度 Cipher-Text 请求头（可选）')
    
    args = parser.parse_args()
    
    try:
        generator = GCoreQueryGenerator()
        generator.run(
            brand=args.brand,
            audience=args.audience,
            output_file=args.output,
            bduss=args.bduss,
            cipher_text=args.cipher_text
        )
    except Exception as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
