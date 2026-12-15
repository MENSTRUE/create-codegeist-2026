# Panduan Deploy Otak AI ke Hugging Face Spaces (Gratis — 16GB RAM CPU)

## Langkah 1: Buat Space Baru
1. Login ke `https://huggingface.co/spaces` → klik **Create new Space**.
2. **Space name:** `create-ai-engine`
3. **SDK:** Pilih **Docker** (template *Blank*).
4. **Hardware:** Pilih **CPU basic · 2 vCPU · 16 GB · FREE**.
5. **Visibility:** **Public** (agar Forge Cloud bisa mengakses endpoint HTTPS tanpa header auth tambahan).

## Langkah 2: Push Kode
Upload atau git-push 3 file dari folder `hf-ai-engine/` ini ke repo HF Space:
- `Dockerfile`
- `requirements.txt`
- `app.py`

## Langkah 3: Verifikasi Endpoint
Tunggu proses Docker build (~3–5 menit karena model `MiniLM` dan `CLIP` di-bake langsung ke dalam image).
Begitu status berubah jadi **Running**:
1. Buka `https://USERNAME-create-ai-engine.hf.space/health` → pastikan muncul `{"status":"ok", ...}`.
2. Buka `https://USERNAME-create-ai-engine.hf.space/docs` → tes `POST /api/v1/audit/full` langsung dari Swagger UI!

## Langkah 4: Pasang Keep-Alive (Wajib Selama Penjurian!)
Salin file `.github/workflows/keepalive.yml` ke repo GitHub kamu, ganti `YOUR-USERNAME` dengan username Hugging Face kamu, lalu aktifkan di tab **Actions**. HF Space kamu akan tetap hangat 24/7 selama masa penjurian Codegeist 2026.
