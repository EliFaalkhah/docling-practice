from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.datamodel.base_models import InputFormat
from pathlib import Path

import logging

logging.basicConfig(level=logging.ERROR)

project_root = Path(__file__).resolve().parents[2]
output_dir = project_root / "docs" / "extract_image"
output_dir.mkdir(parents=True, exist_ok=True)

source = "https://arxiv.org/pdf/2408.09869"

# Configure pipeline to generate image
pipeline_options = PdfPipelineOptions(generate_picture_images=True)


converter = DocumentConverter(
    format_options={
        InputFormat.PDF:
            PdfFormatOption(pipeline_options=pipeline_options)
    }
)

print("Converting document (this may take a moment as images are being generated ...)")

result = converter.convert(source)
doc = result.document
doc.insert_title

image_count = 0

for item, level in doc.iterate_items():
    label = getattr(item, "label", None)
    
    if label == "picture":
        image_count += 1
        
        if hasattr(item, "get_image"):
            image = item.get_image(doc)
            item.meta
            
            if image:
                filename = f"figure_{image_count}.png"
                output_path = output_dir / filename
                image.save(output_path)
                print(f"Saved {filename}")
            else:
                print(f"Found picture item {image_count} but could not extract image data.")
        
        else:
            print(f"Found picture item {image_count} but it lacks get_image method.")
            
if image_count == 0:
    print("No image found in the document.")
                
                
                
                
