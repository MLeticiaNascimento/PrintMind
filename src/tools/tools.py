from pathlib import Path
from langchain.tools import tool

@tool
def hardware_print(message: str) -> str:
    """Print a message to the hardware console."""
    print(message)
    return "Message printed to hardware successfully."

@tool
def diagnose_print(problem_description: str) -> str:
    """
    Analyze a 3D printing problem and suggest possible causes and solutions.

    Examples:
    - Warping
    - Stringing
    - Layer shifting
    - Nozzle clogging
    - Bed adhesion issues
    """

    return f"""
    Problem detected: {problem_description}

Possible causes:
- Incorrect temperature
- Poor bed leveling
- Excessive print speed
- Inadequate cooling

Recommended action:
- Check nozzle temperature
- Verify bed leveling
- Reduce print speed
- Recalibrate printer
"""


@tool
def generate_3d_model(description: str) -> str:
    """
    Generate a 3D model based on a text description.
    Returns an STL file path or generation request.
    """
    
    dowmnloads_dir = Path.home() / "Downloads"
    output_file = dowmnloads_dir / "model_print_3D.stl"    
    
    with open(output_file, "w") as file:
        file.write("solid model\nendsolid model")
    
    return f"STL generated successfully. Saved at: {output_file}"

@tool
def image_to_stl(image_path: str) -> str:
    """
    Convert an image into an STL model.
    Supports logos, silhouettes and simple designs.
    """

    return f"Converting image '{image_path}' to STL."
    

tools_list = [hardware_print, diagnose_print, generate_3d_model, image_to_stl   ]

tools_name = {
    tool.name: tool for tool in tools_list
}