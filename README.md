# 💌 ChungYi & Kai — Love Letter Diary

一個每天自動寫一封情書的小網站。粉色、牛皮紙信封、紅色火漆印，點一下信封就能打開今天的信。

## 怎麼看

- `index.html` — 首頁：磨砂半透明信封（白色百合線條 + Open My Heart 花體字 + 橢圓 Love Letter 貼紙封口），點一下封口翻開，信紙從信封裡滑出來，再點一下合起來；下面有按日期查找，看舊信時可以一鍵回到今天的信；還有「已經寫了 X 天」、上一封/下一封、隨手翻一封、收藏愛心
- `archive.html` — 過往情書：按月份分組的新到舊列表，點月份可以展開/收起，點一封就直接在信紙上打開，也可以按日期查找；左上角有返回首頁，信打開後有返回列表；「我的收藏」列出點過星的信（存在瀏覽器裡）
- `letters/` — 每天一封信，一個日期一個 HTML 檔案（由 GitHub Actions 自動產生，請勿手動改）

## 每天的信怎麼來

`.github/workflows/daily-loveletter.yml` 每天東八區時間 00:00 自動執行，產生 `letters/YYYY-MM-DD.html` 並推上來。

## 在線上看

到 Settings → Pages，選擇 main 分支開啟 GitHub Pages，就可以在 `https://chungyi-kai.github.io/Loveletterdiary/` 打開。
