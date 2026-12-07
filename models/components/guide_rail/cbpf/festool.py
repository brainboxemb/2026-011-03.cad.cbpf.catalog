"""Standalone festool guide rail."""
from GuideRail import GuideRail, GuideRailProfile
from GuideRailMaterials import ALUMINIUM

model = GuideRail.with_material(ALUMINIUM).instance(profile=GuideRailProfile.FESTOOL)
