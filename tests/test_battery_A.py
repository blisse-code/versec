import os
import pytest

# This test downloads and runs a real HF model (multi-GB, needs GPU/CPU time).
# It's opt-in only: set VERSEC_RUN_INTEGRATION=1 to run it locally.
# See tests/test_batteries_offline.py for the default, fast, no-network coverage.
requires_integration = pytest.mark.skipif(
    not os.environ.get("VERSEC_RUN_INTEGRATION"),
    reason="set VERSEC_RUN_INTEGRATION=1 to run real-model integration tests",
)


@pytest.mark.integration
@requires_integration
def test_battery_A_chain_of_thought():
    from verse_eval.core import VerseEvaluator
    from verse_eval.battery_A_reportability_metacognition import BatteryA

    evaluator = VerseEvaluator(model_name=os.environ.get("HF_MODEL_ID", "Qwen/Qwen2.5-7B-Instruct"))
    battery = BatteryA(evaluator)
    score = battery.run()
    assert 0.0 <= score <= 1.0
