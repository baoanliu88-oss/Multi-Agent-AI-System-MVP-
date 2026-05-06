# main.py

from core.llm import LLM
from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent
from agents.reviewer_agent import ReviewerAgent
from agents.memory_agent import MemoryAgent
from core.orchestrator import Orchestrator

def main():
    llm = LLM()

    planner = PlannerAgent("planner", llm)
    executor = ExecutorAgent("executor", llm)
    reviewer = ReviewerAgent("reviewer", llm)
    memory = MemoryAgent()

    system = Orchestrator(planner, executor, reviewer, memory)

    task = "写一个Python脚本，实现快速排序并解释其时间复杂度"
    result = system.run(task)

    print("\n最终结果：\n", result)

if __name__ == "__main__":
    main()