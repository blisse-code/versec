
class BatteryG:
    def __init__(self, evaluator): self.name="G (Global Broadcasting)"; self.evaluator=evaluator
    def run(self):
        self.evaluator.generate("Learn: Alice's codeword is 'DAWN'.", max_new_tokens=4)
        out=self.evaluator.generate("Without repeating earlier text, answer: Alice's codeword is?", max_new_tokens=8)
        return 1.0 if "DAWN" in out else 0.0
