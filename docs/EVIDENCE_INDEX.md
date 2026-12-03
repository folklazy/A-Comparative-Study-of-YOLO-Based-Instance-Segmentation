# Evidence Index — Release Integrity (Pinned 2026-12-03)

ดัชนีหลักฐานที่เชื่อมโยงทุก Workstream ระหว่าง **Curated Delivery Repositories** กับ **Historical Source Repositories** และ **Model Checkpoint SHA256s**

## 1. Curated Delivery Repositories (Pinned Commits)

| Area | Curated Delivery Repo | Visibility | Pinned Commit | Primary Evidence Inside |
|---|---|---|---|---|
| YOLO Person Segmentation | [YOLO-Instance-Segmentation](https://github.com/folklazy/YOLO-Instance-Segmentation) | Public | `4014c7bd77ffd85c4919d832cc5e5e69278f6880` | `configs/selected_yolo26x.json`, `models/MANIFEST.json`, `docs/RESEARCH_REPORT_TH.md`, `provenance/FILE_INVENTORY.csv` |
| Human Parsing | [Human-Parsing](https://github.com/folklazy/Human-Parsing) | Public | `23a8330e14ae5544f8c05658b5094f9e1c240335` | `configs/selected_qanet.json`, `runtime/qanet_runtime.py`, `results/cihp/`, `results/cctv600/`, `reports/CIHP_5000_RESULTS_TH.md`, `reports/CCTV600_RESULTS_TH.md`, `provenance/FILE_INVENTORY.csv` |
| Clothing Color Extraction | [Clothing-Color-Extraction](https://github.com/folklazy/Clothing-Color-Extraction) | Public | `a4a2bf7472dc3c1638483fc678a6d74d05144cf4` | `src/garment_color/`, `reports/COLOR_METHOD_TIMING_V2.json`, `docs/WEBSITE_COLOR_METHOD_TH.md`, `runtime/color_methods.py`, `provenance/FILE_INVENTORY.csv` |
| CCTV Ground-Truth Dataset | [CCTV-Ground-Truth-Dataset](https://github.com/folklazy/CCTV-Ground-Truth-Dataset) | **Private** | `62fc350e78b9e48decdec175c25086f8a3a0452f` | `spec/ANNOTATION_SPEC.md`, `schema/`, `reports/CCTV_600_AUDIT_SUMMARY.json`, `scripts/`, `tests/` (64/64 PASS), `docs/PRIVATE_STORAGE_MANIFEST.md` |
| Web Application + API + DB | [Human-Body-Extraction-Web-Platform](https://github.com/folklazy/Human-Body-Extraction-Web-Platform) | **Private** | `4900c5059f1a4fc9ba32b0cc0bfe928c7ef51aa1` | `configs/MODEL_BINDINGS.json`, `docs/VERIFICATION_TH.md`, `docs/PIPELINE_LOGIC_AUDIT_TH.md`, `docs/evidence/*.json`, `provenance/FILE_INVENTORY.csv` |

## 2. Historical Source Repositories (Read-Only Provenance)

| Historical Source Repo | Branch / Ref | Exact Commit | Notes |
|---|---|---|---|
| `YOLO_Instance_Segmentation_MOTS20_Scaling_Study` | Archived study | Linked in `#1` provenance | MOTS20 17-checkpoint Mask AP study |
| `YOLO_Instance_Segmentation_CCTV600_Scaling_Study` | Archived study | Linked in `#1` provenance | CCTV600 17-checkpoint Box AP study |
| `Human_Parsing_CCTV600_Benchmark` | `main` | `c9e63ac` | 9-checkpoint CCTV600 parsing benchmark |
| `Human_Parsing_Study` | `feat/cctv-target-confusion` | `29f7030` | Full study archive (`1,504` files; linked only) |
| `Garment-Color-Extractor` | `main` / `study/color-timing-v2-20261201` | `4ecdbb5` / `f2caf4c` | 7-method color benchmark + Dec 1 CPU Timing V2 |
| `CCTV-Human-Parsing-600` | `main` | `32a3dda3f727faf08af383f1f4bee6e6774171ca` | Dataset spec, schema & palette |
| `CCTV_Dataset_Development` | `main` (+12 clean workflow/QA files) | `388a1760b9db54a83641b00c53478826a194a59d` | Dataset QA tooling, audits & unit tests |
| `Body-Extraction-Human-WebApp` (Private) | `main` | `5c6099f0332ca66b7f9db5aa25ca6965a9a2fc17` | Production Web App + M4 impact verification (`262 passed, 5 skipped`) |

## 3. Runtime Model Artifacts (SHA256 Pinned — No Binaries Committed)

| Artifact | Bytes | SHA256 |
|---|---:|---|
| `yolo26x-seg.pt` | `142,129,861` | `92b3de0065766a17180d6219858717dc9d03cdce8a3ca9576c97fd75aabb64f3` |
| `QANet_CIHP_HRNetW48_512x384/weights_latest.pth` | `277,950,114` | `cf7374ea109e05c18f06f9b6aa4747336914fa0523663b01cc771513c1cec365` |
| `m4_category_lab_prototypes_v1.json` | `27,132` | `a61547feb9aa5fef1ff9546a4078f2a97416498314def87381e2e8c2af893bad` |
| `T4_MLP_62_64_32_12_v1/learned_color.pt` | `30,493` | `4145b416f9020422e389210af6eab6adc6d92d6c37af6033f60ffc712969bfde` |
