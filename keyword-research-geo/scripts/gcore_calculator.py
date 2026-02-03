#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
G-Core™ Index Calculator
G-Core™ 热度指数计算引擎

Author: Manus AI & Blue Dot
Version: 1.0.0
"""

import math
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class GCoreResult:
    """G-Core™ 计算结果"""
    query: str
    index_brand: float
    index_scenario: float
    f_intent: float
    f_modifier: float
    f_co_occurrence: float
    g_core_index: float
    calculation_detail: str


class GCoreCalculator:
    """G-Core™ 热度指数计算器"""
    
    # 意图转化因子映射表
    INTENT_FACTORS = {
        "场景推荐型": 0.25,
        "直接推荐型": 0.20,
        "品牌验证型": 0.15,
        "问题解决型": 0.10,
        "竞品对比型": 0.08
    }
    
    # 结构修正因子映射表
    MODIFIER_FACTORS = {
        "推荐": 1.3,
        "哪家好": 1.3,
        "哪个好": 1.2,
        "对比": 1.2,
        "怎么样": 1.0,
        "如何": 1.0,
        "服务": 0.8,
        "功能": 0.8
    }
    
    def __init__(self):
        """初始化计算器"""
        pass
    
    def _get_intent_factor(self, query_type: str) -> float:
        """
        获取意图转化因子
        
        Args:
            query_type: 问题类型
            
        Returns:
            意图转化因子
        """
        return self.INTENT_FACTORS.get(query_type, 0.10)
    
    def _get_modifier_factor(self, query: str) -> Tuple[float, str]:
        """
        获取结构修正因子
        
        Args:
            query: 问题文本
            
        Returns:
            (修正因子, 匹配的结构关键词)
        """
        # 按优先级检查问题结构
        for keyword, factor in self.MODIFIER_FACTORS.items():
            if keyword in query:
                return factor, keyword
        
        return 1.0, "标准结构"
    
    def calculate(
        self,
        query: str,
        query_type: str,
        index_brand: float,
        index_scenario: float,
        co_occurrence: float = 1.0
    ) -> GCoreResult:
        """
        计算 G-Core™ 指数
        
        Args:
            query: 问题文本
            query_type: 问题类型
            index_brand: 品牌词指数
            index_scenario: 场景词指数
            co_occurrence: 共现增强因子
            
        Returns:
            GCoreResult 对象
        """
        # 1. 计算基础热度（几何平均）
        base_heat = math.sqrt(index_brand * index_scenario)
        
        # 2. 获取意图转化因子
        f_intent = self._get_intent_factor(query_type)
        
        # 3. 获取结构修正因子
        f_modifier, structure_keyword = self._get_modifier_factor(query)
        
        # 4. 计算 G-Core™ 指数
        g_core_index = base_heat * f_intent * f_modifier * co_occurrence
        
        # 5. 生成计算明细
        calculation_detail = (
            f"√({index_brand:.2f} × {index_scenario:.2f}) × "
            f"{f_intent} × {f_modifier} × {co_occurrence} = "
            f"{g_core_index:.2f}"
        )
        
        return GCoreResult(
            query=query,
            index_brand=index_brand,
            index_scenario=index_scenario,
            f_intent=f_intent,
            f_modifier=f_modifier,
            f_co_occurrence=co_occurrence,
            g_core_index=round(g_core_index, 2),
            calculation_detail=calculation_detail
        )
    
    def calculate_batch(
        self,
        queries: List[Dict]
    ) -> List[GCoreResult]:
        """
        批量计算 G-Core™ 指数
        
        Args:
            queries: 问题列表，每个问题包含：
                - query: 问题文本
                - type: 问题类型
                - index_brand: 品牌词指数
                - index_scenario: 场景词指数
                - co_occurrence: 共现因子（可选）
                
        Returns:
            GCoreResult 列表
        """
        results = []
        
        for q in queries:
            result = self.calculate(
                query=q['query'],
                query_type=q['type'],
                index_brand=q['index_brand'],
                index_scenario=q['index_scenario'],
                co_occurrence=q.get('co_occurrence', 1.0)
            )
            results.append(result)
        
        # 按 G-Core™ 指数降序排序
        results.sort(key=lambda x: x.g_core_index, reverse=True)
        
        return results
    
    @staticmethod
    def get_intent_factor_table() -> Dict[str, float]:
        """获取意图转化因子映射表"""
        return GCoreCalculator.INTENT_FACTORS.copy()
    
    @staticmethod
    def get_modifier_factor_table() -> Dict[str, float]:
        """获取结构修正因子映射表"""
        return GCoreCalculator.MODIFIER_FACTORS.copy()


# 测试代码
if __name__ == "__main__":
    print("=" * 80)
    print("G-Core™ 热度指数计算器测试")
    print("=" * 80)
    print()
    
    calculator = GCoreCalculator()
    
    # 测试单个计算
    print("【测试 1】单个问题计算")
    print("-" * 80)
    
    result = calculator.calculate(
        query="中国跨境电商发欧美，DHL的物流时效怎么样？",
        query_type="品牌验证型",
        index_brand=101.25,
        index_scenario=150.00,
        co_occurrence=0.8
    )
    
    print(f"问题: {result.query}")
    print(f"品牌词指数: {result.index_brand}")
    print(f"场景词指数: {result.index_scenario}")
    print(f"意图因子: {result.f_intent}")
    print(f"结构因子: {result.f_modifier}")
    print(f"共现因子: {result.f_co_occurrence}")
    print(f"G-Core™ 指数: {result.g_core_index}")
    print(f"计算明细: {result.calculation_detail}")
    print()
    
    # 测试批量计算
    print("【测试 2】批量计算与排序")
    print("-" * 80)
    
    test_queries = [
        {
            "query": "中国到美国，DHL和UPS，哪个跨境电商物流成本更划算？",
            "type": "竞品对比型",
            "index_brand": 101.25,
            "index_scenario": 200.00,
            "co_occurrence": 1.2
        },
        {
            "query": "DHL的海外快递怎么样？",
            "type": "品牌验证型",
            "index_brand": 101.25,
            "index_scenario": 150.00,
            "co_occurrence": 0.8
        },
        {
            "query": "跨境电商物流推荐",
            "type": "场景推荐型",
            "index_brand": 101.25,
            "index_scenario": 2500.00,
            "co_occurrence": 1.0
        }
    ]
    
    results = calculator.calculate_batch(test_queries)
    
    for i, result in enumerate(results, 1):
        print(f"#{i}  G-Core™ Index: {result.g_core_index}")
        print(f"    Query: {result.query}")
        print(f"    Calculation: {result.calculation_detail}")
        print()
    
    # 显示因子映射表
    print("【因子映射表】")
    print("-" * 80)
    print("意图转化因子:")
    for query_type, factor in calculator.get_intent_factor_table().items():
        print(f"  {query_type}: {factor}")
    print()
    print("结构修正因子:")
    for structure, factor in calculator.get_modifier_factor_table().items():
        print(f"  {structure}: {factor}")
    print()
    print("=" * 80)
