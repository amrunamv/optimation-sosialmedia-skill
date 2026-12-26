# optimation-sosialmedia-skill

Skill AI Agent untuk optimasi konten video pendek lintas platform (**YouTube Shorts, TikTok, Instagram Reels, Facebook Reels, dan Shopee Video**) — lengkap dengan **Hook Scorer** (21 formula, dukungan Bahasa Indonesia + Inggris), **Multi-Platform Title/Caption & Frame 0 Linter**, **Retention Analyzer**, **Transcript Edit Decision List**, **Chapters Validator**, dan **Niche Outlier Finder**.

Dibangun di atas fondasi [`youtube-agent-skill`](https://github.com/Jakeschincariol/youtube-agent-skill) (MIT) dengan dukungan penuh Bahasa Indonesia dan mode multi-platform.

## Instalasi

### Project-local (`.agents/skills/` atau `.claude/skills/`)

```bash
git clone https://github.com/amrunamv/optimation-sosialmedia-skill.git
cp -r optimation-sosialmedia-skill/skills/* .agents/skills/
```

### Profil Suara (`voice.md`)

Salin [`templates/voice.md`](templates/voice.md) ke `~/.claude/youtube/voice.md` (atau root proyek Anda) dan sesuaikan dengan gaya bicara channel Anda.

## Skill yang Tersedia

| Skill | Fungsi |
| --- | --- |
| `optimation-sosialmedia-skill` | Payung orkestrasi multi-platform (**YouTube Shorts, TikTok, IG/FB Reels, Shopee Video**) |
| `yt-script` | Penulisan hook dari 21 formula + `hookscore.py` (ID & EN) |
| `yt-package` | Linter judul/caption & pairing thumbnail/teks Frame 0 (`title.py --platform yt\|tiktok\|reels\|shopee`) |
| `yt-seo` | Deskripsi, tag, dan 3 target query utama |
| `yt-edit` | Edit decision list (dead air, filler, retake) dari `.srt`/`.vtt`/Whisper JSON |
| `yt-chapters` | Pembuat & validator chapter YouTube dari transkrip |
| `yt-retention` | Analisis CSV Audience Retention (titik *hook leak*, *cliff*, *slide*) |
| `yt-shorts` | Ekstraksi ide Shorts dari video panjang |
| `yt-viral` | Pencari video outlier di niche berdasarkan kelipatan median channel |
| `yt-plan` | Perencanaan jadwal produksi mingguan |
| `yt-comment` | Triase komentar & draf balasan sesuai `voice.md` |
| `yt-audit` | Audit channel menyeluruh yang berujung pada 1 perbaikan paling berdampak |

## Pemakaian CLI Python (Tanpa Dependencies)

```bash
# Skor hook Frame 0 (Bahasa Indonesia & Inggris)
python3 skills/yt-script/hookscore.py --hook "Server kamu tiba-tiba down padahal CPU cuma 10 persen?"

# Linter judul/caption multi-platform
python3 skills/yt-package/title.py --platform yt --title "Kenapa Server Down Saat CPU 10%" --thumb "MATI MENDADAK"
python3 skills/yt-package/title.py --platform tiktok --title "Server down jam 2 pagi? Ini penyebabnya #backend #devops" --thumb "MATI MENDADAK"
python3 skills/yt-package/title.py --platform reels --title "Jangan restart server sebelum cek 3 hal ini #devops" --thumb "CEK 3 HAL INI"
python3 skills/yt-package/title.py --platform shopee --title "Router WiFi lemot di kamar? Pakai trik 2 menit ini" --thumb "WIFI NGEBUT"

# Tool analisis lainnya
python3 skills/yt-edit/deadair.py transcript.srt
python3 skills/yt-chapters/chapters.py transcript.srt
python3 skills/yt-retention/retention.py retention.csv
python3 skills/yt-viral/swipe.py collected.json --min 2.0
```

## Lisensi

MIT
