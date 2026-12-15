import json
from pathlib import Path

def save_structure_to_json(result, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(result.document.export_to_dict(), f, indent=2)