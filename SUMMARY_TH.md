# สรุปผู้บริหาร — Human Body Extraction for CCTV (Final Delivery)

**เวอร์ชัน:** `v1.0.0` (3 ธันวาคม 2026)  
**ขอบเขต:** สรุปผลการวิจัย การคัดเลือกโมเดล และผลตรวจสอบระบบปลายทางแบบครบวงจร โดยยึดหลักฐานจาก canonical metrics เดิมทั้งหมด (`measured_values_changed: false`, `inference_rerun: false`)

## 1. เหตุผลการเลือกสถาปัตยกรรมปลายทาง
1. **Stage 1 — YOLO26x-Seg (Person Instance Segmentation):** จากการทดสอบ 17 pretrained checkpoints (YOLO26, YOLO11, YOLOv9, YOLOv8) บน Tesla T4 (FP32, batch 1, imgsz 640) พบว่า `YOLO26x-Seg` ให้ Mask AP (`60.373%`) และ Recall (`84.629%`) สูงสุดบน MOTS20 และคง person coverage สูงสุดบน CCTV600 (`TP 624/769` เทียบกับ `YOLOv9e` `TP 612/769`) ซึ่งเป็นสิ่งสำคัญที่สุดสำหรับงาน parsing และ color extraction ในขั้นถัดไป
2. **Stage 2 — QANet CIHP HRNet-W48 (512x384) (Human Parsing):** จากการประเมิน 9 checkpoints ครบทั้ง **CIHP VAL (`5,000` ภาพ / `24,062` ROIs)** และ **CCTV600 (`600` ภาพ / `763` ROIs)** พบว่าบน CIHP `M2FP` ชนะอันดับ 1 (`75.02%`) แต่เมื่อข้ามโดเมนมา CCTV600 กลับตกแรงเหลือ `42.07%` ขณะที่ **`QANet_CIHP_HRNetW48_512x384`** คงความแม่นยำข้ามโดเมนได้ดีที่สุดในกลุ่มเสื้อผ้าบน CCTV600 (**Upper 62.93% #1**, **Lower 55.98% #1**, Precision สูงสุดทั้ง 4 เป้าหมาย) และเร็วที่สุดในทั้งสองชุดข้อมูล (**`73.20 ms/ROI`** บน CIHP / **`103.00 ms/ROI`** บน CCTV600 — เร็วกว่า Sapiens2 1B ประมาณ **39.5–56.7 เท่า**)
3. **Stage 3 — Clothing Color Extraction (`M4` บน Web CPU + `T4 MLP` ในงานเปรียบเทียบสี):**
   - จากการวัดเวลา CPU 7 วิธีภายใต้เงื่อนไขเดียวกันเมื่อ 1 ธันวาคม 2026 (`COLOR_SEVEN_METHOD_CPU_TIMING_V2`, 614/614 parity PASS) พบว่า **M4 Category LAB Prototypes** ให้ Macro-F1 สูงสุด (**58.075%**, Strict Acc `67.590%`) และใช้เวลาเพียง **2.34 ms/region** (CCIHP) / **2.29 ms/region** (CCTV600-first200) เร็วกว่า `T4_MLP` (`13.65 ms` / `14.09 ms`) ประมาณ **6 เท่า**
   - ระบบเว็บจึงเลือกใช้ **M4 บน CPU** (`BODY_COLOR_METHOD=m4_lab`) สำหรับงานใหม่ พร้อมแสดง **เฉดสีจริงจากภาพ (Observed Palette RGB/HEX + Pixel Fractions)** แยกต่างหาก และคง **`T4_MLP_62_64_32_12_v1`** (Strict Accuracy #1 = **68.730%**) เป็นตัวเลือก rollback ที่สลับกลับได้ทันทีโดยไม่กระทบข้อมูลเก่า
4. **Stage 4 — CCTV600 Ground-Truth Dataset (Private):** ชุดข้อมูล 600 ภาพ (`243` กลางวัน / `357` กลางคืน) ผ่านการตรวจ decode 100% (`600/600`), ไม่มีไฟล์ภาพซ้ำ (`0` duplicate byte groups), และมีชุดสคริปต์ QA ที่ผ่าน unit test ครบ `61 + 3` กรณี โดยภาพดิบถูกเก็บรักษาไว้นอก GitHub
5. **Stage 5 — Web Platform (Private):** ระบบ React/TS + FastAPI + PostgreSQL + Smart 4-Lane Worker (`2 Image + 2 Flex` + Warm-Worker Affinity) ผ่านชุดทดสอบ CPU/API ล่าสุด `262 passed, 5 skipped, 1 warning` (1 ธ.ค. 2026), ทดสอบ Backup/Restore ครบ `31,458` ไฟล์ และทดสอบ DB Connection Pool บน cloned DB `24 attempts` (peak `41` connections, PostgreSQL production คง `100`)

## 2. ข้อจำกัดและรายการที่ยังเปิดอยู่ตามข้อเท็จจริง
- การทดสอบ accuracy/load ของ M4 บนภาพ CCTV จริงแบบครบทุกกรณี และความเท่าเทียมเชิงคุณภาพของ GPU FP16 / TensorRT / Triton ทุกเส้นทาง ยังเป็นรายการที่บันทึกไว้แยกต่างหาก
- ไฟล์น้ำหนักโมเดลและภาพ CCTV ดิบไม่ถูกอัปโหลดขึ้น GitHub เพื่อรักษานโยบายความปลอดภัยและลิขสิทธิ์ข้อมูล
