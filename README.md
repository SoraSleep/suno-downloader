# 🎵 Suno Downloader

<div align="center">

![Suno Downloader](.github/screenshots/suno_readme_hero.png)

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Downloads](https://img.shields.io/github/downloads/SoraSleep/suno-downloader/total)
![Stars](https://img.shields.io/github/stars/SoraSleep/suno-downloader)

**A simple, elegant Streamlit app to batch download your Suno AI music library with metadata and cover art.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-screenshots) • [FAQ](#-faq)

</div>

---

## ✨ Features

![](.github/screenshots/suno_features_showcase.png)

- 🎵 **Batch Download MP3 (320kbps)** - Download your entire Suno library at once
- 🖼️ **Embedded Metadata** - Automatic ID3 tags with artist, title, and copyright
- 🎨 **Cover Art** - Album art automatically embedded in MP3 files
- 📊 **Progress Tracking** - Real-time download progress with success/fail counts
- ⏹️ **Cancellable Downloads** - Stop anytime, keeping successfully downloaded songs
- 📁 **Custom Save Location** - Choose where to save your music
- 🌐 **Auto-Collection** - JavaScript collector to scrape your Suno library

---

## 📸 Screenshots

### Main Interface
![Main Interface](.github/screenshots/suno_main_interface.png)
*Clean, modern UI with drag-and-drop file upload*

### Collector in Action
![Collector Console](.github/screenshots/suno_collector_console.png)
*JavaScript collector automatically scrolling and collecting song data*

### Download Progress
![Download Progress](.github/screenshots/suno_download_progress.png)
*Real-time progress tracking with success/fail statistics*

### Success!
![Success Result](.github/screenshots/suno_success_result.png)
*Completion screen showing download statistics*

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- A Suno account with songs in your library
- Modern web browser (Chrome, Firefox, Edge)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/SoraSleep/suno-downloader.git
   cd suno-downloader
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - Or manually visit the URL shown in terminal

---

## 📖 Usage

### Step 1: Collect Your Songs

1. Open [Suno.com/me](https://suno.com/me) in your browser
2. Log in to your account
3. Open Developer Console (F12)
4. Go to the **Console** tab
5. Copy the entire content of `collectors/collector_enhanced.js`
6. Paste into console and press **Enter**
7. Wait for auto-scroll to complete (10-30 minutes for large libraries)
8. JSON file will auto-download when finished

### Step 2: Download Your Music

1. In the Streamlit app, click **"Choose file"** or drag-and-drop your JSON
2. (Optional) Click **"📂 Chọn thư mục..."** to choose custom save location
3. Review the song count in the sidebar
4. Click **"🚀 BẮT ĐẦU TẢI"** to start downloading
5. Monitor progress in real-time
6. Find your MP3 files in the `downloads/` folder (or your chosen location)

**Note:** You can click **"⏹️ DỪNG"** anytime to cancel. Already downloaded songs will be kept.

---

## 📂 Project Structure

```
suno-downloader/
├── app.py                    # Main Streamlit application
├── collectors/
│   └── collector_enhanced.js # Browser script to collect song data
├── requirements.txt          # Python dependencies
├── LICENSE                   # MIT License
├── README.md                 # This file
├── .github/
│   └── screenshots/          # UI screenshots
└── docs/                     # Additional documentation
    ├── GUIDE.md
    ├── QUICK_START.md
    └── DEBUG_GUIDE.md
```

---

## 🎧 Technical Details

### Audio Quality

- **Format:** MP3
- **Bitrate:** 320 kbps (constant)
- **Sample Rate:** 44.1 kHz
- **Channels:** Stereo
- **Quality:** ~95% compared to WAV original
- **File Size:** ~3 MB per 3:30 song

### Metadata Embedded

Each downloaded MP3 includes:
- ✅ Song title
- ✅ Artist/Author info
- ✅ Copyright notice
- ✅ Album cover art (JPEG)
- ✅ Source URL (link to original Suno song)

---

## 🔧 Dependencies

- **streamlit** - Web UI framework
- **aiohttp** - Async HTTP requests for fast downloads
- **mutagen** - MP3 metadata tagging (ID3)
- **Pillow** - Image processing for cover art

See `requirements.txt` for specific versions.

---

## ❓ FAQ

### **Q: Can I download WAV/FLAC files?**
**A:** No. Suno's CDN only hosts MP3 files. The MP3 320kbps quality is excellent (~95% of WAV) and suitable for 99% of use cases.

### **Q: Why does the collector take so long?**
**A:** The collector needs to scroll through your entire library to find all songs. For libraries with 1000+ songs, this can take 10-30 minutes. Be patient!

### **Q: Some songs failed to download. What happened?**
**A:** Occasional failures can occur due to network issues or CDN unavailability. You can re-run the app with the same JSON to retry failed songs.

### **Q: Can I use this to download other people's songs?**
**A:** This tool is designed for downloading **your own** Suno library. Respect copyright and don't use it for piracy.

### **Q: Is this officially supported by Suno?**
**A:** No. This is a community-created tool. Use at your own discretion.

### **Q: Can I run this on Mac/Linux?**
**A:** Yes! The tool is cross-platform. Python and dependencies work on Windows, macOS, and Linux.

---

## 🐛 Troubleshooting

### "Module not found" errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Collector doesn't scroll
- Make sure you're on `suno.com/me` (your library page)
- Try refreshing the page and running the script again
- Check browser console for error messages

### Downloads are slow
- Default: 5 concurrent downloads. This is intentional to avoid rate limiting
- Network speed and CDN latency affect download time

### Cover art not showing
- Some songs may not have cover art on Suno's CDN
- The downloader will skip cover embedding if unavailable

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

See `CONTRIBUTING.md` for detailed guidelines.

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 💖 Support

If this tool helped you, consider:

- ⭐ **Star** this repository
- 🐛 **Report** bugs via Issues
- 💡 **Suggest** features via Discussions
- 💰 **Donate** to help development

### Donation

- **PayPal:** [paypal.me/SoraSleep](https://paypal.me/SoraSleep)
- **MB Bank (Vietnam):** SoraSleep

---

## 📞 Contact

- **Issues:** [GitHub Issues](https://github.com/SoraSleep/suno-downloader/issues)
- **Discussions:** [GitHub Discussions](https://github.com/SoraSleep/suno-downloader/discussions)
- **Telegram:** [@slow_rda](https://t.me/slow_rda)

---

## ⚠️ Disclaimer

This tool is for personal use to download **your own** Suno creations. Please respect copyright laws and Suno's Terms of Service. The developers are not responsible for misuse of this tool.

---

## 🙏 Acknowledgments

- **Suno AI** for creating an amazing music generation platform
- **Streamlit** team for the awesome web framework
- All contributors and users who provided feedback

---

<div align="center">

**Made with ❤️ for the Suno community**

[⬆ Back to Top](#-suno-downloader)

</div>
