# A Comparative Study of YOLO-Based Instance Segmentation
## End-to-End Human Body Extraction System for CCTV

![CI](https://github.com/folklazy/A-Comparative-Study-of-YOLO-Based-Instance-Segmentation/actions/workflows/ci.yml/badge.svg)
![Pipeline](https://img.shields.io/badge/Pipeline-YOLO26x--Seg%20%E2%86%92%20QANet%20%E2%86%92%20M4%20LAB%20%E2%86%92%20FastAPI-10B981)
![Hardware](https://img.shields.io/badge/Target%20GPU-NVIDIA%20Tesla%20T4-76B900?logo=nvidia&logoColor=white)
![Benchmarks](https://img.shields.io/badge/Evaluated-17%20YOLO%20%7C%209%20Parsing%20%7C%207%20Color-6366F1)
![License](https://img.shields.io/badge/License-MIT-blue)

**Capstone research & production architecture showcase unifying person instance segmentation, cross-domain human parsing, garment color extraction, CCTV dataset engineering, and a full-stack retrospective search web platform.**

โครงงานวิจัยและระบบต้นแบบครบวงจร **Human Body Extraction for CCTV** ที่เชื่อมโยงตั้งแต่การเปรียบเทียบโมเดล 3 ขั้นตอนหลัก (17 YOLO + 9 Human Parsing + 7 Clothing Color), การสร้างมาตรฐานชุดข้อมูล CCTV600 ไปจนถึงการออกแบบเว็บแพลตฟอร์มใช้งานจริงพร้อมระบบค้นหาย้อนหลัง

---

## End-to-End Architecture

```mermaid
flowchart LR
    A["CCTV Image / Video"] --> B["Stage 1: Person Segmentation
YOLO26x-Seg (imgsz=640)"]
    B --> C["Stage 2: Human Parsing
QANet CIHP HRNet-W48 (512x384)"]
    C --> D["Stage 3: Clothing Color
M4 LAB Prototypes (2.3ms CPU)
+ Observed RGB/HEX Palette"]
    D --> E["Stage 4: Web Platform
React/TS · FastAPI · PostgreSQL
Smart 4-Lane Worker · Search"]
```

- **In Scope:** Per-frame person masks, body/garment part parsing (Upper/Lower), semantic color classification + real observed RGB/HEX palettes, and deterministic retrospective attribute search.
- **Explicitly Out of Scope:** Face recognition, biometric identity verification, and cross-camera person re-identification.

---

## Headline Empirical Results (Public vs. CCTV Domain Benchmarks)

| Stage | Dataset / Population | Selected / Top Model | Verified Result & Engineering Rationale |
|---|---|---|---|
| **1. Person Segmentation** (17 models, T4 FP32) | MOTS20 (`2,862` frames, `26,894` masks) | **YOLO26x-Seg** | **60.373%** Mask mAP, **84.629%** Recall (`72.46 ms` fwd / `109.64 ms` pipe) |
| **1. Person Coverage** (17 models, T4 FP32) | CCTV600 (`600` images, `769` boxes) | **YOLO26x-Seg** | **67.201%** Box AP, **#1 Coverage `TP 624`** (vs YOLOv9e `67.808%` Box AP, `TP 612`) |
| **2. Human Parsing** (9 models, Public) | CIHP VAL (`5,000` images, `24,062` ROIs) | **M2FP R101** / **QANet** | M2FP #1 (`75.02%` Macro4 / `68.16%` Native) · QANet `72.10%` & **#1 Fastest `73.20 ms/ROI`** |
| **2. Human Parsing** (9 models, CCTV) | CCTV600 (`600` images, `763` ROIs) | **QANet HRNet-W48** ⭐ | **#1 Upper `62.93%` & #1 Lower `55.98%`**, `103.00 ms/ROI` (**~39.5x faster** than Sapiens2 1B; M2FP drops to `42.07%`) |
| **3. Clothing Color** (7 models, CPU V2) | CCIHP (`614` regions) & CCTV600 (`463` regions) | **M4 LAB Prototypes** (Web) / **T4 MLP** | **M4:** #1 Macro-F1 **58.075%**, **2.34 ms / 2.29 ms** (~6x faster) · **T4 MLP:** #1 Strict Acc **68.730%**, `13.65 ms` |
| **4. Dataset & QA** | CCTV600 (`243` day / `357` night) | Read-Only Audit Suite | **600/600** strict decode PASS, **0** duplicates, **64** passing QA tests (no raw media in Git) |
| **5. Full-Stack Platform** | Production Verification | Smart 4-Lane Web Platform | **262** automated tests passing, **31,458-file** Backup/Restore verified, **24-attempt** DB pool study |

---

## Modular Portfolio Repositories (`v1.0.0`)

| # | Module | Repository | Pinned Commit | Core Focus |
|---:|---|---|---:|---|
| 1 | Person Instance Segmentation | [YOLO-Instance-Segmentation](https://github.com/folklazy/YOLO-Instance-Segmentation) | `4014c7b` | 17-model MOTS20 + CCTV600 study & portable `YOLO26x-Seg` API |
| 2 | Human Parsing | [Human-Parsing](https://github.com/folklazy/Human-Parsing) | `23a8330` | 9-model CIHP 5,000 + CCTV600 domain-shift study & `QANet` runtime |
| 3 | Clothing Color Extraction | [Clothing-Color-Extraction](https://github.com/folklazy/Clothing-Color-Extraction) | `a4a2bf7` | 7-method benchmark, CPU Timing V2, `M4` / `T4 MLP` & Observed Palette |
| 4 | CCTV Dataset & QA | [CCTV-Ground-Truth-Dataset](https://github.com/folklazy/CCTV-Ground-Truth-Dataset) | `62fc350` | Annotation spec, JSON schemas, leakage-safe splitters & 64 QA tests |
| 5 | Full-Stack Web Platform | [Human-Body-Extraction-Web-Platform](https://github.com/folklazy/Human-Body-Extraction-Web-Platform) | `4900c50` | React/TS + FastAPI + PostgreSQL + Smart 4-Lane GPU/CPU Worker |

---

## Documentation & Automated Contract Verification

- [`SUMMARY_TH.md`](SUMMARY_TH.md) — Executive summary (Thai)
- [`manifests/RELEASE_MANIFEST.json`](manifests/RELEASE_MANIFEST.json) — Machine-readable pinned commits & checkpoint SHA256 registry
- [`docs/CONTRACTS.md`](docs/CONTRACTS.md) — Cross-module interfaces, mask ownership clipping & color separation contracts
- [`docs/END_TO_END_RESULTS_AND_QA_TH.md`](docs/END_TO_END_RESULTS_AND_QA_TH.md) — Consolidated research metrics, system QA & transparent limitations
- [`docs/EVIDENCE_INDEX.md`](docs/EVIDENCE_INDEX.md) — Complete artifact & provenance index

```bash
pytest -q tests/test_release_manifest.py
```

---

## Project Hub

Explore the complete architecture overview and Architecture Decision Records (`ADR-001`–`ADR-007`) at [**folklazy/Human-Body-Extraction**](https://github.com/folklazy/Human-Body-Extraction).
