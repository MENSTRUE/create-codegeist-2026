# System Architecture & AI Technical Specification
## CreAte (Creator Attentive) — Hybrid Forge + Multimodal ML Engine

---

## 1. High-Level System Architecture

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                         ATLASSIAN CLOUD WORKSPACE                            │
│                                                                              │
│  ┌─────────────────────────────┐       ┌──────────────────────────────────┐  │
│  │       JIRA CLOUD            │       │        CONFLUENCE CLOUD          │  │
│  │ • Issue Panel (UI Kit)      │       │ • Channel Playbook / Brand SOP   │  │
│  │ • Past Episodes (JQL Query) │       │ • Sponsor Briefs                 │  │
│  │ • Attachments (.srt, .png)  │       │ • Generated Publish Packs        │  │
│  └──────────────┬──────────────┘       └────────────────▲─────────────────┘  │
│                 │                                       │                    │
│                 ▼                                       │                    │
│  ┌────────────────────────────────────────────────────────────────────────┐  │
│  │              ATLASSIAN FORGE RUNTIME (Node.js / TypeScript)            │  │
│  │                                                                        │  │
│  │  [Resolver Layer]       [Deterministic Engine]     [Rovo Integration]  │  │
│  │  • Jira REST API        • .srt Parser & WPM        • rovo:agent        │  │
│  │  • Confluence REST API  • JS Fallback Scorer         (CreAte Producer) │  │
│  │  • Forge Storage        • Preset Playbooks         • rovo:action (x3)  │  │
│  │                                                    • Forge MCP (Opt)   │  │
│  └──────────────────────────┬─────────────────────────────────────────────┘  │
└─────────────────────────────┼────────────────────────────────────────────────┘
                              │ HTTPS JSON (Timeout Guard: 18s)
                              ▼
┌──────────────────────────────────────────────────────────────────────────────┐
│              HUGGING FACE SPACES — FASTAPI AI ENGINE (Docker / CPU)          │
│                                                                              │
│  1. Semantic Engine        : sentence-transformers                           │
│                              `paraphrase-multilingual-MiniLM-L12-v2`         │
│                              → Playbook Compliance + Topic Overlap (Cosine)  │
│                                                                              │
│  2. Vision / Thumbnail AI  : `openai/clip-vit-base-patch32` + OpenCV         │
│                              → Image-Title Alignment + Brightness/Contrast   │
│                                + Resolution/Aspect Ratio + Clutter/Edge Score│
│                                                                              │
│  3. Hook & Pacing NLP      : Dynamic Window Extractor + WPM + Dead-Air Check │
│                              + Hook Strength Classifier (Curiosity/Value)    │
│                                                                              │
│  [Keep-Alive Guard]: GitHub Actions cron GET /health every 12 hours          │
└──────────────────────────────────────────────────────────────────────────────┘
                              ▲
                              │ (Post-Hackathon / Shared Brain)
                    ┌─────────┴──────────┐
                    │  Android Companion │
                    │  (Jetpack Compose) │
                    └────────────────────┘
