import trimesh
from pathlib import Path

objects = [
    {"type": "box", "width": 20, "depth": 30, "height": 10, "x": 0, "y": 0, "z": 5},
    {"type": "cylinder", "radius": 5, "height": 15, "x": 0, "y": 0, "z": 17.5}
]

meshes = []

for obj in objects:
    if obj["type"] == "box":
        mesh = trimesh.creation.box(
            extents=(obj["width"], obj["depth"], obj["height"])
        )

    elif obj["type"] == "cylinder":
        mesh = trimesh.creation.cylinder(
            radius=obj["radius"],
            height=obj["height"],
            sections=32
        )
    else:
        continue

    mesh.apply_translation((obj["x"], obj["y"], obj["z"]))
    meshes.append(mesh)

meshes = [m for m in meshes if not m.is_empty]

final_mesh = trimesh.util.concatenate(meshes)

print("Vertices:", len(final_mesh.vertices))
print("Faces:", len(final_mesh.faces))

output_file = Path.home() / "Downloads" / "castle_test.stl"
final_mesh.export(output_file)

print(f"Saved: {output_file}")