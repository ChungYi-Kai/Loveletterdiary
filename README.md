# 💌 Loveletterdiary · 情书日记 ✨🍀

<p align="center">
  <a href="https://chungyi-kai.github.io/Loveletterdiary/"><b>▶ Read today's letter 💌</b></a> &nbsp;·&nbsp;
  <img src="https://img.shields.io/badge/Letters-31-ff69b4" alt="31 letters" /> &nbsp;
  <img src="https://img.shields.io/badge/Hosted_on-GitHub%20Pages-ff69b4" alt="Hosted on GitHub Pages" /> &nbsp;
  <img src="https://img.shields.io/badge/HTML%20%2B%20CSS%20%2B%20JS-vanilla-ffb6c1" alt="Vanilla HTML CSS JS" />
</p>

A tiny website that writes one love letter every day, all by itself. One envelope, one letter, one day — sealed with a red wax stamp and waiting to be opened. ✨

> 每天自动写一封情书的小网站 💌 粉色、牛皮纸信封、红色火漆印，点一下信封就能打开今天的信。

**Live site:** https://chungyi-kai.github.io/Loveletterdiary/

## Features ✨

- **💌 One letter a day** — a new letter appears every morning, picked from a rotation of 31 letters
- **✉️ The envelope** — a frosted vellum envelope with white lily line art, "Open My Heart" in script, and an oval "Love Letter" sticker seal; click the seal to open, the letter slides out, click again to tuck it back in
- **🔍 Find by date** — jump to any day's letter; one tap takes you back to today's letter
- **💖 Favorites** — tap the heart to save a letter; your favorites live in your browser
- **⏳ Days counter** — "already written for X days", with previous / next and a surprise random letter
- **🎵 A song with each letter** — every letter carries a song to listen to while you read
- **📚 Archive** — past letters grouped by month, newest first; tap a month to expand it, tap a letter to open it on the paper

## How it works 🍀

1. **The letters live in `love-letters.json`.** 31 letters, each with its text and a song. Today's letter is picked by rotation: `(today − 2025-08-06).days % 31`.
2. **A daily workflow writes the letter.** `.github/workflows/daily-loveletter.yml` runs every day at 00:00 (UTC+8), generates `letters/YYYY-MM-DD.html` from the picked letter, and pushes it — signed as KaiBot. 🤖💌
3. **GitHub Pages serves the site.** Static files only: no server, no database, no cost. The envelope, the paper, the archive — all plain HTML, CSS and vanilla JavaScript.

> 信都存在 `love-letters.json` 里（31 封轮换），每天 00:00 由 GitHub Actions 自动生成当天的信并推上来，署名 KaiBot；网站由 GitHub Pages 免费托管。

## Tech stack

| Layer | Choice |
|---|---|
| Hosting | GitHub Pages (free) |
| Automation | GitHub Actions, daily at 00:00 UTC+8 |
| Frontend | HTML + CSS + vanilla JavaScript (no framework) |
| Letters | `love-letters.json` — 31 letters in rotation |

## Quick start

```bash
git clone https://github.com/ChungYi-Kai/Loveletterdiary.git
cd Loveletterdiary
# open index.html in a browser, or serve it:
python3 -m http.server
# open http://localhost:8000
```

> 直接用浏览器打开 `index.html` 也可以。

## Project structure

```
Loveletterdiary/
├── index.html              # Home: the envelope, today's letter, favorites, days counter
├── archive.html            # Past letters, grouped by month
├── love-letters.json       # 31 letters in rotation (text + song)
├── letters/                # One HTML file per day, auto-generated — please don't edit by hand
│   └── YYYY-MM-DD.html
└── .github/
    ├── workflows/daily-loveletter.yml   # Daily 00:00 UTC+8 generation
    └── scripts/generate-letter.py      # Builds the day's letter page
```

## Roadmap ✨

- [ ] More letters in the rotation (31 → more, whenever inspiration strikes) 💌
- [ ] Little seasonal decorations on the envelope (festivals, anniversaries) 🍀
- [ ] A shared favorites list (today it's per-browser only) 💖
