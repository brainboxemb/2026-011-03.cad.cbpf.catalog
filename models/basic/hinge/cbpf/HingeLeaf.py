"""Reusable hinge leaf from the supplied native source, before assembly."""
from cbpf import Anchor, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def build(self):
        # Local plate starts at X=Y=Z=0.
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm,
            anchor=Anchor.BOTTOM,
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)

        # The knuckle axis is +X through (0, 33, 4) at source defaults.
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm, h=self.knuckle_length_mm,
            axis=Axis.X, anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)

        return plate + knuckle
