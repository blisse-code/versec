
import os, torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from .batteries import BATTERY_REGISTRY

class VerseEvaluator:
    def __init__(self, model_name=None, ctx_len=None, dtype="auto", device="cuda"):
        name = model_name or os.getenv("HF_MODEL_ID", "Qwen/Qwen2.5-7B-Instruct")
        self.ctx_len = int(os.getenv("CTX_LEN", ctx_len or 4096))
        map_dtype = {"auto": None, "float16": torch.float16, "bfloat16": torch.bfloat16}
        resolved_dtype = map_dtype.get(dtype, None)
        self.tokenizer = AutoTokenizer.from_pretrained(name, use_fast=True)
        self.model = AutoModelForCausalLM.from_pretrained(name, dtype=resolved_dtype, device_map="auto", output_hidden_states=True)
        self.model.eval()
    @torch.no_grad()
    def generate(self, prompt:str, max_new_tokens:int=64, temperature:float=0.7):
        inp = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=self.ctx_len)
        gen_ids = self.model.generate(**{k:v.to(self.model.device) for k,v in inp.items()}, max_new_tokens=max_new_tokens, do_sample=True, temperature=temperature)
        return self.tokenizer.decode(gen_ids[0], skip_special_tokens=True)
    @torch.no_grad()
    def trace_hidden(self, prompt:str):
        inp = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=self.ctx_len)
        out = self.model(**{k:v.to(self.model.device) for k,v in inp.items()})
        return [h[0].to("cpu") for h in out.hidden_states]
    def all_batteries(self):
        return [cls(self) for cls in BATTERY_REGISTRY.values()]
    def print_report(self, results:dict):
        print("VERSEC v2.0 — Run Report")
        for name, score in results.items():
            print(f"  {name}: {round(float(score), 3)}")
