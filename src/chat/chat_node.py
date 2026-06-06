from state.state import State
from chat.llm_node import call_llm


def chat_node(state: State):

    return call_llm(state)