# Final Release Checklist (Honest Audit — 3 ธันวาคม 2026)

> Checkbox `[x]` แสดงเฉพาะรายการที่มีหลักฐานตรวจสอบจริงแล้วเท่านั้น รายการ `[ ]` คือรายการที่ยังเปิดอยู่ตามข้อเท็จจริง

## 0. Provenance
- [x] Confirm selected model, weights, checkpoint SHA256 for each module (`manifests/RELEASE_MANIFEST.json`).
- [x] Record audited Git source commits and curated delivery commits across all 5 workstreams.
- [x] Prevent public disclosure of raw company CCTV imagery, annotation payloads, secrets, and private endpoints.
- [ ] Formal written sign-off on any external/academic sharing of visual CCTV examples (currently excluded).

## 1. Packaging
- [x] Separate runtime code, configurations, tests, documentation, and provenance across dedicated delivery repositories (`#1`–`#5`).
- [x] Lock Python/JS dependencies in the private Web Platform delivery repository (`requirements.lock.txt`, `frontend/package-lock.json`).
- [x] Verify zero personal absolute paths, API keys, secrets, `.env`, model weights, or raw CCTV media in this public repository (`tests/test_release_manifest.py`).

## 2. Integration
- [x] Version and document module interfaces and parser/color taxonomy mappings (`docs/CONTRACTS.md`).
- [x] Verify native image/mask alignment, no-person/multi-person handling, AND/HEX search, account isolation, and M4/MLP compatibility in private Web Platform (`262 passed, 5 skipped`, Dec 1, 2026).
- [x] Verify image and video mode, backup/restore (`31,458` files), and DB pool clone study (`24 attempts`).

## 3. Evaluation
- [x] Keep isolated benchmark accuracy/speed strictly separated from end-to-end outcomes (`docs/END_TO_END_RESULTS_AND_QA_TH.md`).
- [x] Include harmonized 7-method CPU timing (`COLOR_SEVEN_METHOD_CPU_TIMING_V2`, Dec 1, 2026) and exact T4 FP32 batch-1 benchmark timings.
- [ ] Complete full end-to-end GPU FP16 / TensorRT / Triton quality parity acceptance across all routes.
- [ ] Additional M4 accuracy/load measurement on real CCTV imagery beyond CCIHP 614 oracle regions.

## 4. Delivery
- [x] Complete `README.md`, `SUMMARY_TH.md`, `manifests/RELEASE_MANIFEST.json`, `docs/CONTRACTS.md`, `docs/END_TO_END_RESULTS_AND_QA_TH.md`, `docs/EVIDENCE_INDEX.md`, and automated contract/privacy smoke tests.
- [x] Confirm zero modifications to any original source repository (`original_sources_modified: false`).
- [x] Clean v1.0.0 Portfolio release packaging, MIT License, GitHub Actions CI, and single-commit public-safe snapshot completed across all 7 repositories.
