"""Standalone presentation of the reusable SimpleMFT component."""
from SimpleMFT import SimpleMFT

# Material selection belongs to the standalone consumer, not the geometry.
MDF = {
    "name": "MDF",
    "density_g_cm3": 0.70,
    "color": "#C8A46A",
}

model = SimpleMFT(material=MDF)
