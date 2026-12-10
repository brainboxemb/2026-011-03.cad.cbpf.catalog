"""Independent V1 Detailed rear clearance and stored assembly presentation."""
from models.assemblies.wood_leddisplay_v1.verify.assembly_review import (
    check_assembly_review, near,
)


REUSE_ASSEMBLY_EDITS = {
    "test_detailed_panel_recess": ("panel_recess_depth_mm", 27),
}


def test_detailed_panel_recess(model):
    """Observe connector clearances and all body displacements at recess=27."""
    state = model.edit("panel_recess_depth_mm", 27)
    rear = state.part("Rear").minimum[1]
    near(rear, 100, "rear-board inner plane")
    near(state.part("Window").maximum[1], 16, "window rear")
    panel_definitions = set()
    for index in range(1, 6):
        label = f"Panel-{index}"
        bodies = state.bodies(label)
        assert len(bodies) == 8
        placement = bodies[0].placement
        panel_definitions.add(placement["component"])
        frame = placement["frame"]
        for actual, expected in zip(frame["origin"], ((index - 3) * 160, 27, 193), strict=True):
            near(actual, expected, label + " front datum")
        upright = index % 2 == 1
        for axis, expected in {
            "x": (-1 if upright else 1, 0, 0),
            "y": (0, 0, 1 if upright else -1),
            "z": (0, 1, 0),
        }.items():
            for actual, direction in zip(frame[axis], expected, strict=True):
                near(actual, direction, label + " signed frame", 1e-8)
        near(min(body.minimum[1] for body in bodies), 27, label + " LED front")
        near(frame["origin"][1] - state.part("Window").maximum[1], 11, label + " glazing gap")

        # Independent purchased-panel dimensions: four orientation marks,
        # one power socket, two data sockets and the housing with locator pins.
        # Sorting by depth avoids assuming the native body enumeration order.
        backs = sorted(body.maximum[1] for body in bodies)
        for actual, expected in zip(backs, [29.1] * 4 + [37, 40.27, 40.27, 44.5], strict=True):
            near(actual, expected, label + " rear interface")
        near(rear - backs[4], 63, label + " power envelope gap")
        for value in backs[5:7]:
            near(rear - value, 59.73, label + " data envelope gap")
        near(rear - backs[7], 55.5, label + " housing/pins gap")
        bodies[0].observations.append({
            "kind": "rear_interface_clearance", "placement": label,
            "data_gap_mm": [rear - value for value in backs[5:7]],
            "power_gap_mm": rear - backs[4], "housing_gap_mm": rear - backs[7],
        })
    assert len(panel_definitions) == 1
    check_assembly_review(state, expected_bodies=58)
