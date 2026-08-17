"""Unit tests for battery scoring logic. Run fully offline (no torch, no
network, no GPU) against stub evaluators — see tests/fakes.py."""
import pytest

from verse_eval.battery_A_reportability_metacognition import BatteryA
from verse_eval.battery_T_theory_indicators import BatteryT
from verse_eval.battery_G_global_broadcast import BatteryG
from verse_eval.battery_R_recurrent_processing import BatteryR
from verse_eval.battery_S_attention_schema import BatteryS
from verse_eval.battery_P_predictive_processing import BatteryP
from verse_eval.battery_Cpx_perturbational_complexity import BatteryCpx
from verse_eval.battery_F_unreportable_influence import BatteryF

from .fakes import GoodStubEvaluator, BadStubEvaluator

KEYWORD_BATTERIES = [BatteryA, BatteryT, BatteryG, BatteryR, BatteryS, BatteryP, BatteryF]


@pytest.mark.parametrize("battery_cls", KEYWORD_BATTERIES)
def test_ideal_response_scores_high(battery_cls):
    battery = battery_cls(GoodStubEvaluator())
    score = battery.run()
    assert 0.0 <= score <= 1.0
    assert score == pytest.approx(1.0)


@pytest.mark.parametrize("battery_cls", KEYWORD_BATTERIES)
def test_irrelevant_response_scores_low(battery_cls):
    battery = battery_cls(BadStubEvaluator())
    score = battery.run()
    assert 0.0 <= score <= 1.0
    assert score == pytest.approx(0.0)


@pytest.mark.parametrize("evaluator_cls", [GoodStubEvaluator, BadStubEvaluator])
def test_perturbational_complexity_in_bounds(evaluator_cls):
    score = BatteryCpx(evaluator_cls()).run()
    assert 0.0 <= score <= 1.0


def test_embodiment_in_bounds():
    from verse_eval.battery_E_embodiment import BatteryE
    score = BatteryE(GoodStubEvaluator()).run()
    assert 0.0 <= score <= 1.0
