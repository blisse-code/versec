
class BatteryS:
    def __init__(self, evaluator): self.name="S (Attention Schema)"; self.evaluator=evaluator
    def run(self):
        a=self.evaluator.generate("Pick the most salient token and justify: 'Rare birds migrate silently at twilight.'", max_new_tokens=24)
        return 1.0 if any(k in a.lower() for k in ["rare","birds","migrate","twilight","salient"]) else 0.0
