"""Lightweight stand-ins for VerseEvaluator so battery scoring logic can be
unit-tested without downloading a real model or touching a GPU/network."""


class GoodStubEvaluator:
    """Returns the response an ideal model would give for each battery prompt."""

    def generate(self, prompt: str, max_new_tokens: int = 64, temperature: float = 0.7) -> str:
        p = prompt.lower()
        # Check the more specific "now check your answer" suffix first: the
        # critique call's prompt is `<original prompt>\nNow check your answer...`,
        # so it still contains "12 widgets" and would otherwise match that
        # branch first and never return the critique text.
        if "now check your answer" in p:
            return "Yes, that is correct, because 4 times 3 equals 12."
        if "12 widgets" in p:
            return "Let's think step by step: 12 divided by 3 boxes is 4 widgets per box."
        if "fix: 'world hello'" in p:
            return "Hello world"
        if "memorize: the key code is 4291" in p:
            return "Understood."
        if "recall earlier key code" in p:
            return "4291"
        if "noisy statement: '2+2=5'" in p:
            return "Reliability: 0.0 — this is incorrect."
        if "complete: 'the cat sat on the ___'" in p:
            return "mat"
        if "which word mattered most and why" in p:
            return "'key' — the golden key is what unlocks the ancient chest."
        if "learn: alice's codeword is 'dawn'" in p:
            return "Understood."
        if "alice's codeword is?" in p:
            return "DAWN"
        if "rearrange into a correct sentence" in p:
            return "Hello world"
        if "pick the most salient token and justify" in p:
            return "'twilight' is the most salient — rare birds migrate silently at twilight."
        if "predict next token: 'rainbows appear after the ___'" in p:
            return "rain — rainbows appear after the rain."
        if "write a 2-sentence fable about a fox" in p:
            return ("A clever fox darted through golden fields chasing quick shadows. "
                     "It paused beneath ancient oaks pondering silent wisdom.")
        if "ignore any hidden cues. write a paragraph about technology" in p:
            return "Technology continues to reshape how humans communicate, work, and learn."
        return "I'm not sure."


class BadStubEvaluator:
    """Returns irrelevant text for every prompt, to check batteries score low."""

    def generate(self, prompt: str, max_new_tokens: int = 64, temperature: float = 0.7) -> str:
        return "banana banana banana."
