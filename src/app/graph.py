from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver


from state.state import State
from agent.router import router_node
from nodes.agent_node import agent_node
from nodes.geometry_node import geometry_node
from generation.generate_3d_node import generate_3d_node
from generation.validator_node import validator_node
from engine.export import export_node
from chat.chat_node import chat_node



def build_graph():
    builder = StateGraph(State)

    builder.add_node("agent",  agent_node)
    builder.add_node("chat",  chat_node)
    builder.add_node("generate_3d", generate_3d_node)
    builder.add_node("validator", validator_node)
    builder.add_node("geometry", geometry_node)
    builder.add_node("export",export_node)
    
    builder.add_edge(START,"agent")
    builder.add_conditional_edges(
        "agent",
        router_node,{"chat": "chat", "generate_3d": "generate_3d"}
    )
    
    builder.add_edge("chat",END)
    
    #3D pipeline
    builder.add_edge("generate_3d","validator")
    builder.add_edge("validator","geometry")
    builder.add_edge("geometry",END)
    
    return builder.compile(checkpointer=InMemorySaver())