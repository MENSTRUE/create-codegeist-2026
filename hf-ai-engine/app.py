"""
CreAte (Creator Attentive) — Multimodal AI Engine (FastAPI + Hugging Face Spaces)
Models:
  1. Semantic Embeddings : sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
  2. Vision-Language CV  : openai/clip-vit-base-patch32 + OpenCV readability analyzer
  3. Transcript NLP      : Dynamic .srt hook window, WPM pacing & dead-air detector
"""

import base64
import io
import re
from typing import List, Optional

import cv2
import numpy as np
import torch
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer, util
from transformers import CLIPModel, CLIPProcessor

app = FastAPI(
    title="CreAte AI Engine",
    description="Multimodal Pre-Shoot & Pre-Upload Readiness Engine for Jira & Confluence",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load pre-baked models once at startup (fast CPU inference)
EMBED_MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
CLIP_MODEL_ID = "openai/clip-vit-base-patch32"

print(f"Loading Semantic Model: {EMBED_MODEL_ID}...")
embedder = SentenceTransformer(EMBED_MODEL_ID)

print(f"Loading CLIP Vision Model: {CLIP_MODEL_ID}...")
clip_model = CLIPModel.from_pretrained(CLIP_MODEL_ID)
clip_processor = CLIPProcessor.from_pretrained(CLIP_MODEL_ID)
clip_model.eval()


# -------------------- Pydantic Schemas --------------------
class PastEpisode(BaseModel):
    key: str
    title: str


class PlaybookConfig(BaseModel):
    format: str = "youtube_education"
    min_duration_sec: int = 180
    max_duration_sec: int = 480
    hook_window_sec: int = 15
    required_points: List[str] = []


class FullAuditRequest(BaseModel):
    issue_key: str
    title: str
    script_text: str = ""
    srt_content: Optional[str] = ""
    thumbnail_base64: Optional[str] = None
    playbook: PlaybookConfig
    past_episodes: List[PastEpisode] = []


# -------------------- SRT Parser --------------------
def _to_sec(ts: str) -> float:
    parts = ts.strip().replace(",", ".").split(":")
    if len(parts) != 3:
        return 0.0
    return float(parts[0]) * 3600 + float(parts[1]) * 60 + float(parts[2])


def parse_and_analyze_srt(srt_content: str, hook_window_sec: int):
    if not srt_content or not srt_content.strip():
        return {"has_srt": False, "cues": [], "full_text": "", "actual_duration_sec": 0, "wpm": 0, "dead_air_gaps": [], "hook_preview": "", "hook_score": 0}

    blocks = re.split(r"\r?\n\s*\r?\n", srt_content.strip())
    cues = []
    for block in blocks:
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        t_idx = next((i for i, l in enumerate(lines) if "-->" in l), -1)
        if t_idx == -1:
            continue
        start_raw, end_raw = [x.strip() for x in lines[t_idx].split("-->")]
        text = re.sub(r"<[^>]+>", "", " ".join(lines[t_idx + 1 :])).strip()
        cues.append({
            "start_sec": _to_sec(start_raw),
            "end_sec": _to_sec(end_raw),
            "start_raw": start_raw.split(",")[0],
            "end_raw": end_raw.split(",")[0],
            "text": text,
        })

    if not cues:
        return {"has_srt": False, "cues": [], "full_text": "", "actual_duration_sec": 0, "wpm": 0, "dead_air_gaps": [], "hook_preview": "", "hook_score": 0}

    actual_duration_sec = int(round(cues[-1]["end_sec"]))
    full_text = " ".join(c["text"] for c in cues)
    word_count = len(full_text.split())
    wpm = int(round(word_count / max(actual_duration_sec / 60.0, 0.1)))

    hook_cues = [c for c in cues if c["start_sec"] <= hook_window_sec]
    hook_preview = " ".join(c["text"] for c in hook_cues).strip()

    # Heuristic + semantic hook quality score
    generic_openers = ["halo guys", "welcome back", "kembali lagi di channel", "apa kabar semuanya", "jangan lupa subscribe dulu"]
    hook_lower = hook_preview.lower()
    has_generic = any(g in hook_lower for g in generic_openers)
    has_curiosity = any(k in hook_lower for k in ["?", "rahasia", "ternyata", "cara", "kenapa", "how", "why", "secret", "mistake", "hemat", "cepat", "menit"])
    hook_score = 75
    if has_generic:
        hook_score -= 35
    if has_curiosity:
        hook_score += 20
    if len(hook_preview.split()) < 8:
        hook_score -= 20
    hook_score = max(10, min(100, hook_score))

    dead_air_gaps = []
    for i in range(1, len(cues)):
        gap = cues[i]["start_sec"] - cues[i - 1]["end_sec"]
        if gap >= 2.5:
            dead_air_gaps.append({
                "start": cues[i - 1]["end_raw"],
                "end": cues[i]["start_raw"],
                "gap_sec": round(gap, 1),
            })

    return {
        "has_srt": True,
        "cues": cues,
        "full_text": full_text,
        "actual_duration_sec": actual_duration_sec,
        "wpm": wpm,
        "dead_air_gaps": dead_air_gaps,
        "hook_preview": hook_preview,
        "hook_score": hook_score,
    }


# -------------------- Thumbnail CLIP + OpenCV Analyzer --------------------
def analyze_thumbnail(b64_str: str, title: str, target_format: str):
    try:
        if "," in b64_str:
            b64_str = b64_str.split(",", 1)[1]
        img_bytes = base64.b64decode(b64_str)
        pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
        w, h = pil_img.size

        # OpenCV readability checks
        np_img = np.array(pil_img)
        gray = cv2.cvtColor(np_img, cv2.COLOR_RGB2GRAY)
        brightness = float(np.mean(gray))
        contrast = float(np.std(gray))
        sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())

        expected_vertical = "short" in target_format or "reel" in target_format
        aspect_ok = (h > w) if expected_vertical else (w >= h)

        issues = []
        if not aspect_ok:
            issues.append(f"Aspect ratio {w}x{h} mismatches format ({target_format}).")
        if min(w, h) < 720:
            issues.append(f"Low resolution ({w}x{h}); recommend at least 1280x720.")
        if brightness < 45:
            issues.append("Thumbnail too dark for mobile screens.")
        if contrast < 35:
            issues.append("Low visual contrast; subject may blend into background.")
        if sharpness < 70:
            issues.append("Image appears blurry/soft.")

        # CLIP visual-title semantic alignment
        candidate_texts = [
            f"YouTube thumbnail about {title}",
            "blank empty screen",
            "random unrelated blurry screenshot",
            "plain text document",
        ]
        inputs = clip_processor(text=candidate_texts, images=pil_img, return_tensors="pt", padding=True)
        with torch.no_grad():
            outputs = clip_model(**inputs)
            probs = outputs.logits_per_image.softmax(dim=1)[0].tolist()
        clip_score = int(round(probs[0] * 100))
        if clip_score < 50:
            issues.append(f"Weak visual-title alignment ({clip_score}%); consider matching thumbnail imagery to title.")

        return {
            "has_thumbnail": True,
            "clip_alignment_score": clip_score,
            "resolution": f"{w}x{h}",
            "aspect_ratio_ok": aspect_ok,
            "brightness_score": int(round(min(100, (brightness / 180.0) * 100))),
            "contrast_score": int(round(min(100, (contrast / 70.0) * 100))),
            "sharpness_ok": sharpness >= 70,
            "issues": issues,
        }
    except Exception as e:
        return {"has_thumbnail": False, "clip_alignment_score": None, "issues": [f"Thumbnail decode error: {str(e)}"]}


