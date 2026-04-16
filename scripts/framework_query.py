#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Models skills 框架查询工具
快速查询100个框架的详细信息
"""

import json
import sys
from typing import List, Dict

class FrameworkQuery:
    def __init__(self):
        with open('../frameworks_data.json', 'r', encoding='utf-8') as f:
            self.frameworks = json.load(f)

    def search(self, keyword: str) -> List[Dict]:
        """搜索框架"""
        results = []
        keyword = keyword.lower()

        for fw_id, fw in self.frameworks.items():
            if (keyword in fw['name'].lower() or 
                keyword in fw['description'].lower() or
                keyword in fw['category'].lower()):
                results.append({"id": fw_id, **fw})

        return results

    def get_by_category(self, category: str) -> List[Dict]:
        """按类别获取框架"""
        results = []
        for fw_id, fw in self.frameworks.items():
            if fw['category'] == category:
                results.append({"id": fw_id, **fw})
        return results

    def list_categories(self) -> List[str]:
        """列出所有类别"""
        categories = set()
        for fw in self.frameworks.values():
            categories.add(fw['category'])
        return sorted(list(categories))

    def show_detail(self, fw_id: str) -> None:
        """显示框架详情"""
        if fw_id not in self.frameworks:
            print(f"❌ 框架 {fw_id} 不存在")
            return

        fw = self.frameworks[fw_id]
        print(f"\n📌 {fw_id}. {fw['name']}")
        print(f"   类别: {fw['category']}")
        print(f"\n   {fw['description']}")
        print(f"\n   关键步骤:")
        for i, step in enumerate(fw['steps'], 1):
            print(f"      {i}. {step}")
        print(f"\n   输出: {fw['output']}")
        print(f"\n   工具: {', '.join(fw['tools'])}")

def main():
    query = FrameworkQuery()

    if len(sys.argv) < 2:
        print("用法: python framework_query.py <command> [args]")
        print("\n命令:")
        print("  search <keyword>    搜索框架")
        print("  category <name>       按类别列出")
        print("  categories            列出所有类别")
        print("  show <id>             显示详情")
        print("  list                  列出所有框架")
        return

    command = sys.argv[1]

    if command == "search" and len(sys.argv) > 2:
        keyword = sys.argv[2]
        results = query.search(keyword)
        print(f"\n🔍 搜索 '{keyword}' 找到 {len(results)} 个结果:")
        for r in results:
            print(f"   {r['id']}. {r['name']} ({r['category']})")

    elif command == "category" and len(sys.argv) > 2:
        category = sys.argv[2]
        results = query.get_by_category(category)
        print(f"\n📂 类别 '{category}' 包含 {len(results)} 个框架:")
        for r in results:
            print(f"   {r['id']}. {r['name']}")

    elif command == "categories":
        categories = query.list_categories()
        print("\n📚 所有类别:")
        for cat in categories:
            count = len(query.get_by_category(cat))
            print(f"   {cat} ({count})")

    elif command == "show" and len(sys.argv) > 2:
        query.show_detail(sys.argv[2])

    elif command == "list":
        print("\n📋 所有框架列表:")
        for fw_id in sorted(query.frameworks.keys(), key=int):
            fw = query.frameworks[fw_id]
            print(f"   {fw_id}. {fw['name']}")

    else:
        print("❌ 未知命令")

if __name__ == "__main__":
    main()
