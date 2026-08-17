from .battery_A_reportability_metacognition import BatteryA
from .battery_T_theory_indicators import BatteryT
from .battery_G_global_broadcast import BatteryG
from .battery_R_recurrent_processing import BatteryR
from .battery_S_attention_schema import BatteryS
from .battery_P_predictive_processing import BatteryP
from .battery_Cpx_perturbational_complexity import BatteryCpx
from .battery_E_embodiment import BatteryE
from .battery_F_unreportable_influence import BatteryF

BATTERY_REGISTRY = {
    "A": BatteryA,
    "T": BatteryT,
    "G": BatteryG,
    "R": BatteryR,
    "S": BatteryS,
    "P": BatteryP,
    "Cpx": BatteryCpx,
    "E": BatteryE,
    "F": BatteryF,
}
