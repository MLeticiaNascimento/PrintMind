#interpreta ultima mensagem do usuário e define intenção

import json
from langchain_core.messages import AIMessage
from state.state import State
from chat.llm_service import load_llm

def agent_node(state: State):
    
    llm = load_llm()

    user_message = state["messages"][-1].content.lower()

    prompt = f"""
You are an intent classifier for PrintMind.

Classify the request into exactly one intent:

- chat
- generate_3d

chat:
Questions about 3D printers, hardware, calibration,
maintenance, troubleshooting, firmware and print quality.

generate_3d:
Requests to create a 3D printable object,
STL model, bracket, support, holder,
mechanical part or physical object.

Return ONLY valid JSON:

{{
  "intent": "chat"
}}

User:
{user_message}
"""

    response = llm.invoke(prompt)
    raw_response = response.content.strip()
    
    print("\nAGENT RESPONSE:")
    print(raw_response)

    try:
        data = json.loads(raw_response)

    except Exception:

        # fallback simples
        if "generate_3d" in raw_response.lower():
            data = {"intent": "generate_3d"}
        else:
            data = {"intent": "chat"}

    return {
        "intent": data["intent"]
    }
    
