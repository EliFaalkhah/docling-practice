from pathlib import Path
from docling.document_converter import DocumentConverter

source = "https://arxiv.org/pdf/2408.09869"

converter = DocumentConverter()
result = converter.convert(source=source)

markdown = result.document.export_to_markdown()

output_path = Path("output.md")
output_path.write_text(markdown, encoding="utf-8")
print(f"Saved to: {output_path.resolve()}")