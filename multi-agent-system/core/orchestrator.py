# core/orchestrator.py

class Orchestrator:
    def __init__(self, planner, executor, reviewer, memory):
        self.planner = planner
        self.executor = executor
        self.reviewer = reviewer
        self.memory = memory

    def run(self, task):
        print("🧠 Planning...")
        plan = self.planner.run(task)
        print(plan)

        steps = [s for s in plan.split("\n") if s.strip()]

        results = []

        for step in steps:
            print(f"\n🚀 Executing: {step}")

            context = self.memory.get_context()

            for _ in range(3):  # 最多3轮迭代
                result = self.executor.run(step, context)
                print("Result:", result)

                review = self.reviewer.run(result, context)
                print("Review:", review)

                if "无需修改" in review or "Looks good" in review:
                    break

            self.memory.add(result)
            results.append(review)

        return "\n".join(results)