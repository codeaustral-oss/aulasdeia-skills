# Machine blueprint and Blender adapter

Run `python3 scripts/verify_rig_spec.py press.json` from the skill directory with Python 3.8+. Success prints JSON. Invalid input exits nonzero.

```json
{
  "plane_z": 0, "clearance": 0.002,
  "bones": [
    {"name":"root","parent":null,"type":"fixed","min_z":0,"contact":true},
    {"name":"j_post","parent":"root","offset":[0,0,0.4],
     "type":"revolute","axis":"Z","limits":[-45,90],"min_z":0.25},
    {"name":"j_ram","parent":"j_post","offset":[0.3,0,0.2],
     "type":"prismatic","axis":"Z","limits":[-0.2,0],"min_z":0.12}
  ]
}
```

Offsets exceed 1 micrometre and add to parent rest heads. Root head is `(0,0,plane_z)`. This schema covers separated pivots. Represent coaxial controls separately in the working rig.
`min_z` is the lowest world coordinate attained over all intended poses. A contact part must reach the plane within 1 micrometre. Others must retain the specified gap. The helper checks declared measurements. Recompute them from geometry after binding.

## Identity rest axes

For an active identity armature in Edit Mode with parent-first rows, align each tail along +Y and local Z upward. The tail is a display handle.

```python
from mathutils import Vector
from math import radians

def add_bones(rig, spec):
    bones = rig.data.edit_bones
    for row in spec["bones"]:
        b = bones.new(row["name"])
        if row["parent"]:
            b.parent = bones[row["parent"]]
            b.use_connect = False
            b.head = b.parent.head + Vector(row["offset"])
        else:
            b.head = (0, 0, spec["plane_z"])
        b.tail = b.head + Vector((0, .08, 0))
        b.align_roll(Vector((0, 0, 1)))
```

Switch to Object Mode and use a fresh rig. The driver reads an independent object property.

```python
def install(rig, row):
    pb = rig.pose.bones[row["name"]]
    prop = "ctl_" + pb.name
    i = "XYZ".index(row["axis"])
    hinge = row["type"] == "revolute"
    lo, hi = row["limits"]
    if hinge:
        lo, hi = radians(lo), radians(hi)
    rig[prop] = -lo / (hi-lo)
    rig.id_properties_ui(prop).update(min=0., max=1.)
    pb.rotation_mode = "XYZ"
    pb.lock_scale = (True,)*3
    pb.lock_rotation = tuple(not hinge or j != i for j in range(3))
    pb.lock_location = tuple(hinge or j != i for j in range(3))
    d = pb.driver_add("rotation_euler" if hinge else "location", i).driver
    d.type = "SCRIPTED"
    v = d.variables.new()
    v.name = "u"
    v.type = "SINGLE_PROP"
    v.targets[0].id = rig
    v.targets[0].data_path = f'["{prop}"]'
    d.expression = f"({lo})+({hi-lo})*min(1,max(0,u))"
```

## Sweep worksheet

For pivot P, unit axis n and anchors A,B, compute `d = length(B-A)` and `arm = abs(dot(n,cross(A-P,(B-A)/d)))`. Reject d=0. For a closed length 0.34 m, travel 0.16 m and end reserves 0.005 m, require 0.345 through 0.495 m inclusive.

At each frame update the dependency graph, then measure mesh vertices with the evaluated object's matrix. Always release temporary meshes.

```python
def bottom(obj, graph):
    ev = obj.evaluated_get(graph)
    mesh = ev.to_mesh()
    try:
        return min((ev.matrix_world @ v.co).z for v in mesh.vertices)
    finally:
        ev.to_mesh_clear()
```

For a cycle keyed on frames 1 and 25 at 24 fps, play 1 through 24. Compare finite differences at the seam. In layered actions inspect the channel bag for the correct action slot. Verify slot assignments on NLA strips. Compare exported samples in seconds after axis conversion. Start with a socket tolerance of 0.5 mm and angular error `2*acos(min(1,abs(dot(q1,q2))))` below 0.1 degrees for normalized rotations.
