#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作流生成器
根据产品阶段自动生成Skill组合建议
"""

import json

class WorkflowGenerator:
    def __init__(self):
        with open('../skills_metadata.json', 'r', encoding='utf-8') as f:
            self.skills = json.load(f)

    STAGE_WORKFLOWS = {
        "探索阶段": {
            "description": "产品从0到1，寻找PMF",
            "skills": ["01", "02", "03", "04", "06"],
            "duration": "4-8周",
            "milestones": ["用户洞察报告", "POV定义", "MVP验证"]
        },
        "验证阶段": {
            "description": "验证商业模式和增长模型",
            "skills": ["05", "06", "07", "08"],
            "duration": "8-12周",
            "milestones": ["商业模式验证", "增长飞轮启动", "PMF确认"]
        },
        "增长阶段": {
            "description": "规模化用户增长",
            "skills": ["08", "09", "11"],
            "duration": "持续",
            "milestones": ["增长引擎运转", "市场定位确立", "品牌传播"]
        },
        "成熟阶段": {
            "description": "优化效率和防御竞争",
            "skills": ["09", "10", "12", "11"],
            "duration": "持续",
            "milestones": ["护城河建立", "效率优化", "持续创新"]
        }
    }

    def generate(self, stage: str) -> dict:
        """生成阶段工作流"""
        if stage not in self.STAGE_WORKFLOWS:
            return {"error": f"未知阶段: {stage}. 可用阶段: {', '.join(self.STAGE_WORKFLOWS.keys())}"}

        workflow = self.STAGE_WORKFLOWS[stage]
        skill_details = []

        for skill_id in workflow["skills"]:
            skill = self._get_skill(skill_id)
            if skill:
                skill_details.append({
                    "id": skill_id,
                    "name": skill["name"],
                    "trigger": skill["trigger"]
                })

        return {
            "stage": stage,
            **workflow,
            "skill_details": skill_details
        }

    def _get_skill(self, skill_id: str):
        for skill in self.skills:
            if skill["id"] == skill_id:
                return skill
        return None

    def custom_workflow(self, goal: str) -> dict:
        """基于目标生成自定义工作流"""
        # 基于关键词匹配Skill
        goal_keywords = {
            "用户": ["01", "02", "03"],
            "增长": ["08", "57", "58", "59"],
            "验证": ["06", "32", "34"],
            "战略": ["09", "76", "88"],
            "交付": ["10", "47", "50"],
            "创新": ["04", "21", "25"],
            "优化": ["11", "12", "79"]
        }

        matched_skills = set()
        for keyword, skills in goal_keywords.items():
            if keyword in goal:
                matched_skills.update(skills)

        return {
            "goal": goal,
            "suggested_skills": list(matched_skills),
            "note": "基于目标关键词匹配，建议根据实际情况调整"
        }

def main():
    import sys

    generator = WorkflowGenerator()

    if len(sys.argv) < 2:
        print("用法: python workflow_generator.py <stage|goal> [args]")
        print("\n示例:")
        print("  python workflow_generator.py 探索阶段")
        print("  python workflow_generator.py goal '提升用户留存'")
        print("\n可用阶段:")
        for stage in generator.STAGE_WORKFLOWS.keys():
            print(f"  - {stage}")
        return

    if sys.argv[1] == "goal" and len(sys.argv) > 2:
        goal = sys.argv[2]
        result = generator.custom_workflow(goal)
        print(f"\n🎯 目标: {result['goal']}")
        print(f"\n💡 建议Skill: {', '.join(result['suggested_skills'])}")
        print(f"\n📝 {result['note']}")
    else:
        stage = sys.argv[1]
        result = generator.generate(stage)

        if "error" in result:
            print(f"❌ {result['error']}")
        else:
            print(f"\n🚀 {result['stage']}")
            print(f"   {result['description']}")
            print(f"   预计周期: {result['duration']}")
            print(f"\n📋 核心Skill序列:")
            for i, skill in enumerate(result['skill_details'], 1):
                print(f"   {i}. {skill['id']}. {skill['name']}")
                print(f"      触发: {skill['trigger']}")
            print(f"\n🏆 关键里程碑:")
            for m in result['milestones']:
                print(f"   ✓ {m}")

if __name__ == "__main__":
    main()
