# Panduan Setup Atlassian Forge — Hari 1 (Step-by-Step)

## Prasyarat
- Node.js **v20 LTS** atau **v22 LTS** (`node -v`)
- Akun Atlassian gratis (`id.atlassian.com`)

## Langkah 1: Install & Login Forge CLI
```bash
npm install -g @forge/cli
forge --version
forge login
```
*(Saat diminta API Token, buat di: `https://id.atlassian.com/manage-profile/security/api-tokens`)*

## Langkah 2: Buat Atlassian Developer Site Gratis (Jira + Confluence + Rovo)
1. Buka: `https://go.atlassian.com/cloud-dev`
2. Buat developer site baru (misal: `create-demo.atlassian.net`).
3. Pastikan **Jira**, **Confluence**, dan **Rovo** aktif di site yang sama.

## Langkah 3: Buat Proyek CreAte
```bash
forge create
```
Pilih:
- **App name:** `create-creator-attentive`
- **Category:** `UI Kit`
- **Product:** `Jira`
- **Template:** `jira-issue-panel`

## Langkah 4: Salin File Starter dari Paket Ini
1. Masuk ke folder proyek: `cd create-creator-attentive`
2. Salin `src/srtParser.ts`, `src/playbookPresets.ts`, dan `src/aiClient.ts` ke dalam folder `src/`.
3. Gabungkan modul `rovo:agent`, `action`, `scopes`, dan `external.fetch` dari `manifest.yml` starter ini ke `manifest.yml` milikmu (pertahankan `app.id` asli hasil `forge create`!).
4. Set environment variable URL Hugging Face Space kamu:
```bash
forge variables set CREATE_AI_ENDPOINT https://USERNAME-create-ai-engine.hf.space
```

## Langkah 5: Deploy & Install ke Developer Site
```bash
forge deploy
forge install
```
Pilih **Jira** (lalu ulangi `forge install` untuk **Confluence** di site yang sama).

## Langkah 6: Live Development (Hot Reload)
```bash
forge tunnel
```
Buka salah satu tiket di Jira Developer Site → klik panel **CreAte — AI Readiness Audit**!

## Langkah 7: Persiapan Submit Devpost (Hari ke-6)
```bash
forge deploy -e production
forge install -e production
```
1. Buka Atlassian Developer Console (`developer.atlassian.com/console/myapps`).
2. Pilih aplikasi `CreAte` → menu **Distribution** → klik **Edit** → aktifkan **Sharing** agar keluar **Installation Link**.
3. Uji Installation Link di site baru, lalu tempel di formulir Codegeist Devpost!
