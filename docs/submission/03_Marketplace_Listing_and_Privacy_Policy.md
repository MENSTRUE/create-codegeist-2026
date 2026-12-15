# Atlassian Marketplace Listing & Privacy Policy Kit
*(Gunakan teks ini di Hari ke-6 saat mendaftar Atlassian Marketplace Review untuk mengamankan Bonus Prize **Best Marketplace Published App — $1,500**!)*

---

## 1. Marketplace Listing Metadata
- **App Name:** `CreAte — AI Content Readiness for Jira & Confluence`
- **Tagline (max 100 chars):** `Multimodal AI Producer auditing scripts, .srt cuts & thumbnails against Confluence Playbooks.`
- **App Icon:** Upload `01_Design_and_Branding/icons/CreAte_Icon_Marketplace_144x144.png`
- **Categories:** `Workflow`, `Project Management`, `AI & Automation`, `Marketing`
- **Key Highlights (3 Bullet Marketplace Cards):**
  1. **2-Gate Pre-Shoot & Pre-Upload Audit:** Catch semantic topic overlap before filming and verify actual duration, opening hook, WPM pacing, and sponsor mentions via `.srt` transcripts before upload.
  2. **Multimodal Thumbnail & Playbook AI:** Validate visual-title alignment and mobile readability (CLIP + OpenCV) against your dynamic Confluence Channel Playbook or zero-setup built-in presets.
  3. **Rovo Executive Producer & 1-Click Publish Pack:** Auto-create Jira revision sub-tasks and publish upload-ready Confluence Show Notes the moment your episode hits READY TO SHIP.

---

## 2. Privacy Policy & Data Security Statement (Deploy ke Vercel / GitHub Pages)

# Privacy Policy — CreAte (Creator Attentive)
**Last Updated:** December 2026

## 1. Data We Process
CreAte processes only the workspace content explicitly required to perform your requested readiness audit:
- Active Jira issue title, description, labels, and past episode titles within the current project.
- Selected Confluence Channel Playbook rules.
- User-attached `.srt` subtitle text and thumbnail image files on the active Jira issue.

## 2. Stateless External AI Processing
To run multimodal machine learning inference (multilingual sentence embeddings and CLIP visual alignment), CreAte transmits the active audit payload over encrypted HTTPS (`TLS 1.3`) to our hosted FastAPI AI Engine (`*.hf.space`).
- **Zero Persistent Retention:** All transcripts, titles, and thumbnail bytes are processed strictly in volatile memory (RAM) and immediately discarded after returning the JSON readiness score.
- **No Model Training:** Customer data is never stored, logged to disk, sold, or used to train machine learning models.

## 3. Data Storage Inside Atlassian
Cached audit summaries and user preset preferences are stored exclusively within **Atlassian Forge Storage**, protected by Atlassian's tenant isolation and security controls.

## 4. Permissions & Scopes
CreAte follows the principle of least privilege and requests only the scopes needed to read issues/playbooks, create revision sub-tasks, and generate Publish Pack pages on user action.

## 5. Contact & Support
For security inquiries, data deletion requests, or support:
- **Developer:** Wafa Bila Syaefurokhman (CreAte Team)
- **Support URL / Repository:** `https://github.com/YOUR-USERNAME/create-codegeist-2026/issues`

---

## 3. Checklist Submit Marketplace Review (Hari ke-6 — 20 Des 2026)
- [ ] Jalankan `forge deploy -e production` dan `forge install -e production`.
- [ ] Aktifkan **App Sharing / Distribution** di Atlassian Developer Console dan salin **Installation Link**.
- [ ] Deploy halaman Privacy Policy & Support singkat di Vercel/GitHub Pages (gunakan `theme_web.css` & `CreAte_Logo_Primary.png`).
- [ ] Buat vendor profile di `marketplace.atlassian.com` (gratis) → klik **Publish a new app** → pilih Forge App `CreAte`.
- [ ] Upload `CreAte_Icon_Marketplace_144x144.png` + minimal 3 screenshot panel Jira (Light/Dark + Rovo + Publish Pack).
- [ ] Submit untuk review → **Salin URL Marketplace Review Ticket** (format `AMKT-xxxxx`) → tempel di formulir Devpost Codegeist 2026!
