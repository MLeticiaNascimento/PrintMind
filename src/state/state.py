from typing import TypedDict, Annotated, List, Optional, Dict, Any
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class State(TypedDict):
    messages:Annotated[List[BaseMessage],add_messages]
    intent: Optional[str]
    scene_json: Optional[Dict[str, Any]]
    output_path: Optional[str]
    erros: List[str]