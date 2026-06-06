from pathlib import Path
from state.state import State


def export_node(state: State):

    mesh = state["mesh"]

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "model.stl"

    mesh.export(output_file)

    return {
        "output_path": str(output_file)
    }