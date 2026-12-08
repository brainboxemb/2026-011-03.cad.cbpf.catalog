"""Native chamfer corner bracket regression."""
from models.components.corner_bracket.verify.verification import check_sequence, check_requalification_sequence


def test_parameter_sequence(model):
    check = check_requalification_sequence if model.verification == "full" else check_sequence
    check(model, "chamfer")