```

---

## 2. Detail Model AI & Alasan Pemilihan

### A. Semantic Playbook & Topic Overlap Engine
- **Model:** `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`
- **Ukuran & Kecepatan:** ~470 MB, mendukung **50+ bahasa** (sangat akurat untuk Bahasa Indonesia, Inggris, dan *code-switching* campur ID-EN khas kreator Indonesia). Waktu inferensi di CPU HF Spaces: **~80–150 ms**.
- **Algoritma:**
  1. **Topic Overlap:** Encode `current_title + current_summary` menjadi vektor $v_{curr}$, dan setiap tiket episode lama menjadi $v_{past,i}$. Hitung $	ext{sim}_i = rac{v_{curr} \cdot v_{past,i}}{\|v_{curr}\|\|v_{past,i}\|}$.
     - $	ext{sim} \ge 0.78$: **HIGH OVERLAP WARNING** (berpotensi kanibalisasi topik).
     - $0.65 \le 	ext{sim} < 0.78$: **MODERATE SIMILARITY** (sarankan sudut pandang pembeda).
     - $	ext{sim} < 0.65$: **UNIQUE TOPIC** (aman).
  2. **Semantic Playbook & Brief Compliance:** Pecah transkrip `.srt` / skrip menjadi *chunks* (jendela 2–3 kalimat). Untuk setiap persyaratan wajib di Confluence Playbook (mis. *"Sebutkan promo kode CREATE20"* atau *"Sertakan ajakan subscribe di akhir"*), hitung skor maksimum kemiripan semantik terhadap semua *chunk*. Jika skor $\ge 0.55$ (atau cocok kata kunci eksak), status **PASS** beserta *timestamp* kemunculannya di video!

### B. Pre-Upload Thumbnail AI (CLIP + OpenCV)
- **Model Vision-Language:** `openai/clip-vit-base-patch32` (via Hugging Face `transformers`). Inferensi CPU: **~300–500 ms** per gambar.
- **Analisis Multimodal:**
  1. **Title-Thumbnail Semantic Alignment:** Bandingkan embedding visual *thumbnail* dengan teks judul video + 3 kandidat distraktor (*negative prompts* generik seperti `"random unrelated photo"`, `"blank screen"`, `"blurry low quality screenshot"`) untuk menghasilkan skor relevansi terkalibrasi (0–100%).
  2. **Visual Readability (OpenCV):**
     - **Resolution & Aspect Ratio:** Cek minimal 1280×720 (YouTube 16:9) atau 1080×1920 (Shorts/Reels 9:16).
     - **Brightness & Contrast:** Rata-rata luminansi $L \in [45, 220]$ dan standar deviasi kontras $\sigma_L \ge 40$ agar tidak kusam atau terlalu gelap di layar HP.
     - **Sharpness (Laplacian Variance):** Mendeteksi gambar blur (`var < 80`).
     - **Visual Clutter (Canny Edge Density):** Mendeteksi thumbnail yang terlalu penuh teks/elemen kecil sehingga sulit dibaca dalam ukuran mini.

### C. Hook & Pacing Analyzer (`.srt` Intelligence)
- **Dynamic Hook Window:** Membaca parameter `hook_window_sec` dari Confluence Playbook (mis. 3s Shorts, 15s YouTube Edukasi).
- **Metrik Nyata:**
  - **Actual Duration:** Timestamp akhir entri terakhir di `.srt` dibandingkan `[min_duration_sec, max_duration_sec]`.
  - **Hook Strength:** Mengecek apakah segmen pembuka mengandung *curiosity trigger*, pertanyaan langsung, angka/janji hasil (*value proposition*), dan bebas dari pembukaan lambat (*"Halo guys kembali lagi di channel saya..."*).
  - **Speaking Pace (WPM):** $	ext{WPM} = rac{	ext{Total Words}}{	ext{Duration in Minutes}}$. Zona ideal edukasi/konten dinamis: **125–185 WPM**.
  - **Dead Air Detection:** Mendeteksi celah hening > 2.5 detik antar-baris subtitle yang membuat penonton *drop-off*.

---

## 3. Kontrak API FastAPI (`POST /api/v1/audit/full`)

### Request JSON (dari Forge Backend ke HF Spaces)
```json
{
  "issue_key": "EP-14",
  "title": "[EP-14] Tips Editing Cepat & Color Grading untuk Pemula",
  "script_text": "Draf outline video...",
  "srt_content": "1\n00:00:00,000 --> 00:00:04,200\nHalo guys...",
  "thumbnail_base64": "<optional base64 string>",
  "playbook": {
    "format": "youtube_education",
    "min_duration_sec": 180,
    "max_duration_sec": 480,
    "hook_window_sec": 15,
    "required_points": [
      "Strong hook in opening window without generic greeting",
      "Mention sponsor brand LutPack Pro",
      "Clear Call-to-Action (subscribe or download template)"
    ]
  },
  "past_episodes": [
    {"key": "EP-11", "title": "[EP-11] Setup Audio Murah untuk Konten Kreator"},
    {"key": "EP-12", "title": "[EP-12] Panduan Dasar Color Grading Video di Premiere Pro"}
  ]
}
```

### Response JSON (dari HF Spaces ke Forge Backend)
```json
{
  "engine": "create-ai-hf-v1",
  "readiness_score": 52,
  "verdict": "NEEDS_REVISION",
  "playbook_audit": [
    {"requirement": "Strong hook in opening window", "passed": false, "confidence": 0.34, "evidence": "Opening starts with generic greeting & 3.2s dead air"},
    {"requirement": "Mention sponsor brand LutPack Pro", "passed": false, "confidence": 0.19, "evidence": "Not found in transcript"},
    {"requirement": "Clear Call-to-Action", "passed": true, "confidence": 0.81, "evidence": "Detected at 00:09:12"}
  ],
  "topic_overlap": {
    "status": "HIGH_OVERLAP",
    "max_similarity": 0.84,
    "matched_issue": "EP-12",
    "matched_title": "[EP-12] Panduan Dasar Color Grading Video di Premiere Pro"
  },
  "srt_analysis": {
    "has_srt": true,
    "actual_duration_sec": 582,
    "duration_status": "TOO_LONG",
    "wpm": 112,
    "dead_air_gaps": [{"start": "00:00:04", "end": "00:00:07", "gap_sec": 3.2}],
    "hook_preview": "Halo guys kembali lagi di channel saya...",
    "hook_score": 38
  },
  "thumbnail_analysis": {
    "has_thumbnail": true,
    "clip_alignment_score": 74,
    "resolution": "1280x720",
    "aspect_ratio_ok": true,
    "brightness_score": 82,
    "contrast_score": 76,
    "sharpness_ok": true,
    "issues": []
  },
  "recommendations": [
    "Trim 1m 42s to fit the 8-minute YouTube Education target.",
    "Replace generic intro with a direct outcome hook inside the first 15s.",
    "Add the missing LutPack Pro sponsor talking point.",
    "Differentiate angle from EP-12 (84% semantic overlap) by focusing on 5-minute speed workflow."
  ]
}
```

---

## 4. Strategi Anti-Timeout & Anti-Crash (Jaminan 100% Lolos Tes Juri)
1. **Model Baking di Docker Build:** File `Dockerfile` menjalankan skrip Python singkat untuk mengunduh bobot `MiniLM` dan `CLIP` saat proses *build image* di Hugging Face Spaces. Saat container nyala, model dimuat dari disk lokal (< 5 detik) dan inferensi < 1.5 detik.
2. **Keep-Alive GitHub Actions:** Workflow `.github/workflows/keepalive.yml` menembak `GET /health` setiap 12 jam agar HF Space tidak masuk mode *sleep* (48 jam).
3. **18-Second AbortController + Graceful JS Fallback:** Di `src/aiClient.ts` (Forge), `fetch` dibungkus batas waktu 18 detik (di bawah limit Forge 25 detik). Jika HF Space sedang *cold start*, Forge langsung mengembalikan audit deterministik lokal (*keyword/Jaccard overlap*, *exact `.srt` duration & WPM*, *attachment check*) dengan badge `"Fast Mode — Click Retry for Deep AI Scan"`.
