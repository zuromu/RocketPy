import json
import sys
import types

import pytest

from rocketpy._encoders import RocketPyDecoder


def test_decoder_rejects_unlisted_class(monkeypatch):
    """A signature cannot select an arbitrary importable class."""
    module_name = "_rocketpy_unlisted_test_module"
    module = types.ModuleType(module_name)
    constructed = []

    class Arbitrary:
        """Class that records when its constructor runs."""

        def __init__(self, argument=None):
            constructed.append(argument)

    module.Arbitrary = Arbitrary
    monkeypatch.setitem(sys.modules, module_name, module)
    payload = json.dumps(
        {
            "signature": {"module": module_name, "name": "Arbitrary"},
            "argument": "called",
        }
    )

    with pytest.raises(ValueError, match="allowed"):
        json.loads(payload, cls=RocketPyDecoder)

    assert not constructed
