# 🏆 CreAte (Creator Attentive) — Codegeist 2026 Master Starter Kit

> **"Build with context. Ship with confidence."**  
> Paket lengkap *end-to-end* untuk membangun, mendesain, men-deploy, dan mempresentasikan **CreAte** hingga meraih **Juara 1 Codegeist 2026** (*Apps for Business Teams* + sapu bersih Bonus Prizes!).

---

## 📂 Peta Isi Paket ZIP Ini

### `01_Design_and_Branding/` — Identitas Visual, Logo & Tema (Light + Dark)
- `CreAte_Logo_Primary.png` — Logo resmi maskot kucing studio *CreAte* resolusi tinggi (2048×2048).
- `CreAte_Theme_Palette_Guide.png` — Panduan visual Light Mode & Dark Mode + preview komponen UI.
- `icons/` — Siap pakai tanpa crop ulang:
  - `CreAte_Icon_Marketplace_144x144.png` (pas untuk Atlassian Marketplace & Forge)
  - `CreAte_Icon_Light_512x512.png` & `CreAte_Icon_Dark_512x512.png` (Devpost / Play Store / Splash)
  - `CreAte_Icon_Android_192x192.png` & `CreAte_Icon_Favicon_64x64.png`
- `CreAte_Brand_Guidelines.md` — Filosofi merek, kontras warna, dan aturan UI.
- `theme_tokens.json`, `theme_web.css`, & `Theme.kt` — Token warna siap pakai untuk Web/Forge & Android Jetpack Compose Material 3!

### `02_Product_and_Architecture/` — Blueprint Produk, AI & Manajemen Sprint
- `01_PRD_Product_Requirements_Document.md` — Spesifikasi produk lengkap 2 Gerbang (*Pre-Shoot* & *Pre-Upload*), 3-Tier Playbook, Rovo Agent, dan formula skor 0–100%.
- `02_System_Architecture_and_AI_Spec.md` — Arsitektur Hybrid AI (Forge + HF Spaces), detail model ML (`MiniLM`, `CLIP`, `OpenCV`, `.srt NLP`), kontrak API JSON, dan strategi anti-timeout 25 detik.
- `03_8_Day_Sprint_Execution_Plan.xlsx` — **Workbook Excel interaktif** berisi 4 tab (*Dashboard + Chart*, *Sprint 8 Hari dengan dropdown status*, *Matriks Sapu Bersih Hadiah*, *Mitigasi Risiko*).

### `03_Technical_Starter_Code/` — Kode Starter Siap Jalan
- `forge-app/` — `manifest.yml` lengkap (`jira:issuePanel` + `rovo:agent` + 3 `rovo:action`), `src/srtParser.ts`, `src/playbookPresets.ts`, `src/aiClient.ts` (lengkap dengan timeout 18s & local JS fallback), dan `SETUP_FORGE_GUIDE.md`.
- `hf-ai-engine/` — Backend Python FastAPI siap deploy ke **Hugging Face Spaces** gratis: `app.py` (MiniLM + CLIP + OpenCV + `.srt`), `requirements.txt`, `Dockerfile` (model pre-baked!), `.github/workflows/keepalive.yml`, dan `DEPLOY_HF_GUIDE.md`.

### `04_Demo_Data_and_Testing/` — Data Demo Siap Rekam (50% → 100%)
- `Confluence_Channel_Playbook_Template.md` — Halaman Playbook siap salin ke Confluence.
- `Jira_Demo_Tickets.json` — 3 episode lama (`EP-11..EP-13`) + 1 tiket demo hidup (`EP-14`).
- `sample_ep14_before_revision.srt` & `sample_ep14_after_revision.srt` — File subtitle nyata untuk membuktikan lonjakan skor dari **NEEDS REVISION** ke **READY TO SHIP** secara live di depan juri!

### `05_Winning_Pitch_and_Submission/` — Materi Presentasi, Video & Marketplace
- `01_Executive_Pitch_Deck_and_Devpost_Copy.docx` — **Dokumen Word profesional** berlogo & bergambar palet warna berisi seluruh copywriting Devpost (Bahasa Inggris) + matriks penilaian juri.
- `02_Video_Demo_Script_Under_5_Min.md` — Naskah & storyboard video demo < 4:30 menit agar juri terpukau sejak detik pertama.
- `03_Marketplace_Listing_and_Privacy_Policy.md` — Copy listing Marketplace, Privacy Policy, dan checklist tiket review untuk Bonus Prize $1,500.

---

## 🚀 Langkah Eksekusi Cepat (Mulai Hari Ini — 15 Des 2026)
1. Buka `02_Product_and_Architecture/03_8_Day_Sprint_Execution_Plan.xlsx` untuk memantau progres harian.
2. Ikuti `03_Technical_Starter_Code/forge-app/SETUP_FORGE_GUIDE.md` untuk setup Forge CLI & developer site gratis.
3. Ikuti `03_Technical_Starter_Code/hf-ai-engine/DEPLOY_HF_GUIDE.md` untuk menaikkan otak AI FastAPI ke Hugging Face Spaces.
4. Uji end-to-end dengan data di `04_Demo_Data_and_Testing/`, submit Marketplace di Hari ke-6, rekam video di Hari ke-7, dan **SUBMIT H-1 (22 Des 2026)**!

**Bismillah, semoga lancar, zero bug, dan Juara 1 Codegeist 2026! Aamiin!**
