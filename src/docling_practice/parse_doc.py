from pathlib import Path
from docling.document_converter import DocumentConverter

from .export_json import save_structure_to_json

# logfire.configure(service_name="docling-practice")
# logfire.instrument_pydantic(record="failure")

source = "https://arxiv.org/pdf/2408.09869"
converter = DocumentConverter()

result = converter.convert(source=source)

# Export to markdown
markdown_content = result.document.export_to_markdown()

# Save to file
project_root = Path(__file__).resolve().parents[2]
output_path = project_root / "docs" / "parse_doc" / "output.md"

output_path.parent.mkdir(parents=True, exist_ok=True)
with open(output_path, "w") as f:
    f.write(markdown_content)

print(f"Successfully converted {source} to {output_path}.")
print(result.document.pages)

json_output_path = output_path.with_suffix(".json")

save_structure_to_json(result, json_output_path)

print(f"Saved JSON to {json_output_path}")
