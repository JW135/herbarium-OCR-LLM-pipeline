# Herbarium OCR + LLM Pipeline

This repository contains the core workflow used in the paper:
**"Automatic Recognition of Plant Specimen Labels Using OCR and Large Language Models"**  
(submitted to *Applications in Plant Sciences*, 2025).

## 🧠 Overview
The pipeline integrates **PaddleOCR** for optical character recognition and the **DeepSeek large language model** for structured text parsing and field-level metadata extraction.  
It is designed to standardize herbarium label information into 16 Darwin Core–compliant fields.

## ⚙️ Contents
- `scripts/`: modular Python scripts for OCR extraction, field mapping, and evaluation  
- `docs/`: workflow diagrams and method documentation  
- `examples/`: sample outputs (no restricted images)

## 🚀 Usage
```bash
git clone https://github.com/yourname/herbarium-OCR-LLM-pipeline.git
cd herbarium-OCR-LLM-pipeline
pip install -r requirements.txt
python scripts/main_pipeline.py --input your_data/ --output results/
