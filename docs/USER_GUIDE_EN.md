# 🎵 Suno Downloader - User Guide

## 🎯 Quick Start (5 Steps)

### 1️⃣ Run the app
```bash
streamlit run app.py
```
Opens at: http://localhost:8501

### 2️⃣ Choose download folder
- Click **"📂 Chọn thư mục..."** in sidebar
- Select where to save music
- Default: `./downloads`

### 3️⃣ Prepare JSON file
Required format:
```json
[
  {
    "id": "song-uuid",
    "title": "Song Title",
    "url": "https://suno.com/song/song-uuid"
  }
]
```

### 4️⃣ Upload JSON
- Drag & drop or click to browse
- App shows number of songs found

### 5️⃣ Start downloading
- Click **"🚀 BẮT ĐẦU TẢI"**
- Monitor progress
- Click **"⏹️ DỪNG"** to cancel (keeps downloaded songs)

---

## ✨ Features

✅ **Batch download** with JSON file  
✅ **Auto-embed metadata** (ID3 tags)  
✅ **Auto-download cover art**  
✅ **Beautiful dark UI** (orange gradient theme)  
✅ **Pause/Resume** support  
✅ **Duplicate handling** (auto-rename)  
✅ **Real-time progress** tracking  
✅ **Error logging** to `errors.log`  

---

## 📝 Supported JSON Keys

| Purpose | Supported Keys |
|---------|----------------|
| Song ID | `id`, `uuid`, `song_id` |
| Title | `title`, `name`, `song_title` |
| URL | `url`, `link`, `song_url` |

---

## 🎨 UI Review

### ✅ Design Highlights:
- 🌙 **Dark mode** with orange/gold accent (#f39c12)
- 📊 **Real-time stats**: Songs count, success/fail
- 🎯 **Current song display** while downloading
- 📈 **Progress bar** with percentage
- 🛡️ **Safe cancel** button (keeps downloaded files)

### 🎯 Improvements:
1. ✅ Added **STOP button** for safe cancellation
2. ✅ **Real-time current song** display
3. ✅ **Live success/failure** statistics
4. ✅ **Donate section** (PayPal + MB Bank)
5. ✅ **Professional footer** with copyright

---

## 🔧 Technical Details

- **Concurrent downloads**: 5 audio + 1 cover
- **Retry logic**: 5 attempts with exponential backoff
- **Timeout**: 90 seconds per file
- **Audio format**: MP3 (original Suno quality)
- **Metadata**: Full ID3v3 tags + APIC cover art

---

## 🐛 Troubleshooting

### Common Issues:

**"JSON contains 0 items"**
- Check JSON format at https://jsonlint.com
- Ensure UTF-8 encoding
- Must have `id`, `uuid`, or `song_id` key

**"Download failed"**
- Check internet connection
- Song may be deleted from Suno
- Check `errors.log` for details

**"Can't select folder"**
- Install tkinter: `pip install tk`

---

## 📂 File Structure

```
suno_downloader/
├── app.py                    # ← Main file (run this)
├── app_SORASLEEP_v1.py       # Backup
├── requirements.txt
├── errors.log               # Error logs
├── downloads/               # ← Downloaded music
└── HƯỚNG_DẪN_SỬ_DỤNG.md   # Vietnamese guide
```

---

## ❓ FAQ

**Q: Is it free?**  
A: Yes! Donations appreciated via PayPal or MB Bank.

**Q: Maximum songs?**  
A: No limit! Downloads 5 songs in parallel.

**Q: Audio quality?**  
A: Original Suno CDN quality (128-320kbps).

**Q: Can I resume failed downloads?**  
A: Yes! Re-upload JSON and run again. Skips existing files.

**Q: Privacy?**  
A: 100% offline. No data collection.

---

## 💝 Support

If this tool helps you, buy me a coffee ☕:
- **PayPal**: paypal.me/SoraSleep
- **MB Bank**: SoraSleep (Military Commercial Bank Vietnam)

---

## 📜 Version

- **Version**: 1.0 SoraSleep Edition
- **Updated**: Jan 3, 2026
- **Original**: RoganovDA
- **Customized**: SoraSleep

**Copyright © 2025 SoraSleep. All rights reserved.**

---

**🎵 Happy downloading!**
