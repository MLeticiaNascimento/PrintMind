PrintMind

    PrintMind is an AI-powered assistant for 3D printing that combines conversational support with automatic 3D model generation.

The system can:

    Answer questions about 3D printers and printing processes.
    Troubleshoot common printing issues.
    Generate 3D-printable models from natural language descriptions.
    Convert AI-generated geometric scenes into STL files using Trimesh.
    Route requests through specialized LangGraph workflows.


PrintMind can help with:

    Bed leveling
    Nozzle clogging
    Extrusion issues
    Temperature calibration
    Slicer settings
    Print quality problems
    Printer maintenance
    Firmware questions
    AI STL Generation

    Users can describe an object in natural language,PrintMind converts the description into a structured JSON scene composed of geometric primitives:

    Box
    Cylinder
    Sphere
    Cone

    The geometry is then converted into a mesh and exported as an STL file.

Tech Stack
    Python
    LangGraph
    LangChain
    Ollama
    Trimesh
    UV

## 📁 Project Structure

```text
src/
│
├── agent/
│   └── router.py
│
├── app/
│   └── graph.py
│
├── chat/
│   ├── chat_node.py
│   └── llm_service.py
│
├── generation/
│   ├── generate_3d_node.py
│   ├── validator_node.py
│   └── schema.py
│
├── nodes/
│   ├── agent_node.py
│   └── geometry_node.py
│
├── engine/
│   └── export.py
│
├── state/
│   └── state.py
│
└── main.py
```

## 🏗️ Architecture

```text
                 ┌───────────────┐
                 │     User      │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │ Agent Router  │
                 └───────┬───────┘
                         │
         ┌───────────────┴───────────────┐
         │                               │
         ▼                               ▼

  ┌─────────────┐               ┌────────────────┐
  │ Chat Mode   │               │ 3D Generation  │
  └──────┬──────┘               └───────┬────────┘
         │                              │
         ▼                              ▼
   LLM + Tools                  Generate JSON
                                        │
                                        ▼
                                 Validate Scene
                                        │
                                        ▼
                                 Create Geometry
                                        │
                                        ▼
                                   Export STL
```