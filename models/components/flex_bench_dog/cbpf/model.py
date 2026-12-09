"""Standalone presentation of the reusable FlexBenchDog component."""
from cbpf import *
import FlexBenchDog

# One independent Installed checkbox; unchecked means Free.
installed = Parameter("installed", 0, unit="")
model = FlexBenchDog.FlexBenchDog.instance(installed=installed)
model.configure(
    active="Normal",
    columns=(installed,),
    rows={"Normal": (0,)},
    drives={"Installed": (installed, 1)},
)
