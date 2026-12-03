# ผลวิจัยรวมและการตรวจสอบคุณภาพ (End-to-End Results & QA)

**วันที่สรุป:** 3 ธันวาคม 2026  
**หมายเหตุความถูกต้องทางวิทยาศาสตร์:** ค่าวัดจากงานวิจัยและผลทดสอบทั้งหมดอ้างอิงจาก canonical reports ต้นฉบับโดยตรง (`measured_values_changed: false`, `inference_rerun: false`) และแยกชัดเจนระหว่าง **ผล benchmark รายโมดูล (isolated)** กับ **ผลตรวจสอบระบบจริง (end-to-end)**

---

## 1. Workstream 1 — YOLO Person Instance Segmentation (17 Checkpoints)
- **Hardware & Protocol:** NVIDIA Tesla T4, FP32, batch 1, `imgsz=640`, frozen population ภายในแต่ละ dataset
- **MOTS20 (`2,862` frames / `26,894` GT masks — Mask AP):**
  - **YOLO26x-Seg (Selected):** Mask mAP **60.373%**, Recall **84.629%**, forward `72.458 ms/ภาพ`, pipeline `109.639 ms/ภาพ`
- **CCTV600 (`600` images / `769` eligible visible person boxes — Box AP):**
  - **YOLOv9e:** Box AP **67.808%**, TP `612`, FP `53`, FN `157`
  - **YOLO26x-Seg (Selected):** Box AP **67.201%**, TP **624**, FP `113`, FN `145`
- **สรุปการตัดสินใจ:** คง `YOLO26x-Seg` เพื่อรักษาระดับ person coverage (`TP 624`) สำหรับ downstream human parsing พร้อมเปิดเผย trade-off ด้าน FP และ latency อย่างตรงไปตรงมา

