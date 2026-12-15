# Product Requirements Document (PRD)
## CreAte (Creator Attentive) — Context-Aware AI Producer for Jira & Confluence

**Versi Dokumen:** 1.0 (Codegeist 2026 Championship Edition)  
**Tanggal:** 15 Desember 2026  
**Target Kompetisi:** Atlassian Codegeist 2026  
**Kategori Utama:** `Apps for Business Teams` (Content Marketing, Creative Agencies, Media Teams)  
**Target Bonus Prizes:**
1. **Best Agents ($1,500)** — `rovo:agent` (*CreAte Producer*) + `rovo:action`
2. **Best Marketplace Published App ($1,500)** — Marketplace review ticket submission di Hari ke-6
3. **Best App with Atlassian MCP ($1,500)** — Opsional modul Forge MCP Server di Hari ke-4
4. **Early Swag Pack** — Submit H-1 (22 Desember 2026)

---

## 1. Executive Summary & Problem Statement
Tim konten modern, agensi media, dan kreator profesional sering mengelola jadwal video di **Jira** sambil menyimpan SOP, *Channel Playbook*, *brand guidelines*, dan *brief sponsor* di **Confluence**. Namun kedua konteks ini tidak pernah terhubung secara otomatis saat produksi berjalan.

Akibatnya terjadi **4 kebocoran fatal** sebelum konten tayang:
1. **Salah Potong (*Editor Cut-Out*):** Poin penting dari *brief* sponsor, *Call-to-Action*, atau edukasi inti tidak sengaja tergunting saat *editing* dan baru ketahuan setelah video terlanjur di-upload.
2. **Kanibalisasi Topik (*Topic Overlap*):** Tim membuat episode yang terlalu mirip dengan video 2–3 minggu sebelumnya karena tidak mengecek arsip tiket Jira lama secara semantik.
3. **Hook & Pacing Lemah:** Intro terlalu panjang atau banyak jeda mati (*dead air*), tidak sesuai standar format platform (Shorts/Reels vs. YouTube Edukasi).
4. **Thumbnail Tidak Sinkron:** Visual *thumbnail* gelap, terlalu ramai di layar HP, atau tidak relevan dengan judul dan isi transkrip video.

**Solusi CreAte:** Menanamkan AI Produser yang selalu siaga (*Creator Attentive*) langsung di dalam **Jira Issue Panel**, menghubungkan tiket produksi dengan **Confluence Playbook**, menjalankan **Hybrid Multimodal AI** (Sentence Embeddings + Computer Vision CLIP/OpenCV + `.srt` NLP Analyzer), serta mengeksekusi perbaikan otomatis lewat **Atlassian Rovo Agent & Actions**.

---

## 2. Target Audience & User Personas

| Persona | Peran | Kebutuhan Utama | Nilai Jual CreAte |
| :--- | :--- | :--- | :--- |
| **Agency Content Manager** | Mengelola 10–30 video/minggu untuk banyak klien & sponsor di Jira + Confluence. | Mencegah pelanggaran *brief* sponsor & *brand guideline* yang memicu revisi mahal. | Audit otomatis lintas Jira–Confluence + tombol 1-klik *sub-task* revisi. |
| **In-House Content Marketing Lead** | Memimpin tim videografer, editor, dan copywriter perusahaan. | Menjaga konsistensi tone, durasi, dan mencegah duplikasi topik edukasi. | *Semantic Topic Overlap Alert* & *Publish Pack* otomatis di Confluence. |
| **Solo Creator & Editor Duo** | Kreator YouTube/TikTok yang bekerja bersama 1–2 editor lepas. | Cek hasil *final cut* sebelum upload tanpa harus menonton ulang berulang kali di tahap awal. | Audit `.srt` (durasi aktual, *hook*, WPM) + audit visual *thumbnail* sebelum publish. |

---

## 3. Core Product Architecture: 2-Gate Production Workflow

### Gerbang 1: Pre-Shoot Check (Sebelum Rekaman)
Berjalan segera saat tiket draf skrip dibuat di Jira:
- **Dynamic Playbook Loader (3 Lapis):**
  1. *Built-in Presets* (Zero-Setup): Langsung jalan tanpa setup untuk juri (*Shorts/Reels*, *YouTube Edukasi*, *Sponsor Review*, *Deep Dive*).
  2. *1-Click Generate Playbook*: Jika workspace belum memiliki halaman `Channel Playbook`, panel memunculkan 1 tombol untuk membuat template Playbook otomatis di Confluence.
  3. *Custom Confluence Page*: Membaca halaman SOP/Playbook/Brief asli milik tim.
- **Semantic Topic Overlap Detection:** Membandingkan judul & outline tiket aktif terhadap 15–30 tiket episode lama di Jira menggunakan *Sentence Embeddings* (`paraphrase-multilingual-MiniLM-L12-v2`) — mendeteksi kemiripan makna meskipun kata-katanya berbeda (mis. *"Dasar Color Grading"* vs *"Bikin Warna Video Sinematik"*).
- **Brief & Outline Completeness:** Mengecek keterpenuhan poin wajib sebelum masuk tahap syuting.