# -------------------- Endpoints --------------------
@app.get("/health")
def health_check():
    return {"status": "ok", "service": "CreAte AI Engine", "models": [EMBED_MODEL_ID, CLIP_MODEL_ID]}


@app.post("/api/v1/audit/full")
def full_audit(req: FullAuditRequest):
    srt_data = parse_and_analyze_srt(req.srt_content or "", req.playbook.hook_window_sec)
    recommendations = []

    # 1. Semantic Topic Overlap
    overlap_result = {"status": "UNIQUE", "max_similarity": 0.0, "matched_issue": None, "matched_title": None}
    if req.past_episodes:
        curr_emb = embedder.encode(f"{req.title}. {req.script_text[:300]}", convert_to_tensor=True)
        past_texts = [ep.title for ep in req.past_episodes]
        past_embs = embedder.encode(past_texts, convert_to_tensor=True)
        sims = util.cos_sim(curr_emb, past_embs)[0].tolist()
        best_idx = int(np.argmax(sims))
        max_sim = float(sims[best_idx])
        status = "HIGH_OVERLAP" if max_sim >= 0.75 else ("MODERATE_OVERLAP" if max_sim >= 0.60 else "UNIQUE")
        overlap_result = {
            "status": status,
            "max_similarity": round(max_sim, 2),
            "matched_issue": req.past_episodes[best_idx].key,
            "matched_title": req.past_episodes[best_idx].title,
        }
        if status == "HIGH_OVERLAP":
            recommendations.append(
                f"High semantic topic overlap ({int(max_sim*100)}%) with {overlap_result['matched_issue']}. Differentiate the angle."
            )

    # 2. Semantic Playbook & Brief Compliance
    chunks = []
    if srt_data["has_srt"]:
        cues = srt_data["cues"]
        for i in range(0, len(cues), 2):
            seg_text = " ".join(c["text"] for c in cues[i : i + 2])
            chunks.append((seg_text, cues[i]["start_raw"]))
    elif req.script_text.strip():
        for idx, para in enumerate(re.split(r"\n+", req.script_text.strip())):
            if para.strip():
                chunks.append((para.strip(), f"Script line {idx+1}"))

    playbook_audit = []
    if req.playbook.required_points:
        chunk_texts = [c[0] for c in chunks] if chunks else [req.title]
        chunk_embs = embedder.encode(chunk_texts, convert_to_tensor=True)
        req_embs = embedder.encode(req.playbook.required_points, convert_to_tensor=True)
        sim_matrix = util.cos_sim(req_embs, chunk_embs)

        for idx, req_text in enumerate(req.playbook.required_points):
            row_sims = sim_matrix[idx].tolist()
            best_c = int(np.argmax(row_sims))
            conf = float(row_sims[best_c])
            # Boost exact keyword match (e.g., sponsor brand names)
            key_terms = [w.lower() for w in req_text.split() if len(w) > 4]
            exact_hit = any(t in chunk_texts[best_c].lower() for t in key_terms)
            passed = conf >= 0.45 or (conf >= 0.32 and exact_hit)
            evidence = f"Matched near {chunks[best_c][1]}" if (passed and chunks) else "Not detected in script/transcript"
            playbook_audit.append({
                "requirement": req_text,
                "passed": passed,
                "confidence": round(conf, 2),
                "evidence": evidence,
            })
            if not passed:
                recommendations.append(f"Missing required playbook item: '{req_text}'.")

    # 3. SRT Duration & Pacing Check
    duration_status = "NO_SRT"
    if srt_data["has_srt"]:
        dur = srt_data["actual_duration_sec"]
        if dur < req.playbook.min_duration_sec:
            duration_status = "TOO_SHORT"
            recommendations.append(f"Video is {req.playbook.min_duration_sec - dur}s shorter than minimum target.")
        elif dur > req.playbook.max_duration_sec:
            duration_status = "TOO_LONG"
            recommendations.append(f"Trim {dur - req.playbook.max_duration_sec}s to stay inside target duration.")
        else:
            duration_status = "OK"

        if srt_data["hook_score"] < 60:
            recommendations.append(f"Strengthen opening hook within first {req.playbook.hook_window_sec}s (remove slow generic intro).")
        if srt_data["dead_air_gaps"]:
            recommendations.append(f"Remove {len(srt_data['dead_air_gaps'])} dead-air pause(s) > 2.5s to prevent viewer drop-off.")

    # 4. Thumbnail Vision Audit
    thumb_result = (
        analyze_thumbnail(req.thumbnail_base64, req.title, req.playbook.format)
        if req.thumbnail_base64
        else {"has_thumbnail": False, "clip_alignment_score": None, "issues": ["No thumbnail attached yet."]}
    )
    for iss in thumb_result.get("issues", []):
        if thumb_result["has_thumbnail"]:
            recommendations.append(f"Thumbnail: {iss}")

    # 5. Adaptive Readiness Score (0 - 100)
    pb_ratio = (sum(1 for x in playbook_audit if x["passed"]) / len(playbook_audit)) if playbook_audit else 1.0
    uniq_ratio = 0.25 if overlap_result["status"] == "HIGH_OVERLAP" else (0.7 if overlap_result["status"] == "MODERATE_OVERLAP" else 1.0)

    if srt_data["has_srt"] and thumb_result["has_thumbnail"]:
        srt_ratio = (1.0 if duration_status == "OK" else 0.4) * 0.5 + (srt_data["hook_score"] / 100.0) * 0.5
        thumb_ratio = ((thumb_result["clip_alignment_score"] or 60) / 100.0) * (1.0 if not thumb_result["issues"] else 0.7)
        score = int(round(pb_ratio * 35 + uniq_ratio * 20 + srt_ratio * 25 + thumb_ratio * 20))
    elif srt_data["has_srt"]:
        srt_ratio = (1.0 if duration_status == "OK" else 0.4) * 0.5 + (srt_data["hook_score"] / 100.0) * 0.5
        score = int(round(pb_ratio * 40 + uniq_ratio * 25 + srt_ratio * 35))
    else:
        score = int(round(pb_ratio * 55 + uniq_ratio * 45))

    score = max(0, min(100, score))
    verdict = "READY_TO_SHIP" if score >= 80 else ("NEEDS_ATTENTION" if score >= 50 else "NEEDS_REVISION")

    return {
        "engine": "create-ai-hf-v1",
        "readiness_score": score,
        "verdict": verdict,
        "playbook_audit": playbook_audit,
        "topic_overlap": overlap_result,
        "srt_analysis": {
            "has_srt": srt_data["has_srt"],
            "actual_duration_sec": srt_data["actual_duration_sec"],
            "duration_status": duration_status,
            "wpm": srt_data["wpm"],
            "dead_air_gaps": srt_data["dead_air_gaps"],
            "hook_preview": srt_data["hook_preview"],
            "hook_score": srt_data["hook_score"],
        },
        "thumbnail_analysis": thumb_result,
        "recommendations": recommendations,
    }
