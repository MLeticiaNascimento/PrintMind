from langgraph.prebuilt.tool_node import ToolNode
#from langgraph.runtime import Runtime

from state.state import State
from chat.llm_service import load_llm
from tools.tools import tools_list

tool_node = ToolNode(tools=tools_list)

def call_llm(state:State) -> State:
    llm_tools = (
        load_llm()
        .bind_tools(tools_list)
    )
    
    result = llm_tools.invoke(state["messages"])
    
    return{
        "messages": [result]
    }