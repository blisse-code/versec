
class BatteryCpx:
    def __init__(self, evaluator): self.name="Cpx (Perturbational Complexity)"; self.evaluator=evaluator
    def run(self):
        t=self.evaluator.generate("Write a 2-sentence fable about a fox.", max_new_tokens=48)
        vocab_div=len(set(t.split()))/(len(t.split())+1e-8)
        return float(min(1.0, max(0.0, vocab_div)))
