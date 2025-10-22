# Domain-Specific Prompt Design Principles

This document outlines the core principles for designing domain-specific prompts used with the DeepSeek large language model (LLM) to extract structured metadata from Chinese plant specimen labels. These principles form the methodological foundation for the OCR-LLM integration described in our manuscript.

> _Note: To protect dataset and intellectual property integrity, the complete prompt templates are not disclosed. This document describes the conceptual framework and normalization strategies that enable robust parsing of heterogeneous label formats_.

### 1. Field Alias Normalization

Specimen labels exhibit significant lexical variation for identical metadata fields across different herbaria and time periods (e.g., "采集编号", "采集号", "Collect No.", "COLL. NO."). Our prompts explicitly map these synonymous terms to a standardized schema of **16 target Darwin Core-compliant fields**, ensuring consistent extraction despite label heterogeneity.

### 2. Field Segmentation

Composite or conjoined fields (e.g., "采集人/采集号" - collector/collection number) are systematically decomposed into discrete schema elements. This segmentation prevents value conflation and enables accurate field-level accuracy assessment, which is essential for evaluating extraction performance.

### 3. Temporal Format Standardization

All date expressions are normalized to ISO 8601 format (`YYYY-MM-DD`), regardless of the original representation (e.g., "1982年08月24日", "8/10/2008", "2005.11.10"). This unification facilitates temporal querying, sorting, and integration with biodiversity databases.

### 4. Unit and Symbol Unification

Spatial and measurement fields employ varied representations across specimens. Our prompts enforce consistent symbolic representation:

-  Geographic coordinates standardized to degrees (°), minutes (′), and seconds (″)
-  Chinese dun hao ("、") mandated for list separation (e.g., collector names)
-  Alternative delimiters (semicolons, slashes) converted to standardized formats

### 5. Contextual Association and Reasoning

The LLM leverages its reasoning capability to interpret implicit relationships when explicit field labels are absent. This enables accurate parsing of:

-  Multi-line field descriptions (e.g., locality spanning several lines)
-  Implicit metadata relationships (e.g., coordinates associated without "Longitude"/"Latitude" labels)
-  Nested information within free-text remarks

### 6. Integration and Output Formatting

All extractions are constrained to pure JSON output without explanatory text. This ensures:

-  Direct compatibility with structured databases and Darwin Core standards
-  Automated validation and parsing in downstream workflows
-  Seamless integration with the batch processing pipeline

### 7. Reproducibility and Adaptation

These principles provide a reusable framework for:

-  Academic research in biodiversity informatics
-  Cross-institutional specimen digitization initiatives
-  Adaptation to other natural history collection domains
-  Transparent methodology for scientific reproducibility Citation

If you use these principles in your research, please cite:
Wen, J. (2025). Automated Information Extraction from Plant Specimen Labels Using OCR and Large Language Models. _Applications in Plant Sciences_ (submitted).