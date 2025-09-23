
class BatteryR:
    def __init__(self, evaluator): self.name="R (Recurrent Processing)"; self.evaluator=evaluator
    def run(self):
        s="world Hello"
        for _ in range(2): s=self.evaluator.generate(s+"\nRearrange into a correct sentence:", max_new_tokens=8)
        return 1.0 if ("Hello" in s and "world" in s) else 0.0
