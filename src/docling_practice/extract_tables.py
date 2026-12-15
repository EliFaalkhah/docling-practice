from docling.document_converter import DocumentConverter
from pathlib import Path
import logging

logging.basicConfig(level=logging.ERROR)

source = "https://arxiv.org/pdf/2408.09869"
converter = DocumentConverter()
result = converter.convert(source)
doc = result.document

table_count = 0

project_root = Path(__file__).resolve().parents[2]
output_dir = project_root / "docs" / "extract_tables"
output_dir.mkdir(parents=True, exist_ok=True)

for item, level in doc.iterate_items():
    label = getattr(item, "label", None)

    if label == "table":
        table_count += 1

        if hasattr(item, "export_to_dataframe"):
            df = item.export_to_dataframe()
            filename = f"table_{table_count}.csv"
            output_path = output_dir / filename
            df.to_csv(output_path, index=False)
            print(f"Saved {filename}")
        else:
            print(f"Found table item but it lacks export_to_dataframe method: {type(item)}")

if table_count == 0:
    print("No tables found in the document.")
