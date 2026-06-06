from generation.schema import Scene
from state.state import State


def validator_node(state: State):

    try:

        validated_scene = Scene.model_validate(
            state["scene_json"]
        )

        return {
            "scene_json": validated_scene.model_dump()
        }

    except Exception as e:

        return {
            "errors": [
                f"Validation error: {str(e)}"
            ]
        }