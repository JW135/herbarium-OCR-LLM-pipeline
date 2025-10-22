## Methodology Summary
**Title**: Automated Information Extraction from Plant Specimen Labels Using OCR and Large Language Models

**Authors**: Wen, J. (2025)

**Journal**: _Applications in Plant Sciences_ (submitted)


### 1. Objective
This study presents an integrated pipeline for automatic extraction of structured metadata from herbarium specimen labels, combining optical character recognition (OCR) and large language model (LLM)–based information extraction. The workflow aims to standardize field-level data from heterogeneous label layouts while ensuring reproducibility and scalability for large-scale digitization projects.

### 2. Workflow Overview
The pipeline integrates two key components:
- **Text Recognition (PaddleOCR)**: Detects and recognizes text lines from specimen images, generating both textual content and confidence scores for each line.
- **Metadata Extraction (DeepSeek LLM)**: Parses concatenated OCR output using domain-specific prompt engineering, returning standardized JSON-structured metadata.

A confidence-based quality tiering system categorizes recognition results as:
- **Excellent** (≥ 0.95)
- **Good** (0.90–0.95)
- **Needs Review** (< 0.90)

### 3. Processing Stages
(1) Batch Processing with Checkpointing: Enables fault-tolerant processing of image directories with automatic resumption capability.\
(2) OCR Recognition & Confidence Assessment: Generates text lines with confidence scores and tiered quality classifications.\
(3) Structured Metadata Extraction: Applies prompt-engineered LLM parsing to produce normalized field values.\
(4) Incremental Data Storage: Appends results in real-time to a master Excel file for data persistence.\
(5) Performance Monitoring and Evaluation: Tracks processing times, confidence metrics, and field-level accuracy (scored 1/0.5/0).

### 4. Reproducibility
The accompanying demonstration code (main_pipeline.py) replicates the core OCR-LLM integration workflow. To comply with data agreements, proprietary datasets and detailed prompt templates are omitted while maintaining methodological transparency.  

### 5. Licensing
Code: MIT License\
Documentation: CC BY 4.0







