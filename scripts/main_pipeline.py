#!/usr/bin/env python3
# -*- coding: utf-8 -*-


"""
Minimal pipeline for automated plant specimen label processing
----------------------------------------------------
This script demonstrates the core workflow used in:
Wen, J. (2025) Automated Information Extraction from Plant Specimen Labels Using OCR and Large Language Models.

Core methodological components:
1. OCR text recognition using PaddleOCR
2. Structured metadata extraction via DeepSeek LLM API
3. Confidence-based quality control and Excel output
4. Resume support for interrupted runs

Note: Dataset path, API key, and full prompt design are simplified placeholders.
License: MIT License (code) | CC BY 4.0 (documentation and figures)
"""


import os
import re
import time
import json
import requests
import numpy as np
import pandas as pd
from paddleocr import PaddleOCR


# ==================== 1. Initialize OCR Engine ====================
ocr = PaddleOCR(
    det_model_dir="~/.paddleocr/ch_PP-OCRv3_det_infer",
    rec_model_dir="~/.paddleocr/ch_PP-OCRv3_rec_infer",
    cls_model_dir="~/.paddleocr/ch_ppocr_mobile_v2.0_cls_infer",
    use_angle_cls=True,
    lang="ch"
)


# ==================== 2. DeepSeek API Request ====================
def extract_info_with_deepseek(ocr_text, api_key):
    """
    Query the DeepSeek API to extract structured specimen metadata
    aligned with Darwin Core terms. The detailed prompt design is
    described in the manuscript (Section 2.4).
    """
    prompt = f"Extract structured herbarium label information from the following text:\n{ocr_text}"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.1,
        "seed": 420
    }

    start = time.time()
    response = requests.post("https://api.deepseek.com/v1/chat/completions",
                             headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    result = response.json()
    content = result["choices"][0]["message"]["content"]
    json_str = re.sub(r"^```json\n|\n```$", "", content)
    try:
        parsed = json.loads(json_str)
    except json.JSONDecodeError:
        parsed = {"error": "Invalid JSON response"}
    return parsed, time.time() - start


# ==================== 3. Process Single Image ====================
def process_single_image(image_path, api_key):
    """Perform OCR recognition, DeepSeek extraction, and quality evaluation."""
    start_ocr = time.time()
    result = ocr.ocr(image_path, cls=True)
    ocr_time = time.time() - start_ocr

    lines = result[0] if result else []
    ocr_text = "\n".join([ln[1][0] for ln in lines])
    scores = [ln[1][1] for ln in lines]
    avg_conf = np.mean(scores) if scores else 0
    need_review = avg_conf < 0.9 or len(ocr_text) < 30

    structured_data, api_time = extract_info_with_deepseek(ocr_text, api_key)

    record = {
        "imageFileName": os.path.basename(image_path),
        "Mean OCR Confidence": round(avg_conf, 4),
        "OCR Recognition Time (s)": round(ocr_time, 2),
        "DeepSeek Extraction Time (s)": round(api_time, 2),
        "Need Review": "Yes" if need_review else "No"
    }
    record.update(structured_data)
    return record


# ==================== 4. Batch Processing with Resume Support ====================
def batch_process(input_dir, output_excel, api_key):
    """Run OCR + LLM extraction in batch mode and save results (with resume support)."""
    exts = (".jpg", ".jpeg", ".png")
    images = [os.path.join(input_dir, f)
              for f in os.listdir(input_dir)
              if f.lower().endswith(exts)]


    processed_images = set()
    if os.path.exists(output_excel):
        try:
            existing_df = pd.read_excel(output_excel)
            processed_images = set(existing_df["imageFileName"].astype(str))
            print(f"🔄 Resume mode: {len(processed_images)} images already processed.")
        except Exception as e:
            print(f"⚠️ Failed to read existing {output_excel}: {e}")
            existing_df = pd.DataFrame()
    else:
        existing_df = pd.DataFrame()

    results = []

    for i, img in enumerate(images, 1):
        img_name = os.path.basename(img)
        if img_name in processed_images:
            print(f"[{i}/{len(images)}] ⏩ Skipping already processed {img_name}")
            continue

        print(f"[{i}/{len(images)}] Processing {img_name}...")
        try:
            record = process_single_image(img, api_key)
            results.append(record)

            temp_df = pd.DataFrame([record])
            if existing_df.empty and not os.path.exists(output_excel):
                temp_df.to_excel(output_excel, index=False)
                existing_df = pd.read_excel(output_excel)
            else:
                with pd.ExcelWriter(output_excel, mode='a', engine='openpyxl', if_sheet_exists='overlay') as writer:
                    temp_df.to_excel(writer, index=False, header=False, startrow=writer.sheets['Sheet1'].max_row)
            print(f"✅ Saved progress for {img_name}")

        except Exception as e:
            print(f"⚠️ Error processing {img_name}: {e}")

    if results:
        print(f"\n✅ Batch processing completed. Results saved to {output_excel}")
    else:
        print("\n✅ Nothing new to process — all images are already done.")


# ==================== 5. Main Execution ====================
if __name__ == "__main__":
    API_KEY = "YOUR_API_KEY"
    INPUT_DIR = "./specimen_images"
    OUTPUT_FILE = "ocr_llm_results.xlsx"

    os.makedirs(INPUT_DIR, exist_ok=True)
    batch_process(INPUT_DIR, OUTPUT_FILE, API_KEY)

