# Domain-Specific Prompt Design Principles

This document outlines the core principles for designing domain-specific prompts used with the DeepSeek large language model (LLM) to extract structured metadata from Chinese plant specimen labels. These principles form the methodological foundation for the OCR-LLM integration described in our manuscript.

> _Note: In compliance with the data license terms of the Chinese Virtual Herbarium (CVH) under the **CC BY-NC-ND 4.0 license**, the original specimen label images are not redistributed. To protect intellectual property integrity, the complete prompt templates are also withheld.   
> This document provides the **conceptual framework and normalization strategies** that ensure robust parsing across heterogeneous label formats while maintaining research transparency and reproducibility_.

### 1. Field Alias Normalization

Specimen labels exhibit significant lexical variation for identical metadata fields across different herbaria and time periods (e.g., "采集编号", "采集号", "Collect No.", "COLL. NO."). The designed prompts explicitly map such synonymous terms to a standardized schema of **16 target Darwin Core-compliant fields**, ensuring consistent extraction despite label heterogeneity.

### 2. Field Segmentation

Composite or conjoined fields (e.g., "采集人/采集号" representing recordedBy/recordNumber) are systematically decomposed into independent schema elements. This segmentation prevents data conflation and enables accurate field-level accuracy assessment, which is essential for evaluating extraction performance.

### 3. Temporal Format Standardization

All date expressions are normalized to ISO 8601 format (`YYYY-MM-DD`), regardless of their original style (e.g., "1982年08月24日", "8/10/2008", "2005.11.10"). This unification supports consistent sorting, filtering, and integration with biodiversity data infrastructures.

### 4. Unit and Symbol Unification

Spatial and measurement fields employ varied representations across specimens. Our prompts enforce consistent symbolic representation:

-  Geographic coordinates standardized to degrees (°), minutes (′), and seconds (″);
-  Chinese dun hao ("、") mandated for list separation (e.g., recordedBy);
-  Alternative delimiters (semicolons, slashes) converted into standardized formats.

### 5. Contextual Association and Reasoning

The LLM leverages its contextual reasoning capability to interpret implicit relationships and multi-line content structures. 
This enables accurate parsing of:

-  Multi-line field descriptions (e.g., locality spanning several lines);
-  Implicit metadata relationships (e.g., scientificName without explicit label);
-  Nested or hierarchical data within free-text remarks.

### 6. Integration and Output Formatting

All LLM responses are constrained to strict JSON output with no explanatory text. This ensures:

-  Direct compatibility with Darwin Core and other structured biodiversity databases;
-  Automated validation within the downstream OCR–LLM processing pipeline;
-  Reproducibility and scalability across digitization workflows.

### 7. Reproducibility and Adaptation

These prompt design principles provide a reusable framework for:

-  Academic research in **biodiversity informatics**;
-  Cross-institutional **specimen digitization** initiatives;
-  Adaptation to other **natural history collections** and languages.

## Citation
If you apply these principles in your research, please cite:

> Wen, J. (2025). Automated Information Extraction from Plant Specimen Labels Using OCR and Large Language Models. _Biodiversity Data Journal_ (submitted).

