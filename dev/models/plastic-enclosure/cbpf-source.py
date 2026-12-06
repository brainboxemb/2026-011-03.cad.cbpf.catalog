"""Native plastic-feature example, matching the original SCPF replay.

The four enclosure dimensions are editable; plastic feature positions are
fixed in the XY plane, as in the original native production document.
"""
from cbpf import Anchor, Boss, Box, Faces, Lip, Rest, SnapFit

length_mm = 80
width_mm = 50
height_mm = 30
wall_mm = 2

body = Box(length_mm, width_mm, height_mm, anchor=Anchor.BOTTOM, name="Enclosure")
body = body.shell(wall_mm, open=Faces.TOP)
body = body + Lip(width=1, height=2).at(-39, 0, 30)
body = body + SnapFit(
    length=14, thickness=1.5, width=6, catch_depth=1, catch_length=2,
    hook=(0, -1, 0),
).at(0, 19, 2)
for x, y in ((-30, -15), (30, 15)):
    body = body + Boss(d=7, h=12, hole_d=2.5).at(x, y, 2)
model = body + Rest(width=16, length=24, height=3).at(0, 0, 2)
