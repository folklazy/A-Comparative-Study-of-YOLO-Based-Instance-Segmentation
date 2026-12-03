"""Pure-CPU public contract and privacy gate tests for Final Delivery."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_delivery_documents_exist():
    required = [
        "README.md",
        "SUMMARY_TH.md",
        "CHANGELOG.md",
        "manifests/RELEASE_MANIFEST.json",
        "docs/CONTRACTS.md",
        "docs/END_TO_END_RESULTS_AND_QA_TH.md",
        "docs/EVIDENCE_INDEX.md",
        "docs/RELEASE_CHECKLIST.md",
        "LICENSE",
        ".github/workflows/ci.yml",
    ]
    for rel in required:
        assert (ROOT / rel).is_file(), f"Missing required file: {rel}"


def test_release_manifest_integrity():
    m = json.loads((ROOT / "manifests/RELEASE_MANIFEST.json").read_text(encoding="utf-8"))
    assert m["schema_version"] == "1.0"
    assert m["visibility"] == "public"
    assert m["weights_committed"] is False
    assert m["raw_cctv_media_committed"] is False
    assert m["private_webapp_code_mirrored"] is False

    repos = m["curated_delivery_repositories"]
    assert len(repos) == 5
    sha40 = re.compile(r"^[0-9a-f]{40}$")
    for r in repos:
        assert sha40.match(r["pinned_commit"]), f"Invalid commit SHA for {r['repo']}"

    sha64 = re.compile(r"^[0-9a-f]{64}$")
    for stage, info in m["selected_end_to_end_stack"].items():
        assert sha64.match(info["sha256"]), f"Invalid model SHA256 for {stage}"


def test_public_privacy_and_hygiene_gates():
    forbidden_ext = {".pt", ".pth", ".onnx", ".engine", ".safetensors", ".joblib", ".npz", ".ckpt", ".jpg", ".jpeg", ".mp4", ".avi", ".mkv", ".db", ".sqlite", ".sqlite3"}
    forbidden_patterns = [
        re.compile(r"\.ts\.net\b", re.IGNORECASE),
        re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
        re.compile(r"/home/[a-zA-Z0-9._-]+/"),
        re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
        re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"),
        re.compile(r"\bAIza[0-9A-Za-z\-_]{35}"),
        re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY"),
    ]
    skip_dirs = {".git", "__pycache__", ".pytest_cache"}
    for p in ROOT.rglob("*"):
        if any(part in skip_dirs for part in p.parts) or not p.is_file():
            continue
        rel = str(p.relative_to(ROOT))
        assert p.name != ".env", f"Forbidden .env file: {rel}"
        assert p.suffix.lower() not in forbidden_ext, f"Forbidden binary/media file: {rel}"
        if rel == "tests/test_release_manifest.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for pat in forbidden_patterns:
            assert not pat.search(txt), f"Public privacy violation ({pat.pattern}) in {rel}"
