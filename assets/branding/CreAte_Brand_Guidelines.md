# CreAte (Creator Attentive) — Brand Identity & UI Design Guidelines

## 1. Filosofi Nama & Maskot
- **Nama Aplikasi:** `CreAte` (Creator Attentive)
- **Marketplace Listing Name:** `CreAte — Context-Aware AI Producer for Jira & Confluence`
- **Tagline:** *"Always on standby so every video ships with confidence."*
- **Filosofi Wordplay:**
  - **Cre** (*Creator*): Dirancang khusus untuk alur kerja tim konten, agensi media, dan solo kreator.
  - **Ate** (*Attentive* — selalu siaga, sekaligus *wordplay* positif *"ate / nailed it"* di budaya kreator).
- **Makna Maskot:** Kucing studio yang waspada mengenakan headphone bertombol *Play* di dalam huruf **C** oranye hangat — melambangkan AI produser yang ramah, selalu mendengarkan detail transkrip/audio (`.srt`), dan peka terhadap kualitas visual sebelum tombol *Publish* ditekan.

## 2. Daftar Aset Visual di Folder Ini
- `CreAte_Logo_Primary.png` — Logo utama resolusi tinggi (2048x2048) untuk Devpost banner, pitch deck, dan landing page.
- `CreAte_Theme_Palette_Guide.png` — Visualisasi panduan Light Mode, Dark Mode, preview UI card, dan indikator status audit.
- `icons/CreAte_Icon_Marketplace_144x144.png` — Ukuran pas untuk **Atlassian Marketplace** & **Forge App Icon**.
- `icons/CreAte_Icon_Light_512x512.png` — Ikon kotak 512x512 untuk Google Play Store / Devpost thumbnail.
- `icons/CreAte_Icon_Dark_512x512.png` — Varian ikon dengan frame Midnight Navy untuk Dark Mode splash screen / profil.
- `icons/CreAte_Icon_Android_192x192.png` — Aset launcher Android `xxxhdpi`.
- `icons/CreAte_Icon_Favicon_64x64.png` — Favicon untuk landing page / docs di Vercel.

## 3. Sistem Warna (Tangerine Orange + Midnight Navy)
Aturan emas desain CreAte: **Jangan gunakan hitam pekat `#000000` di Dark Mode.** Gunakan **Midnight Navy (`#0B1221`)** agar DNA biru dongker dari tipografi logo tetap hidup dan memberi kesan premium.

### Light Mode
| Peran | Hex | Pemakaian |
| :--- | :--- | :--- |
| Primary | `#F58A1F` | Maskot, tombol aksi utama (CTA), progress bar skor |
| On Primary | `#122347` | Teks/ikon di atas tombol oranye (kontras WCAG AA/AAA lebih tajam dari putih) |
| Primary Soft | `#FFF0DB` | Highlight chip aktif & badge format |
| Secondary | `#122347` | Wordmark, header aksen, tombol sekunder |
| Background | `#F8FAFC` | Latar kanvas utama (cool white, tidak menyilaukan) |
| Surface | `#FFFFFF` | Kartu tiket, panel audit |
| Surface Variant | `#EDF2F7` | Kotak upload `.srt`, preview thumbnail, input field |
| Text Secondary | `#526482` | Timestamp `.srt`, durasi, metadata |
| Outline | `#D5DFEC` | Border kartu halus |

### Dark Mode (Deep Navy-Tinted)
| Peran | Hex | Pemakaian |
| :--- | :--- | :--- |
| Primary | `#FFA63E` | Oranye lebih cerah agar pop di latar gelap tanpa melelahkan mata |
| On Primary | `#1A1000` | Teks di atas tombol oranye |
| Primary Soft | `#4D2800` | Latar badge aktif di dark mode |
| Secondary | `#8CB4FF` | Link, ikon sekunder, tab aktif |
| Background | `#0B1221` | Latar layar utama (AMOLED friendly) |
| Surface | `#131E35` | Kartu episode & panel hasil audit |
| Surface Variant | `#1B2A4A` | Input field, bottom bar, modal |
| Text Primary | `#F1F5F9` | Judul & angka Readiness Score |
| Text Secondary | `#94A3B8` | Metadata & label |
| Outline | `#2A3B5E` | Border kartu halus |

### Status Audit (Terpisah dari Warna Brand)
- **READY TO SHIP (80–100%):** Light `#15803D` / bg `#DCFCE7` | Dark `#4ADE80` / bg `#0F2E1D`
- **TOPIC OVERLAP / WARNING (50–79%):** Light `#B45309` / bg `#FEF3C7` | Dark `#FBBF24` / bg `#33240B`
- **NEEDS REVISION / BLOCKED (<50%):** Light `#DC2626` / bg `#FEE2E2` | Dark `#F87171` / bg `#3B1418`

## 4. Tips UI di Atlassian Forge UI Kit
- Gunakan komponen native `@forge/react` (`Lozenge`, `SectionMessage`, `ProgressBar`, `Badge`, `DynamicTable`, `Stack`, `Inline`) agar tampilan CreAte otomatis beradaptasi mulus dengan **Jira Light Mode maupun Jira Dark Mode**!
- Untuk Landing Page & Android Companion App, import langsung `theme_web.css`, `theme_tokens.json`, atau `Theme.kt`.
