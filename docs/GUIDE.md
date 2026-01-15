# 🎵 Hướng dẫn sử dụng Suno Downloader (GitHub Version)

## 📝 **STEP 1: Collect Song List (Browser Console)**

### 1. Mở Suno Library
- Vào: https://suno.com/me
- Đảm bảo đã login
- Thấy danh sách bài hát

### 2. Mở DevTools Console
- Nhấn **F12** (hoặc Ctrl+Shift+I)
- Click tab **Console**

### 3. Copy và Paste Script
- Mở file: `devtool.js`
- Copy **TOÀN BỘ** nội dung (Ctrl+A, Ctrl+C)
- Paste vào Console (Ctrl+V)
- Nhấn **Enter**

### 4. Đợi Script Chạy
Script sẽ:
- ⏳ Auto-scroll xuống để load tất cả bài
- 📋 Collect song URLs và titles
- 💾 Tự động download 3 files:
  - `suno_songs.csv`
  - `suno_songs.tsv`
  - `suno_songs.json`

**Thời gian:** ~1-2 phút (tùy số bài)

### 5. Lưu File
Browser sẽ tự động download 3 files.

**Di chuyển files vào folder `suno_downloader`:**
```bash
# Từ Downloads folder, copy vào project:
Move-Item ~/Downloads/suno_songs.* ./suno_downloader/
```

---

## 📥 **STEP 2: Download Songs (Python)**

### 1. Kiểm tra file `list.txt`
Script Python cần file `list.txt` với format:
```
"https://suno.com/song/xxxxx" - "Song Title"
```

**Tạo từ CSV:**
```python
# Quick convert CSV to list.txt
import csv

with open('suno_songs.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    with open('list.txt', 'w', encoding='utf-8') as out:
        for row in reader:
            out.write(f'"{row["url"]}" - "{row["title"]}"\n')
```

**Hoặc dùng JSON:**
```python
import json

with open('suno_songs.json', 'r', encoding='utf-8') as f:
    songs = json.load(f)
    with open('list.txt', 'w', encoding='utf-8') as out:
        for s in songs:
            out.write(f'"{s["url"]}" - "{s["title"]}"\n')
```

### 2. Chạy Downloader
```bash
cd suno_downloader
python suno.py
```

### 3. Đợi Download
- Files sẽ được save vào folder `downloads/`
- Mỗi file có metadata + cover art embedded
- Progress bar hiển thị tiến độ

---

## ⚙️ **Troubleshooting**

### Issue: "No list.txt found"
**Giải pháp:** Tạo list.txt từ CSV/JSON như hướng dẫn trên

### Issue: "Download failed"
**Giải pháp:** 
- Check internet connection
- Đảm bảo đã login Suno (cookies còn valid)
- Thử download lại

### Issue: Console script không chạy
**Giải pháp:**
- Đảm bảo paste TOÀN BỘ script
- Check có error message trong Console không
- Clear console và thử lại

---

## 💡 **Tips**

### Giới hạn số bài test:
Edit `suno.py`, thêm limit:
```python
# Chỉ download 5 bài đầu
songs = songs[:5]
```

### Download với custom folder:
```bash
# Sẽ tạo folder downloads/ tự động
python suno.py
```

### Check progress:
Xem file `errors.log` nếu có lỗi

---

## 📂 **File Structure**

```
suno_downloader/
├── devtool.js              # Browser script
├── suno.py                 # Python downloader
├── requirements.txt        # Dependencies
├── suno_songs.csv          # Exported from browser (Step 1)
├── suno_songs.json         # Exported from browser (Step 1)
├── list.txt                # Created from CSV/JSON
├── downloads/              # Output folder (auto-created)
└── errors.log              # Error log
```

---

## ✅ **Expected Output**

### After Step 1 (Browser):
- 3 files downloaded: CSV, TSV, JSON
- Console shows: "Итог: найдено в DOM XXX..."

### After Step 2 (Python):
- Folder `downloads/` với .mp3 files
- Each file có metadata + cover art
- Progress bar shows completion

---

**Ready to start!** 🎵
