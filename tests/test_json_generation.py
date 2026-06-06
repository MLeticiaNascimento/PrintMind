from chat.llm_service import load_llm

llm = load_llm()

prompt = """
You are a 3D CAD assistant.

Convert the user request into JSON.

Available shapes:
- box
- cylinder
- sphere

For every object provide:

- type
- width
- depth
- height
- radius (if cylinder)
- x
- y
- z

Return ONLY JSON.

User request:
Create a medieval castle with one tower.
"""
response = llm.invoke(prompt)

print(response.content)