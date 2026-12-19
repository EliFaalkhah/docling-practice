from pathlib import Path
from docling.document_converter import DocumentConverter

source = "https://arxiv.org/pdf/2408.09869"

converter = DocumentConverter()
result = converter.convert(source=source)

markdown = result.document.export_to_markdown()

folder_name = "../docs/parse_doc"
file_name = "output.md"
output_path = Path(folder_name) / file_name

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(markdown, encoding="utf-8")
print(f"Saved to: {output_path.resolve()}")