# agents/executor_agent.py
from .base_agent import BaseAgent

class ExecutorAgent(BaseAgent):
    def run(self, step, context=""):
        prompt = f"""
你是执行Agent，请完成以下步骤：

步骤：
{step}

上下文：
{context}
"""
        return self.llm.chat([
            {"role": "user", "content": prompt}
        ])