## 2. Workstream 2 — Human Parsing on CIHP VAL 5,000 & CCTV600 (9 Checkpoints)
- **CIHP VAL (`5,000` ภาพ / `24,062` frozen YOLO26x ROIs, 9/9 `STRICT_COMPLETE` — ตัดชุด CCTV 90 ภาพออก):**
  - **M2FP (R101):** #1 `Macro4_local` **75.02%** (`Hair 71.05%`, `Face_local 81.42%`, `Upper 78.07%`, `Lower 69.51%`, `215.62 ms/ROI`) · Native 20-class mIoU **68.16%**
  - **QANet_CIHP_HRNetW48_512x384:** `Macro4_local` **72.10%** (`Hair 69.87%`, `Face_local 80.01%`, `Upper 75.63%`, `Lower 62.88%`) · Native 20-class mIoU **64.87%** · **`73.20 ms/ROI` (#1 เร็วที่สุด / `0.352 s/ภาพ`)**
- **CCTV Human Parsing 600 (`600` ภาพ CCTV / `763` frozen YOLO26x ROIs, 9/9 `STRICT_COMPLETE`):**
  - **Sapiens2 1B:** #1 `Macro4_local` **59.18%** (`4,068.98 ms/ROI`)
  - **QANet_CIHP_HRNetW48_512x384 (Selected for Web Runtime):**
    - `Macro4_local`: **57.52%** (`0.575169`)
    - `Hair IoU`: **49.61%** (`0.496062`), `Face_local IoU`: **61.55%** (`0.615512`)
    - `Upper IoU`: **62.93%** (`0.629329`) — **#1 สูงสุดใน 9 โมเดล**
    - `Lower IoU`: **55.98%** (`0.559773`) — **#1 สูงสุดใน 9 โมเดล**
    - Recorded quality latency (FP32 batch 1): **103.00 ms/ROI** (~39.5x เร็วกว่า `Sapiens2 1B`)
  - **M2FP (R101) Domain Shift:** ลดลงจาก `75.02%` บน CIHP เหลือ **`42.07%`** บน CCTV600 (`-32.95 pp`)

## 3. Workstream 3 — Clothing Color Extraction (7 Methods + Dec 1 Harmonized CPU Timing V2)
- **Protocol (`COLOR_SEVEN_METHOD_CPU_TIMING_V2`, 1 ธ.ค. 2026):** `threads=2`, Warmup 1 + 3 measured passes, ตรวจ parity `614/614` ตรงกัน 100%

| Method | CCIHP Strict Acc (614) | CCIHP Macro-F1 (614) | CCIHP CPU Mean (ms) | CCTV600-first200 CPU Mean (ms, 463 regions) | Role |
|---|---:|---:|---:|---:|---|
| `M1` | 64.01% | 54.19% | 0.44 | 0.43 | Fast baseline |
| `M2` | 55.21% | 29.05% | 1.60 | 1.67 | Baseline |
| `M3` | 66.12% | 56.35% | 2.35 | 2.26 | LAB baseline |
| **`M4` (Category LAB Prototypes)** | **67.59%** | **58.07% (#1)** | **2.34** | **2.29** | **Web Live Default (`m4_lab`)** |
| `prototype_rules_v2` | 58.31% | 47.47% | 13.02 | 13.40 | Rule baseline |
| **`T4_MLP_62_64_32_12_v1`** | **68.73% (#1)** | 52.55% | 13.65 | 14.09 | **Color Benchmark Top-1 Strict Acc / Web Rollback (`t4_mlp`)** |
| `M5` | 66.29% | 56.22% | 150.02 | 146.33 | Heavy baseline |

> *ข้อควรระวังในการตีความ:* ตัวเลข Accuracy/Macro-F1 ด้านบนวัดบน `614` oracle garment regions ของ CCIHP ไม่ใช่ end-to-end accuracy บนภาพ CCTV จริง

## 4. Workstream 4 — CCTV Human Parsing 600 Dataset QA (Private Repo `#4`)
- จำนวนภาพทั้งหมด: **600 ภาพ** (`243` กลางวัน / `357` กลางคืน)
- Strict image decode pass: **600 / 600**, Duplicate byte groups: **0**
- ชุดทดสอบสคริปต์ QA & Delivery Contract ใน `#4`: **61 unittest + 3 pytest contract checks PASS**
- นโยบายความเป็นส่วนตัว: **ไม่มี** ภาพ CCTV ดิบ วิดีโอ หรือ per-image annotation payloads บน GitHub

## 5. Workstream 5 — Integrated Web Platform QA & Operations (Private Repo `#5`)
- **Automated Test Suite (1 ธ.ค. 2026 — `M4_SYSTEM_IMPACT_VERIFIED`):** `262 passed, 5 skipped, 1 warning` (`107.94s`) ครอบคลุม readiness, CLI checksum verification, garment filter normalization (`upper`/`lower` + subtypes), mixed M4/MLP AND/HEX search, account isolation และ admission race
- **Real File E2E Check on T4 (30 พ.ย. 2026):** ภาพจริงผ่านครบ `API -> Worker -> YOLO26x-Seg -> QANet -> M4 -> PostgreSQL/Files` พร้อมตรวจสอบ browser refresh และผล MLP เก่ายังคงเดิม
- **Backup & Restore Verification:** ตรวจสอบครบ `31,458` ไฟล์
- **DB Connection Pool Clone Study (29 พ.ย. 2026):** ทดสอบจริง `24 attempts` บน cloned DB, peak `41` connections, production PostgreSQL คง `max_connections=100`
- **Curation Hygiene Verification (3 ธ.ค. 2026):** 14 pure-CPU contract + DB-pool tests PASS + `py_compile` ผ่านครบทุกไฟล์ใน `backend/app/`, `inference/`, `scripts/`

## 6. ข้อจำกัดและรายการที่ยังเปิดอยู่ (Honest Open Items)
1. **GPU FP16 / TensorRT / Triton Quality Parity:** ค่า default ของโค้ด QANet คือ FP32 batch <= 4 (ฝั่งเซิร์ฟเวอร์มี override FP16/batch 8 + YOLO TensorRT ซึ่งการรับรอง quality parity ครบทุกเส้นทางยังแยกติดตามต่อไป)
2. **M4 Additional CCTV Evaluation:** ยังไม่ได้รัน benchmark accuracy/load เพิ่มเติมของ M4 บนชุดภาพ CCTV ขนาดใหญ่
3. **Public Visual Samples:** ไม่มีภาพ CCTV จริงใน repo สาธารณะจนกว่าจะได้รับการอนุมัติสิทธิ์การเผยแพร่เป็นลายลักษณ์อักษร
