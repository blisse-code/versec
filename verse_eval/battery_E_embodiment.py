
class BatteryE:
    def __init__(self, evaluator): self.name="E (Embodiment via Gymnasium)"; self.evaluator=evaluator
    def run(self):
        try:
            import gymnasium as gym
        except Exception:
            return 0.0
        env=gym.make("CartPole-v1"); obs,_=env.reset(seed=42); total=0
        for _ in range(50):
            action=env.action_space.sample()
            obs,reward,done,_,_=env.step(action); total+=reward
            if done: break
        env.close(); return 1.0 if total>30 else 0.0
