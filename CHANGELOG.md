# Changelog

All notable changes to Suno Downloader will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-05

### Added
- ✨ Initial public release
- 🎵 Batch MP3 download (320kbps) from Suno library
- 🖼️ Automatic metadata tagging (ID3) with cover art embedding
- 📊 Real-time progress tracking with success/fail counters
- ⏹️ Cancellable downloads (keeps already downloaded songs)
- 📁 Custom download folder selection with folder browser
- 🌐 JavaScript collector for auto-scrolling Suno library
- 🎨 Clean, modern Streamlit UI with dark theme
- 💻 Cross-platform support (Windows, macOS, Linux)
- 📖 Comprehensive documentation and FAQ
- 🐛 Error handling and retry logic
- 🔄 Async downloads for performance (5 concurrent)

### Technical
- Python 3.8+ support
- Dependencies: streamlit, aiohttp, mutagen, Pillow
- MIT License
- Clean code structure with type hints
- Proper .gitignore and repository structure

---

## Future Plans

### Planned Features
- [ ] Video download support
- [ ] Playlist organization
- [ ] Download history tracking
- [ ] Dark/Light theme toggle
- [ ] Multi-language support

### Under Consideration
- [ ] Desktop app packaging (PyInstaller)
- [ ] Docker container
- [ ] CLI version
- [ ] API rate limiting improvements

---

[1.0.0]: https://github.com/SoraSleep/suno-downloader/releases/tag/v1.0.0
