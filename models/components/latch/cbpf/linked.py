"""Actual nested linked reuse of the qualified eight-body Latch."""
from cbpf import assembly
from Latch import Latch

STEEL = ("Galvanized steel", 7.85, "#B7BDC2")
SPRING_STEEL = ("Spring steel", 7.85, "#9EA5AB")


@assembly
class LinkedLatchQualification:
    def build(self):
        latch = Latch
        latch.instance(name="First latch", steel=STEEL, spring_steel=SPRING_STEEL).at()
        latch.instance(name="Second latch", steel=STEEL, spring_steel=SPRING_STEEL).at(x=100)


model = LinkedLatchQualification()
