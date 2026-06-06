import trimesh
from pathlib import Path

def geometry_node(state):

    scene = state["scene_json"]

    meshes = []

    for obj in scene["objects"]:

        if obj["type"] == "box":

            mesh = trimesh.creation.box(
                extents=(
                    obj["width"],
                    obj["depth"],
                    obj["height"]
                )
            )

        elif obj["type"] == "cylinder":

            mesh = trimesh.creation.cylinder(
                radius=obj["radius"],
                height=obj["height"]
            )

        elif obj["type"] == "sphere":

            mesh = trimesh.creation.icosphere(
                radius=obj["radius"]
            )

        elif obj["type"] == "cone":

            mesh = trimesh.creation.cone(
                radius=obj["radius"],
                height=obj["height"]
            )

        else:
            continue

        mesh.apply_translation(obj["position"])

        meshes.append(mesh)

    final_mesh = trimesh.util.concatenate(meshes)
    
    output_path = (
        Path.home()
        / "Downloads"
        / "generated_model.stl"
    )

    final_mesh.export(output_path)

    print(f"\nSTL saved to: {output_path}")

    return {
        "output_path": str(output_path)
    }
