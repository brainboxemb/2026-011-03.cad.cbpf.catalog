"""Native chamfer corner bracket regression."""
from models.components.corner_bracket.verify.verification import check_sequence


def test_parameter_sequence(model):
    check_sequence(model, "chamfer")