### Gerbang 2: Pre-Upload Final Cut Check (Setelah Editing, Sebelum Upload)
Berjalan otomatis saat editor melampirkan file **`.srt` (subtitle hasil auto-caption)** dan/atau **gambar `thumbnail` (`.png`/`.jpg`)** ke tiket Jira:
- **Actual Duration Audit:** Membaca *timestamp* terakhir file `.srt` dan membandingkannya dengan rentang durasi target di Playbook.
- **Dynamic Hook Window Analysis:** Mengambil teks transkrip dari `00:00:00` hingga `hook_window_sec` (sesuai Playbook: mis. 3 detik untuk Shorts, 15 detik untuk YouTube Edukasi) lalu menilai kekuatan *hook* dan ritme bicara (*Words Per Minute / WPM* & deteksi *dead air*).
- **Cut-Out Detection:** Memverifikasi secara semantik bahwa poin edukasi wajib, *CTA*, dan *sponsor talking points* benar-benar terucap dan tidak terpotong editor.
- **Multimodal Thumbnail Audit (CLIP + OpenCV):**
  - *Visual-Title Alignment Score:* Skor kesesuaian gambar *thumbnail* dengan judul dan transkrip video via **CLIP (`openai/clip-vit-base-patch32`)**.
  - *Readability & Technical Check:* Memeriksa rasio aspek (16:9 / 9:16), resolusi minimum (1280x720), tingkat kecerahan/kontras, dan ketajaman agar tetap terbaca di layar ponsel.

### Layer 3: Actionable Intelligence (Atlassian Rovo Agent & Actions)
- **Rovo Agent (`CreAte Producer`):** Membaca hasil skor & bukti audit dari FastAPI AI Engine + aturan di Confluence, lalu memberi saran konkret: rewrite *hook*, usulan sudut pandang agar tidak bentrok dengan episode lama, dan rekomendasi perbaikan *thumbnail*.
- **Rovo Actions (Write-Back Automation):**
  1. `create-revision-subtasks`: Otomatis membuat *sub-task* Jira untuk setiap poin audit yang gagal (ditugaskan ke editor/penulis).
  2. `generate-publish-pack`: Saat skor >= 80% (`READY TO SHIP`), otomatis menerbitkan halaman **Publish Pack / Show Notes** rapi di Confluence (judul final, deskripsi YouTube/Reels siap salin, timestamp chapter dari `.srt`, checklist final, dan link balik ke tiket Jira).
  3. `generate-channel-playbook`: Otomatis membuat halaman `Channel Playbook` standar di Confluence untuk onboarding instan.

---

## 4. Readiness Score Formula (0–100%)
Skor transparan dan deterministik (anti-halusinasi) dengan pembobotan adaptif:

| Komponen Audit | Bobot (Pre-Shoot Only) | Bobot (Full Pre-Upload: `.srt` + Thumbnail) |
| :--- | :---: | :---: |
| Playbook & Brief Compliance (Semantic Embeddings) | 45% | 30% |
| Topic Uniqueness / Anti-Overlap (Cosine Similarity) | 35% | 20% |
| Hook, Duration & Pacing (`.srt` NLP Analyzer) | — | 25% |
| Thumbnail Alignment & Readability (CLIP + OpenCV) | — | 15% |
| Production Asset Checklist (Attachments / Fields) | 20% | 10% |
| **TOTAL** | **100%** | **100%** |

**Status Verdict:**
- `80% – 100%`: **READY TO SHIP** (Hijau)
- `50% – 79%`: **TOPIC OVERLAP / NEEDS ATTENTION** (Kuning)
- `0% – 49%`: **NEEDS REVISION / BLOCKED** (Merah)

---

## 5. Non-Functional Requirements & Reliability Guardrails
1. **Zero-Cost Hosting:** 100% berjalan di Atlassian Forge Cloud (gratis) + Hugging Face Spaces CPU tier (gratis, 16GB RAM) + Atlassian Rovo bawaan (tanpa Forge LLMs berbayar).
2. **Anti-Timeout Protection:** Forge memiliki batas eksekusi 25 detik. Client menerapkan batas 18 detik ke HF Spaces + **Graceful JS Fallback** sehingga panel tidak pernah *blank* atau *crash* saat juri menguji.
3. **Keep-Alive Automation:** GitHub Actions melakukan ping ke `/health` HF Spaces setiap 12 jam selama masa penjurian Codegeist untuk mencegah *cold start*.
4. **Privacy & Security:** Tidak ada file video MP4 berat yang keluar dari workspace. Hanya teks metadata/transkrip `.srt` dan gambar *thumbnail* yang diproses secara *stateless* (in-memory, tidak disimpan permanen di server eksternal).
5. **Companion App Ready (Post-Hackathon):** API FastAPI bersifat independen sehingga aplikasi Android (Jetpack Compose) dapat langsung menembak endpoint AI yang sama tanpa duplikasi backend.
