import pytest

from rocketpy.exceptions import StochasticValueError
from rocketpy.motors import GenericMotor
from rocketpy.stochastic import StochasticSolidMotor


def test_stochastic_generic_motor_create_object(stochastic_generic_motor):
    obj = stochastic_generic_motor.create_object()
    assert isinstance(obj, GenericMotor)


def test_stochastic_solid_motor_rejects_varying_grain_number(cesaroni_m1670):
    with pytest.raises(StochasticValueError, match="grain_number.*cannot be varied"):
        StochasticSolidMotor(cesaroni_m1670, grain_number=[4, 5, 6])


def test_stochastic_solid_motor_accepts_single_grain_number(cesaroni_m1670):
    stochastic = StochasticSolidMotor(cesaroni_m1670, grain_number=[5])
    assert stochastic.create_object().grain_number == 5
