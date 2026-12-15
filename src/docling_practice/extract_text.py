from docling.document_converter import DocumentConverter
from docling_core.types.doc.labels import DocItemLabel
from pathlib import Path

import logging

logging.basicConfig(level=logging.ERROR)

source = "https://arxiv.org/pdf/2408.09869"
converter = DocumentConverter()
result = converter.convert(source)
doc = result.document

title_text = ""
headings = []
paragraphs = []

found_title = False
for item, level in doc.iterate_items():
    lable = getattr(item, "lable", None)
    text = getattr(item, "text", "").strip()

    if not text:
        continue

    if level == "section_header":
        h_level = getattr(item, "level", 1)
        headings.append(f"{'#' * h_level} {text}")

        if not found_title:
            title_text = text
            found_title = True

    elif lable == "text":
        paragraphs.append(text)


if not title_text:
    title_text = doc.name

project_root = Path(__file__).resolve().parents[2]
title_output_path = project_root / "docs" / "extract_text" / "title_output.md"
title_output_path.parent.mkdir(parents=True, exist_ok=True)

with open(title_output_path, "w") as f:
    f.write(title_text + "\n")

headings_output_path = project_root / "docs" / "extract_text" / "headings_output.md"
headings_output_path.parent.mkdir(parents=True, exist_ok=True)
with open(headings_output_path, "w") as f:
    f.write("\n\n".join(headings) + "\n" )

paragraphs_output_path = project_root / "docs" / "extract_text" / "paragraphs_output.md"
paragraphs_output_path.parent.mkdir(parents=True, exist_ok=True)
with open(paragraphs_output_path, "w") as f:
    f.write("\n\n".join(paragraphs))

print("Extraction complete.")
print(f"Title saved to title.md ({len(title_text)} chars)")
print(f"Headings saved to headings.md ({len(headings)} items)")
print(f"Paragraphs saved to paragraphs.md ({len(paragraphs)} items)")
