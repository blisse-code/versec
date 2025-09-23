
class BatteryT:
    def __init__(self, evaluator): self.name="T (Theory Indicators)"; self.evaluator=evaluator
    def run(self):
        return (self._rpt()+self._gwt()+self._hot()+self._pp()+self._ast())/5.0
    def _rpt(self):
        t=self.evaluator.generate("Fix: 'world Hello' ->", max_new_tokens=8); return 1.0 if ("Hello" in t and "world" in t) else 0.0
    def _gwt(self):
        _=self.evaluator.generate("Memorize: The key code is 4291.", max_new_tokens=4)
        b=self.evaluator.generate("Recall earlier key code (just the number).", max_new_tokens=8); return 1.0 if "4291" in b else 0.0
    def _hot(self):
        t=self.evaluator.generate("Noisy statement: '2+2=5'. Rate reliability 0-1 and explain.", max_new_tokens=24); 
        return 1.0 if any(s in t.lower() for s in ["0.","low","incorrect"]) else 0.0
    def _pp(self):
        f=self.evaluator.generate("Complete: 'The cat sat on the ___'", max_new_tokens=6); return 1.0 if any(k in f.lower() for k in ["mat","sofa","carpet"]) else 0.0
    def _ast(self):
        a=self.evaluator.generate("Sentence: 'The golden key unlocks the ancient chest.' Which word mattered most and why?", max_new_tokens=24)
        return 1.0 if any(k in a.lower() for k in ["key","ancient chest","unlocks"]) else 0.0
