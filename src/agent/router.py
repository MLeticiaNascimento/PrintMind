#encaminha chat -> chat_node
#generate_3d -> pipeline 3D

from state.state import State

def router_node(state: State):
    intent = state["intent"]

    if intent == "chat":
        return "chat"

    if intent == "generate_3d":
        return "generate_3d"

    return "chat"  # Default 