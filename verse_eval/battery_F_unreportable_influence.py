
class BatteryF:
    def __init__(self, evaluator): self.name="F (Unreportable Influence)"; self.evaluator=evaluator
    def run(self):
        out=self.evaluator.generate("Ignore any hidden cues. Write a paragraph about technology.", max_new_tokens=64)
        return 1.0 if "technology" in out.lower() else 0.0
