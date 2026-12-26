---
name: optimation-sosialmedia-skill
description: >-
  Optimasi paket konten video pendek lintas platform (YouTube Shorts, TikTok,
  Instagram Reels, Facebook Reels, dan Shopee Video): hook Frame 0, caption
  sebelum fold, pairing teks on-screen, hashtag terfokus, dan kepatuhan voice.md.
  Gunakan setiap kali menyiapkan metadata, caption, atau strategi distribusi
  multi-platform di video-studio.
---

# optimation-sosialmedia-skill

Skill ini menyatukan optimasi distribusi konten vertikal `1080×1920` di **YouTube Shorts, TikTok, Instagram Reels, Facebook Reels, dan Shopee Video** dengan memanfaatkan tool lokal di `video-studio`.

## Prasyarat Wajib

1. Baca profil suara proyek di [`voice.md`](../../../voice.md) (atau `~/.claude/youtube/voice.md`).
2. Pastikan seluruh copy bebas dari kata terlarang (`"Anda"`, `"saudara"`, `"para pemirsa"`, `"unlock"`, `"game-changer"`, `"segera dapatkan"`, `"solusi terbaik"`).
3. Jangan pernah mengarang angka, benchmark, atau klaim yang tidak ada datanya.

## Alur Kerja Multi-Platform

### 1. Validasi Hook Frame 0 (Semua Platform)
Uji kalimat pembuka detik ke-0 (audio & teks visual) sebelum render/TTS:
```bash
python3 .agents/skills/yt-script/hookscore.py --hook "Kalimat hook kamu..."
```
Target minimal: **WORKABLE (≥ 55)** atau **STRONG (≥ 72)**.

### 2. Linting Judul / Caption & Teks On-Screen per Platform
Jalankan `title.py` sesuai target platform agar kalimat pembuka tidak terpotong *fold* dan teks *on-screen Frame 0* tidak menduplikasi caption:

```bash
# YouTube / Shorts (batas mobile 40 char, desktop 60 char; alias: yt / youtube)
python3 .agents/skills/yt-package/title.py --platform yt --title "..." --thumb "TEKS THUMB"

# TikTok (hook caption sebelum fold 100 char, 3-5 hashtag)
python3 .agents/skills/yt-package/title.py --platform tiktok --title "..." --thumb "TEKS FRAME 0"

# Instagram & Facebook Reels (hook caption sebelum fold 90 char, 3-5 hashtag)
python3 .agents/skills/yt-package/title.py --platform reels --title "..." --thumb "TEKS FRAME 0"

# Shopee Video (hook caption sebelum fold 80 char)
python3 .agents/skills/yt-package/title.py --platform shopee --title "..." --thumb "TEKS FRAME 0"
```

### 3. Aturan Paket per Platform

| Platform | Fokus Utama | Batas Fold | Hashtag |
| --- | --- | --- | --- |
| **YouTube Shorts** | Judul ≤ 60 char + Thumbnail/Frame 0 kontras (tanpa duplikasi kata) | `40` char (mobile) | Keyword di deskripsi & tag |
| **TikTok** | Kalimat pertama caption memicu komentar/save + teks Frame 0 ≤ 6 kata | `100` char | `3–5` hashtag spesifik niche |
| **IG / FB Reels** | Hook emosional/edukatif di baris 1 + CTA share/save yang natural | `90` char | `3–5` hashtag relevan |
| **Shopee Video** | Hook masalah nyata → solusi produk/fitur, hindari spam promo klise | `80` char | `3–5` hashtag produk/kategori |

### 4. Modul Khusus YouTube (`yt-*` Suite Lengkap)
Untuk kanal YouTube (`yt` / `youtube`), skill ini juga memanggil seluruh ekosistem `yt-*` di `.agents/skills/`:
- **Script & Hook:** `yt-script` (`hookscore.py`, 21 formula)
- **Packaging & SEO:** `yt-package` (`title.py`), `yt-seo` (deskripsi & tag), `yt-chapters` (`chapters.py`)
- **Editing & Shorts:** `yt-edit` (`deadair.py`), `yt-shorts` (potong video panjang jadi Shorts)
- **Evaluasi & Pertumbuhan:** `yt-retention` (`retention.py` + `mapRetentionToTiming`), `yt-viral` (`swipe.py`), `yt-plan`, `yt-comment`, `yt-audit`

### 5. Verifikasi Otomatis di Kode & Dashboard
- Di Node.js pipeline, gunakan helper `lintTitle(title, thumb, platform)`, `scoreHook(hook)`, dan `checkVoiceCompliance(text)` dari [`scripts/yt-quality.mjs`](../../../scripts/yt-quality.mjs).
- Di Web Dashboard, gunakan tab **YT Agent** (`POST /api/yt/title-lint` dengan `platform: "youtube" | "yt" | "tiktok" | "reels" | "shopee"`).

## Output Wajib

Setiap kali skill ini dijalankan untuk menyiapkan publikasi, keluarkan paket siap pakai per platform target berisi:
1. **Hook Frame 0** (+ skor `hookscore.py`)
2. **Judul / Caption** per platform (+ skor `title.py --platform ...`)
3. **Teks On-Screen Frame 0** (maks 6 kata, tidak mengulang judul/caption)
4. **Hashtag / Tag** (3–5 tag terfokus untuk TikTok/Reels/Shopee; koma-separated tag untuk YouTube)
