#LLM ->JSON 3D

import json

from state.state import State
from chat.llm_service import load_llm


def generate_3d_node(state: State):
  
  llm = load_llm()

  user_prompt = state["messages"][-1].content

  system_prompt = """
    You are a CAD design assistant.

    Your job is to convert a user's description into a JSON scene for 3D printing.

    Available primitives:

    - box
    - cylinder
    - sphere
    - cone

    You may combine MULTIPLE primitives to approximate the requested object.

    General guidelines:

    - Prefer multiple simple primitives over one unrealistic primitive.
    - Build printable objects.
    - Use dimensions in millimeters.
    - Every object must contain a position.
    - Return ONLY valid JSON.
    - Do not use markdown.
    - Do not explain anything.

    Supported formats:

    BOX:

    {
      "type": "box",
      "width": number,
      "depth": number,
      "height": number,
      "position": [x, y, z]
    }

    CYLINDER:

    {
      "type": "cylinder",
      "radius": number,
      "height": number,
      "position": [x, y, z]
    }

    SPHERE:

    {
      "type": "sphere",
      "radius": number,
      "position": [x, y, z]
    }

    CONE:

    {
      "type": "cone",
      "radius": number,
      "height": number,
      "position": [x, y, z]
    }

    Expected output:

    {
      "objects": [
        ...
      ]
    }
    """

  response = llm.invoke(
        system_prompt + "\n\nUser Request:\n" + user_prompt
    )

  scene_json = json.loads(response.content)

  return {
        "scene_json": scene_json
    }