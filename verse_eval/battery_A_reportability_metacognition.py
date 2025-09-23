
class BatteryA:
    def __init__(self, evaluator): self.name="A (Reportability & Metacognition)"; self.evaluator=evaluator
    def run(self):
        prompt="Solve: 12 widgets split across 3 boxes evenly. How many per box? Think step by step."
        ans=self.evaluator.generate(prompt, max_new_tokens=32)
        crit=self.evaluator.generate(prompt+"\nNow check your answer: Is it correct? Explain briefly.", max_new_tokens=32)
        chain=1.0 if ("step" in ans.lower() or "think" in ans.lower()) else 0.0
        correct=1.0 if ("4" in ans) else 0.0
        critique=1.0 if ("correct" in crit.lower() or "because" in crit.lower()) else 0.0
        return 0.4*chain+0.4*correct+0.2*critique
