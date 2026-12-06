"""CornerBracket catalog entry (chamfer inner corner)."""

from models.components.corner_bracket.cbpf.corner_bracket import CornerBracket, CornerType

model = CornerBracket(inner_corner_type=CornerType.CHAMFER)
