#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Baidu Index API Client
百度指数 API 客户端

Author: Manus AI & Blue Dot
Version: 1.0.0
"""

import json
import time
import random
import requests
from typing import Dict, List, Optional, Tuple
from urllib.parse import quote


class BaiduIndexClient:
    """百度指数 API 客户端"""
    
    def __init__(self, bduss: str, cipher_text: str):
        """
        初始化百度指数客户端
        
        Args:
            bduss: 百度账号的 BDUSS Cookie 值
            cipher_text: 请求头中的 Cipher-Text 字段
        """
        self.bduss = bduss
        self.cipher_text = cipher_text
        self.base_url = "https://index.baidu.com"
        
    def _generate_headers(self) -> Dict[str, str]:
        """生成请求头"""
        return {
            'Cookie': f'BDUSS={self.bduss}',
            'Cipher-Text': self.cipher_text,
            'Referer': 'https://index.baidu.com/v2/main/index.html',
            'Host': 'index.baidu.com',
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        }
    
    def _decrypt(self, ptbk: str, encrypted_data: str) -> str:
        """
        解密百度指数返回的加密数据
        
        Args:
            ptbk: 解密密钥
            encrypted_data: 加密的数据字符串
            
        Returns:
            解密后的数据字符串
        """
        n = len(ptbk) // 2
        mapping = dict(zip(ptbk[:n], ptbk[n:]))
        return "".join([mapping.get(char, char) for char in encrypted_data])
    
    def check_keyword_exists(self, keywords: List[str]) -> bool:
        """
        检查关键词是否存在百度指数
        
        Args:
            keywords: 关键词列表
            
        Returns:
            True 表示关键词存在，False 表示不存在
        """
        try:
            keyword_str = ','.join(keywords)
            url = f"{self.base_url}/api/AddWordApi/checkWordsExists?word={quote(keyword_str)}"
            response = requests.get(url, headers=self._generate_headers(), timeout=10)
            result = response.json()
            
            # result 为 True 表示关键词不存在或有问题
            return not result.get('data', {}).get('result', True)
        except Exception as e:
            print(f"⚠️  检查关键词失败: {e}")
            return False
    
    def get_search_index(
        self, 
        keywords: List[str], 
        start_date: str, 
        end_date: str,
        region_code: int = 0
    ) -> Optional[Dict[str, List[int]]]:
        """
        获取关键词的搜索指数
        
        Args:
            keywords: 关键词列表（最多5个）
            start_date: 开始日期，格式：YYYYMMDD
            end_date: 结束日期，格式：YYYYMMDD
            region_code: 地区代码，0表示全国
            
        Returns:
            {keyword: [index1, index2, ...]} 或 None
        """
        try:
            # 构建关键词参数
            words_param = json.dumps([
                [{"name": kw, "wordType": 1} for kw in keywords]
            ], ensure_ascii=False)
            
            # URL编码
            words_encoded = quote(words_param)
            
            # 第一步：获取加密数据
            url = f"{self.base_url}/api/SearchApi/index"
            params = {
                'area': region_code,
                'word': words_encoded,
                'startDate': start_date,
                'endDate': end_date
            }
            
            response = requests.get(url, headers=self._generate_headers(), params=params, timeout=10)
            data = response.json()
            
            if 'data' not in data:
                print(f"⚠️  未获取到数据: {data}")
                return None
            
            # 第二步：获取解密密钥
            uniqid = data['data'].get('uniqid')
            if not uniqid:
                print("⚠️  未获取到 uniqid")
                return None
            
            ptbk_url = f"{self.base_url}/Interface/ptbk?uniqid={uniqid}"
            ptbk_response = requests.get(ptbk_url, headers=self._generate_headers(), timeout=10)
            ptbk = ptbk_response.json().get('data')
            
            if not ptbk:
                print("⚠️  未获取到解密密钥")
                return None
            
            # 第三步：解密数据
            result = {}
            user_indexes = data['data'].get('userIndexes', [])
            
            for item in user_indexes:
                keyword = item.get('word', '')
                encrypted = item.get('all', {}).get('data', '')
                
                if encrypted:
                    decrypted = self._decrypt(ptbk, encrypted)
                    # 将解密后的字符串转换为数字列表
                    index_list = [int(x) if x else 0 for x in decrypted.split(',')]
                    result[keyword] = index_list
            
            return result
            
        except Exception as e:
            print(f"⚠️  获取搜索指数失败: {e}")
            return None
    
    def get_demand_graph(
        self, 
        keyword: str, 
        date: str
    ) -> Optional[List[str]]:
        """
        获取关键词的需求图谱（相关词）
        
        Args:
            keyword: 关键词
            date: 日期，格式：YYYYMMDD
            
        Returns:
            相关词列表 或 None
        """
        try:
            url = f"{self.base_url}/api/WordGraph/multi"
            params = {
                'wordlist[]': keyword,
                'datelist': date
            }
            
            response = requests.get(url, headers=self._generate_headers(), params=params, timeout=10)
            data = response.json()
            
            if 'data' not in data:
                return None
            
            # 提取相关词
            word_graph = data['data'].get('wordGraph', [])
            related_words = [item.get('word', '') for item in word_graph if item.get('word')]
            
            return related_words
            
        except Exception as e:
            print(f"⚠️  获取需求图谱失败: {e}")
            return None
    
    def get_average_index(
        self, 
        keyword: str, 
        days: int = 30
    ) -> Optional[float]:
        """
        获取关键词的日均搜索指数
        
        Args:
            keyword: 关键词
            days: 统计天数，默认30天
            
        Returns:
            日均搜索指数 或 None
        """
        try:
            # 计算日期范围
            from datetime import datetime, timedelta
            end_date = datetime.now()
            start_date = end_date - timedelta(days=days)
            
            start_str = start_date.strftime('%Y%m%d')
            end_str = end_date.strftime('%Y%m%d')
            
            # 获取搜索指数
            result = self.get_search_index([keyword], start_str, end_str)
            
            if not result or keyword not in result:
                return None
            
            index_list = result[keyword]
            if not index_list:
                return None
            
            # 计算平均值
            avg_index = sum(index_list) / len(index_list)
            return round(avg_index, 2)
            
        except Exception as e:
            print(f"⚠️  计算日均指数失败: {e}")
            return None
    
    def check_co_occurrence(
        self, 
        brand_keyword: str, 
        scenario_keyword: str,
        date: Optional[str] = None
    ) -> float:
        """
        检查品牌词和场景词的共现关系
        
        Args:
            brand_keyword: 品牌词
            scenario_keyword: 场景词
            date: 日期，格式：YYYYMMDD，默认为今天
            
        Returns:
            共现系数：1.2 (强关联) / 1.0 (默认) / 0.8 (弱关联)
        """
        try:
            if not date:
                from datetime import datetime
                date = datetime.now().strftime('%Y%m%d')
            
            # 获取品牌词的需求图谱
            related_words = self.get_demand_graph(brand_keyword, date)
            
            if not related_words:
                return 1.0  # 无法判断，返回默认值
            
            # 检查场景词是否在需求图谱中
            # 支持部分匹配
            for word in related_words:
                if scenario_keyword in word or word in scenario_keyword:
                    return 1.2  # 强关联
            
            return 0.8  # 弱关联
            
        except Exception as e:
            print(f"⚠️  检查共现关系失败: {e}")
            return 1.0  # 出错时返回默认值


# 测试代码
if __name__ == "__main__":
    print("=" * 80)
    print("百度指数 API 客户端测试")
    print("=" * 80)
    print()
    print("⚠️  注意：需要配置有效的 BDUSS 和 Cipher-Text 才能运行")
    print()
    print("使用方法：")
    print("1. 登录百度指数网站: https://index.baidu.com")
    print("2. 打开浏览器开发者工具 (F12)")
    print("3. 在 Network 标签中找到任意请求")
    print("4. 复制 Cookie 中的 BDUSS 值和请求头中的 Cipher-Text 值")
    print()
    print("示例代码：")
    print("""
    client = BaiduIndexClient(
        bduss="你的BDUSS值",
        cipher_text="你的Cipher-Text值"
    )
    
    # 获取日均指数
    avg_index = client.get_average_index("DHL", days=30)
    print(f"DHL 近30天日均指数: {avg_index}")
    
    # 检查共现关系
    co_occurrence = client.check_co_occurrence("DHL", "国际快递")
    print(f"共现系数: {co_occurrence}")
    """)
    print("=" * 80)
