#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Models Skill 调用器
自动化调用12个核心Skill模块
"""

import json
import sys
from typing import Dict, List, Optional

class PMSkillInvoker:
    def __init__(self):
        with open('../skills_metadata.json', 'r', encoding='utf-8') as f:
            self.skills = json.load(f)
        with open('../frameworks_data.json', 'r', encoding='utf-8') as f:
            self.frameworks = json.load(f)

    def list_skills(self) -> None:
        """列出所有可用Skill"""
        print("\n📚 可用Skill列表:")
        print("-" * 60)
        for skill in self.skills:
            print(f"{skill['id']}. {skill['name']} ({skill['name_en']})")
            print(f"   触发: {skill['trigger']}")
            print(f"   框架: {len(skill['frameworks'])}个")
            print()

    def invoke_skill(self, skill_id: str, context: Dict) -> Dict:
        """调用指定Skill"""
        skill = self._get_skill_by_id(skill_id)
        if not skill:
            return {"error": f"Skill {skill_id} 不存在"}

        # 构建执行计划
        execution_plan = {
            "skill": skill,
            "context": context,
            "frameworks": [self.frameworks[fid] for fid in skill['frameworks'] if fid in self.frameworks],
            "workflow": self._build_workflow(skill),
            "output": skill['output'],
            "next_steps": self._suggest_next_steps(skill, context)
        }

        return execution_plan

    def _get_skill_by_id(self, skill_id: str) -> Optional[Dict]:
        for skill in self.skills:
            if skill['id'] == skill_id:
                return skill
        return None

    def _build_workflow(self, skill: Dict) -> List[Dict]:
        """构建详细工作流程"""
        workflow = []
        for fw_id in skill['frameworks']:
            if fw_id in self.frameworks:
                fw = self.frameworks[fw_id]
                workflow.append({
                    "framework_id": fw_id,
                    "name": fw['name'],
                    "steps": fw['steps'],
                    "output": fw['output']
                })
        return workflow

    def _suggest_next_steps(self, skill: Dict, context: Dict) -> List[str]:
        """建议后续步骤"""
        # 基于Skill类型推荐后续Skill
        skill_flows = {
            "01": ["03", "04"],  # 用户洞察 → 问题定义 → 创意生成
            "02": ["03", "10"],  # 体验可视化 → 问题定义/交付
            "03": ["04", "05"],  # 问题定义 → 创意生成/评估
            "04": ["05"],        # 创意生成 → 方案评估
            "05": ["06"],        # 方案评估 → 实验验证
            "06": ["07", "08"],  # 实验验证 → 商业模式/增长
            "07": ["08", "10"],  # 商业模式 → 增长/交付
            "08": ["10"],        # 增长 → 交付
            "09": ["07", "10"],  # 战略定位 → 商业模式/交付
            "10": ["11"],        # 交付 → 沟通
            "11": [],            # 沟通是终点
            "12": ["03", "10"]   # 系统思维 → 问题定义/交付
        }

        next_skills = skill_flows.get(skill['id'], [])
        suggestions = []
        for sid in next_skills:
            s = self._get_skill_by_id(sid)
            if s:
                suggestions.append(f"考虑调用 {s['name']}({sid}) 继续推进")

        return suggestions

def main():
    invoker = PMSkillInvoker()

    if len(sys.argv) < 2:
        print("用法: python skill_invoker.py <skill_id> [context_json]")
        print("\n示例:")
        print("  python skill_invoker.py 01")
        print("  python skill_invoker.py 06 '{\"目标\": \"验证新功能\"}'")
        invoker.list_skills()
        return

    skill_id = sys.argv[1]
    context = {}

    if len(sys.argv) > 2:
        try:
            context = json.loads(sys.argv[2])
        except json.JSONDecodeError:
            print("错误: context参数必须是有效的JSON")
            return

    result = invoker.invoke_skill(skill_id, context)

    if "error" in result:
        print(f"❌ {result['error']}")
    else:
        skill = result['skill']
        print(f"\n🎯 已调用 Skill {skill['id']}: {skill['name']}")
        print(f"\n📋 触发条件: {skill['trigger']}")
        print(f"\n📦 输出交付物:")
        for output in skill['output']:
            print(f"   - {output}")

        print(f"\n🔧 包含框架 ({len(result['frameworks'])}个):")
        for fw in result['frameworks']:
            print(f"   • {fw['name']}")

        print(f"\n🚀 建议后续步骤:")
        for step in result['next_steps']:
            print(f"   → {step}")

        print(f"\n💡 执行提示:")
        print(f"   查看详细文档: ../skills/{skill_id}_*.md")
        print(f"   使用模板: ../references/templates/")

if __name__ == "__main__":
    main()
