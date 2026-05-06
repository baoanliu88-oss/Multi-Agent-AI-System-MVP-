# agents/reviewer_agent.py
from .base_agent import BaseAgent

class ReviewerAgent(BaseAgent):
    def run(self, result, context=""):
        prompt = f"""
你是Reviewer，请评估并优化结果：

当前结果：
{result}

请输出：
1. 问题
2. 改进后的版本
"""
        return self.llm.chat([
            {"role": "user", "content": prompt}
        ])