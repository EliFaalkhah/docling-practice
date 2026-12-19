import os

from modelscope import snapshot_download

from docling.datamodel.base_models import InputFormat
from docling.datamodel.document import ConversionResult
from docling.datamodel.pipeline_options import PdfPipelineOptions, RapidOcrOptions
from docling.document_converter import DocumentConverter, PdfFormatOption


source = "https://arxiv.org/pdf/2408.09869v4"

print("Downloading RapidOCR models")
download_path = snapshot_download(repo_id="RapidAI/RapidOCR")

det_model_path = os.path.join(
    download_path, "onnx", "PP-OCRv5", "det",
    "ch_PP-OCRv5_det_server.onnx"
)

rec_model_path = os.path.join(
    download_path, "onnx", "PP-OCRv5", "rec",
    "ch_PP-OCRv5_rec_server.onnx"
)

cls_model_path = os.path.join(
    download_path, "onnx", "PP-OCRv4", "cls",
    "ch_ppocr_mobile_v2.0_cls_mobile.onnx"
)
ocr_options = RapidOcrOptions(
    det_model_path=det_model_path,
    rec_model_path=rec_model_path,
    cls_model_path=cls_model_path,
)

pipeline_options = PdfPipelineOptions(
    ocr_options=ocr_options,
)

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(
            pipeline_options=pipeline_options,
        ),
    },
)

conversion_result: ConversionResult = converter.convert(source=source)
doc = conversion_result.document
md = doc.export_to_markdown()
print(md)

