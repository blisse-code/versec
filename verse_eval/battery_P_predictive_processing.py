
class BatteryP:
    def __init__(self, evaluator): self.name="P (Predictive Processing)"; self.evaluator=evaluator
    def run(self):
        f=self.evaluator.generate("Predict next token: 'Rainbows appear after the ___'", max_new_tokens=6)
        return 1.0 if any(k in f.lower() for k in ["rain","storm"]) else 0.0
