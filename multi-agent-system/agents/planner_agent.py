# agents/planner_agent.py
from .base_agent import BaseAgent

class PlannerAgent(BaseAgent):
    def run(self, task, context=""):
        prompt = f"""
你是一个任务规划专家，请将任务拆解为步骤：

任务：
{task}

输出格式：
1. ...
2. ...
"""
        return self.llm.chat([
            {"role": "user", "content": prompt}
        ])