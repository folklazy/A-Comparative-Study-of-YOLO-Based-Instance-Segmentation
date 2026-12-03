# Cross-Component Contracts (Frozen Delivery Specification)

**Version:** `1.0` · **Date:** 2026-12-03

เอกสารนี้กำหนดสัญญาการเชื่อมต่อ (Interfaces & Coordinate Contracts) ระหว่างทั้ง 4 ขั้นตอนของระบบ Human Body Extraction

## 1. Stage 1 -> Stage 2: Person Instance Segmentation (`YOLO26x-Seg` -> `QANet`)
- **Model:** `YOLO26x-Seg` (`yolo26x-seg.pt`, SHA256 `92b3de0065766a17180d6219858717dc9d03cdce8a3ca9576c97fd75aabb64f3`)
- **Predict Contract:** `classes=[0]`, `imgsz=640`, `conf=0.25`, `iou=0.7`, `max_det=200`, `retina_masks=True`, `half=False` (canonical benchmark default).
- **Output per person:** Native-frame bounding box `[x1, y1, x2, y2]` and aligned native-resolution binary person mask `M_person` matching original frame dimensions `(H, W)`.
- **Zero-person case:** Frame with 0 detections yields valid empty person list `[]` (never crashes downstream).
- **ROI Crop & Ownership Rule:** Downstream QANet receives ROI crop with `crop_context=0.1` and applies **detector-mask ownership clipping** (`M_part ∩ M_person`) so overlapping neighbors in CCTV scenes do not bleed into another person's garment mask.

## 2. Stage 2 -> Stage 3: Human Parsing (`QANet CIHP HRNet-W48` -> `Color Extraction`)
- **Model:** `QANet_CIHP_HRNetW48_512x384` (`weights_latest.pth`, SHA256 `cf7374ea109e05c18f06f9b6aa4747336914fa0523663b01cc771513c1cec365`)
- **Native Taxonomy:** CIHP 20 semantic classes at input `512 x 384`, mapped back to native image coordinates.
- **Frozen Target Mapping:**
  - `Hair`: `[2]`
  - `Face_local`: `[13]`
  - `Upper_clothing`: `[5 (UpperClothes), 7 (Coat)]`
  - `Lower_clothing`: `[9 (Pants), 12 (Skirt)]`
  - `Dress`: `[6]` (kept separate; not silently merged into upper/lower in benchmark reporting)
- **Missing Region Rule:** If a garment region has insufficient valid pixels after ownership clipping, emit explicit `unknown` / empty color record rather than fabricated defaults.

## 3. Stage 3 -> Stage 4: Clothing Color Extraction (`M4` / `T4 MLP` + Observed Palette -> `API / DB`)
- **Separation of Concerns (Critical Contract):**
  1. **12-Category Garment Color Label:** Classified on CPU from original RGB pixels inside the garment mask.
     - **Web Live Default (`BODY_COLOR_METHOD=m4_lab`):** `M4 Category LAB Prototypes` (`m4_category_lab_prototypes_v1.json`, SHA256 `a61547feb9aa5fef1ff9546a4078f2a97416498314def87381e2e8c2af893bad`).
     - **Reversible Rollback / Color Benchmark Strict-Acc #1 (`BODY_COLOR_METHOD=t4_mlp`):** `T4_MLP_62_64_32_12_v1` (`learned_color.pt`, SHA256 `4145b416f9020422e389210af6eab6adc6d92d6c37af6033f60ffc712969bfde`).
  2. **Observed Image Appearance (Observed Palette):** Extracted directly from garment pixels as real RGB/HEX shades + pixel fractions across 18 base shade groups. **Never overwritten by a fixed prototype swatch of the 12-class label.**
- **Historical Immutability:** Switching `BODY_COLOR_METHOD` applies strictly to new jobs; previously stored DB rows keep their recorded method name, labels, and shades untouched.

## 4. Stage 4: Web Platform API & Persistence Contract (`Private #5`)
- **API Contract Version:** `api-contract-3` (FastAPI + PostgreSQL, 9 versioned SQL migrations).
- **Search Semantics:** Retrospective search supports deterministic AND filtering on upper & lower garment attributes (broad upper/lower category includes subtypes such as `coat`, `pants`, `skirt`, while specific subtype filters match strictly) plus shade/HEX filtering with strict per-account data isolation.
- **Execution Architecture:** Smart 4-Lane Worker pool (`2 Image + 2 Flex`) with Warm-Worker Affinity and Video FIFO promotion (`BODY_VIDEO_PRIORITY_AGE_SECONDS=30`); single-active-job isolation and bounded admission limits.
