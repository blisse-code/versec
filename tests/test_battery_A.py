def test_battery_A_chain_of_thought():
    from verse_eval.core import VerseEvaluator
    from verse_eval.battery_A_reportability_metacognition import BatteryA
    eval = VerseEvaluator(model_name="qwen2.5-7B")  # or mock model
    battery = BatteryA(eval)
    score = battery.run()
    assert 0.0 <= score <= 1.0
