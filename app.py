#!/usr/bin/env python3
"""
🎵 Suno Downloader - Clean Streamlit UI
Download Suno songs with metadata and covers
"""
import os
import re
import json
import glob
import uuid
import random
import shutil
import asyncio
from typing import List, Optional, Dict

import streamlit as st
import aiohttp
from contextlib import asynccontextmanager
from PIL import Image
from mutagen.id3 import (
    ID3, APIC, COMM, TPE1, TPE2, TCOP, WXXX, TIT2, ID3NoHeaderError
)

# ===================== CONFIG ===================== #
AUTHOR = "SoraSleep"
PUBLISHER = "SoraSleep"
AUTHOR_URL = "https://github.com/SoraSleep/suno-downloader"
COPYRIGHT = "Copyright © 2025 SoraSleep"
CONCURRENT_AUDIO = 5
CONCURRENT_COVER = 1
RETRIES = 5
TIMEOUT_SECS = 90
BASE_ORIGIN = "https://suno.com"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# Page config
st.set_page_config(
    page_title="Suno Downloader",
    page_icon="🎵",
    layout="wide"
)

# Simple, clean CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .stApp {
        background: #0e1117;
        font-family: 'Inter', sans-serif;
    }
    
    /* Header */
    .header-container {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border-radius: 16px;
        margin-bottom: 2rem;
    }
    
    .app-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #f39c12;
        margin: 0;
    }
    
    .app-subtitle {
        color: #888;
        font-size: 1rem;
        margin-top: 0.5rem;
    }
    
    /* Cards */
    .info-card {
        background: #1a1a2e;
        border-radius: 12px;
        padding: 1.5rem;
        border: 1px solid #2a2a4e;
        margin-bottom: 1rem;
    }
    
    .stat-box {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        border: 1px solid #f39c1233;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #f39c12;
    }
    
    .stat-label {
        color: #888;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Song list */
    .song-row {
        background: #1a1a2e;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        border-left: 3px solid #f39c12;
        color: #fff;
    }
    
    .song-row.success { border-left-color: #2ecc71; }
    .song-row.failed { border-left-color: #e74c3c; }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #f39c12, #e67e22) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 600 !important;
    }
    
    /* File uploader */
    .stFileUploader {
        background: #1a1a2e;
        border-radius: 12px;
        padding: 1rem;
    }
    
    /* Progress */
    .stProgress > div > div {
        background: linear-gradient(90deg, #f39c12, #e67e22) !important;
    }
    
    /* Path display */
    .path-display {
        background: #0a0a0f;
        border-radius: 8px;
        padding: 0.75rem 1rem;
        color: #64ffda;
        font-family: monospace;
        font-size: 0.85rem;
        border: 1px solid #1a1a2e;
        word-break: break-all;
    }
    
    /* Result banner */
    .result-success {
        background: #1a3a2a;
        border: 1px solid #2ecc71;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        color: #2ecc71;
    }
    
    /* Download progress */
    .download-box {
        background: #1a1a2e;
        border: 1px solid #f39c12;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .current-song {
        background: linear-gradient(90deg, #f39c1220, transparent);
        border-left: 4px solid #f39c12;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
        color: #fff;
        font-size: 1.1rem;
    }
    
    .progress-stats {
        display: flex;
        justify-content: space-between;
        color: #888;
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


# ==================== UTILITY FUNCTIONS ==================== #
def log(msg: str, log_file: str = "errors.log"):
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(msg.rstrip() + "\n")

def clean_filename(text: str) -> str:
    name = re.sub(r'[<>:"/\\|?*\n\r]', '_', text)
    name = re.sub(r'\s+', ' ', name).strip()
    return name or "Untitled"

def get_free_filename(download_dir: str, base: str, ext: str) -> str:
    os.makedirs(download_dir, exist_ok=True)
    for v in range(1, 10000):
        suffix = "" if v == 1 else f" v{v}"
        candidate = os.path.join(download_dir, f"{base}{suffix}{ext}")
        if not os.path.exists(candidate):
            return candidate
    raise RuntimeError(f"Too many duplicate files for {base}{ext}")

def ensure_jpeg(image_file: str) -> str:
    if not os.path.exists(image_file):
        return image_file
    root, _ = os.path.splitext(image_file)
    out_jpg = root + ".jpg"
    try:
        with Image.open(image_file) as im:
            im.convert('RGB').save(out_jpg, format="JPEG", quality=92, optimize=True)
        return out_jpg
    except:
        return image_file

def tag_mp3_full(mp3_file: str, title: str, image_file: Optional[str], source_url: Optional[str]):
    try:
        try:
            audio = ID3(mp3_file)
        except ID3NoHeaderError:
            audio = ID3()
        audio.delall('APIC')
        if image_file and os.path.exists(image_file) and os.path.getsize(image_file) > 1024:
            jpeg_image = ensure_jpeg(image_file)
            with open(jpeg_image, 'rb') as img:
                audio.add(APIC(encoding=3, mime='image/jpeg', type=3, desc='Cover', data=img.read()))
        audio.delall('TIT2')
        audio.add(TIT2(encoding=3, text=title))
        audio['COMM'] = COMM(encoding=3, lang='eng', desc='desc', text=title)
        audio['TPE1'] = TPE1(encoding=3, text=AUTHOR)
        audio['TPE2'] = TPE2(encoding=3, text=PUBLISHER)
        audio['TCOP'] = TCOP(encoding=3, text=COPYRIGHT)
        audio.delall('WXXX')
        audio.add(WXXX(encoding=3, desc='Author URL', url=AUTHOR_URL))
        if source_url:
            audio.add(WXXX(encoding=3, desc='Source URL', url=source_url))
        audio.save(mp3_file, v2_version=3)
        return True
    except Exception as e:
        log(f"[ERROR] Failed to tag {mp3_file}: {e}")
        return False


# ==================== CDN & HTTP ==================== #
def audio_url(song_id: str) -> str:
    return f"https://cdn1.suno.ai/{song_id}.mp3"

def cover_url(song_id: str) -> str:
    return f"https://cdn2.suno.ai/image_{song_id}.jpeg"

def exp_backoff(attempt: int) -> float:
    return min(0.5 * (2 ** (attempt - 1)), 6.0) + random.uniform(0, 0.3)

@asynccontextmanager
async def fetch_ctx(session, url, headers=None):
    hdrs = {"User-Agent": USER_AGENT, **(headers or {})}
    async with session.get(url, headers=hdrs, timeout=TIMEOUT_SECS) as resp:
        resp.raise_for_status()
        yield resp

async def download_to(session, url, filename, headers=None) -> bool:
    try:
        async with fetch_ctx(session, url, headers) as resp:
            with open(filename, "wb") as f:
                async for chunk in resp.content.iter_chunked(65536):
                    f.write(chunk)
        return os.path.getsize(filename) >= 1024
    except:
        return False

async def download_audio(session, url, filename) -> bool:
    for attempt in range(1, RETRIES + 1):
        if await download_to(session, url, filename, {"Referer": BASE_ORIGIN}):
            return True
        await asyncio.sleep(exp_backoff(attempt))
    return False

async def download_cover(session, song_id, song_url, out_path) -> bool:
    url = cover_url(song_id)
    headers_list = [
        {"Accept": "image/*"},
        {"Accept": "image/*", "Referer": song_url},
        {},
    ]
    for headers in headers_list:
        for attempt in range(1, 3):
            if await download_to(session, url, out_path, headers):
                return True
            await asyncio.sleep(exp_backoff(attempt))
    return False


# ==================== INPUT PARSING ==================== #
def load_json_content(content: str) -> List[Dict[str, str]]:
    items = []
    try:
        data = json.loads(content)
        
        # Debug: show structure
        if isinstance(data, list):
            st.info(f"📊 JSON chứa {len(data)} items")
            if data and len(data) > 0:
                st.caption(f"Mẫu item đầu tiên: {list(data[0].keys()) if isinstance(data[0], dict) else type(data[0])}")
        elif isinstance(data, dict):
            st.info(f"📊 JSON là object với keys: {list(data.keys())}")
            # Maybe songs are nested?
            for key in data.keys():
                if isinstance(data[key], list):
                    st.caption(f"Key '{key}' chứa {len(data[key])} items")
                    data = data[key]  # Use the nested list
                    break
        
        for row in data:
            if not isinstance(row, dict):
                continue
            song_id = (row.get('id') or row.get('uuid') or row.get('song_id') or '').strip()
            url = (row.get('url') or row.get('link') or row.get('song_url') or '').strip()
            title = (row.get('title') or row.get('name') or row.get('song_title') or '').strip()
            if not song_id and url:
                song_id = url.rstrip('/').split('/')[-1]
            if song_id:
                items.append({
                    'id': song_id,
                    'url': url or f'{BASE_ORIGIN}/song/{song_id}',
                    'title': title or 'Untitled'
                })
    except Exception as e:
        st.error(f"Lỗi đọc JSON: {e}")
    return items

def load_input_file(path: str) -> List[Dict[str, str]]:
    with open(path, 'r', encoding='utf-8-sig') as f:
        return load_json_content(f.read())


# ==================== DOWNLOAD WORKER ==================== #
async def process_item(session, audio_sem, cover_sem, item, download_dir, tmp_dir):
    song_id = item['id']
    song_url = item.get('url', f'{BASE_ORIGIN}/song/{song_id}')
    title = item.get('title', 'Untitled')
    
    tmp_folder = os.path.join(tmp_dir, str(uuid.uuid4()))
    os.makedirs(tmp_folder, exist_ok=True)
    mp3_tmp = os.path.join(tmp_folder, "audio.mp3")
    img_tmp = os.path.join(tmp_folder, "cover.jpeg")

    try:
        async with audio_sem:
            ok_audio = await download_audio(session, audio_url(song_id), mp3_tmp)
        
        if not ok_audio:
            return {'title': title, 'status': 'failed'}

        async with cover_sem:
            cover_ok = await download_cover(session, song_id, song_url, img_tmp)

        tag_mp3_full(mp3_tmp, title, img_tmp if cover_ok else None, song_url)
        final_mp3 = get_free_filename(download_dir, clean_filename(title), ".mp3")
        shutil.move(mp3_tmp, final_mp3)
        return {'title': title, 'status': 'success', 'path': final_mp3}
    except Exception as e:
        log(f"[ERROR] {song_id}: {e}")
        return {'title': title, 'status': 'failed'}
    finally:
        shutil.rmtree(tmp_folder, ignore_errors=True)


async def download_all(items, download_dir, progress_bar, status_text, current_text):
    tmp_dir = os.path.join(download_dir, '.tmp')
    os.makedirs(download_dir, exist_ok=True)
    os.makedirs(tmp_dir, exist_ok=True)
    
    connector = aiohttp.TCPConnector(limit_per_host=2)
    timeout = aiohttp.ClientTimeout(sock_connect=TIMEOUT_SECS, sock_read=TIMEOUT_SECS)
    
    audio_sem = asyncio.Semaphore(CONCURRENT_AUDIO)
    cover_sem = asyncio.Semaphore(CONCURRENT_COVER)
    
    success, fail = 0, 0
    total = len(items)

    async with aiohttp.ClientSession(timeout=timeout, connector=connector) as session:
        for i, item in enumerate(items):
            # Check cancel flag
            if st.session_state.get('cancel_download', False):
                st.session_state.cancel_download = False
                break
            
            current_text.markdown(f"""
            <div class="current-song">
                🎵 <strong>{item['title'][:80]}</strong>
            </div>
            """, unsafe_allow_html=True)
            result = await process_item(session, audio_sem, cover_sem, item, download_dir, tmp_dir)
            
            if result['status'] == 'success':
                success += 1
            else:
                fail += 1
            
            progress_bar.progress((i + 1) / total)
            status_text.markdown(f"""
            <div class="progress-stats">
                <span>📊 Tiến độ: <strong>{i+1}</strong> / {total}</span>
                <span>✅ Thành công: <strong>{success}</strong></span>
                <span>❌ Thất bại: <strong>{fail}</strong></span>
            </div>
            """, unsafe_allow_html=True)

    shutil.rmtree(tmp_dir, ignore_errors=True)
    return success, fail, i + 1 if 'i' in dir() else 0


# ==================== MAIN UI ==================== #
def main():
    # Header
    st.markdown("""
    <div class="header-container">
        <h1 class="app-title">🎵 Suno Downloader</h1>
        <p class="app-subtitle">Tải nhạc Suno với metadata và ảnh bìa</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Session state
    if 'songs' not in st.session_state:
        st.session_state.songs = []
    if 'download_dir' not in st.session_state:
        st.session_state.download_dir = os.path.join(os.getcwd(), 'downloads')
    
    # Layout
    col_main, col_side = st.columns([3, 1])
    
    with col_side:
        st.markdown("### ⚙️ Cài đặt")
        
        # Download folder with browse button
        st.markdown("**📁 Lưu nhạc vào:**")
        
        # Default folder
        if 'download_dir' not in st.session_state:
            st.session_state.download_dir = os.path.join(os.getcwd(), 'downloads')
        
        # Browse button
        if st.button("📂 Chọn thư mục...", use_container_width=True):
            try:
                import tkinter as tk
                from tkinter import filedialog
                root = tk.Tk()
                root.withdraw()
                root.wm_attributes('-topmost', 1)
                folder = filedialog.askdirectory(
                    title="Chọn thư mục lưu nhạc",
                    initialdir=st.session_state.download_dir
                )
                root.destroy()
                if folder:
                    st.session_state.download_dir = folder
                    st.rerun()
            except Exception as e:
                st.error(f"Lỗi: {e}")
        
        # Show current path
        download_dir = st.session_state.download_dir
        st.code(download_dir, language=None)
        
        if os.path.exists(download_dir):
            mp3_count = len([f for f in os.listdir(download_dir) if f.endswith('.mp3')])
            st.success(f"✅ {mp3_count} bài đã tải")
        
        st.markdown("---")
        
        # Stats
        songs = st.session_state.songs
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-number">{len(songs)}</div>
            <div class="stat-label">Tổng số bài</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_main:
        # File Upload
        st.markdown("### 📤 Chọn file JSON")
        
        uploaded = st.file_uploader(
            "Kéo thả hoặc chọn file",
            type=['json'],
            help="File JSON: [{id, title, url}, ...]"
        )
        
        if uploaded:
            content = uploaded.read().decode('utf-8')
            st.session_state.songs = load_json_content(content)
            st.success(f"✅ Đã tải {len(st.session_state.songs)} bài từ file")
        

        
        st.markdown("---")
        
        # Song list preview
        songs = st.session_state.songs
        if songs:
            with st.expander(f"📋 Xem danh sách ({len(songs)} bài)"):
                for i, s in enumerate(songs[:50]):
                    st.markdown(f"**{i+1}.** {s['title']}")
                if len(songs) > 50:
                    st.info(f"... và {len(songs) - 50} bài khác")
            
            # Download button
            col_start, col_cancel = st.columns([3, 1])
            
            with col_start:
                start_btn = st.button("🚀 BẮT ĐẦU TẢI", use_container_width=True)
            
            with col_cancel:
                if st.button("⏹️ DỪNG", use_container_width=True, type="secondary"):
                    st.session_state.cancel_download = True
                    st.warning("⏸️ Đang dừng... Các bài đã tải được giữ lại.")
            
            if start_btn:
                st.session_state.cancel_download = False
                st.markdown("### 📥 Đang tải...")
                st.caption("💡 Nhấn nút DỪNG để hủy (các bài đã tải sẽ được giữ lại)")
                
                # Progress section
                progress = st.progress(0)
                status = st.empty()
                current = st.empty()
                
                success, fail, processed = asyncio.run(
                    download_all(songs, st.session_state.download_dir, progress, status, current)
                )
                
                current.empty()
                
                if processed < len(songs):
                    st.markdown(f"""
                    <div style="background: #3a3a1a; border: 1px solid #f39c12; border-radius: 12px; padding: 1.5rem; text-align: center; color: #f39c12;">
                        <h3>⏸️ Đã dừng!</h3>
                        <p>Đã tải: <b>{processed}</b> / {len(songs)} bài</p>
                        <p>Thành công: <b>{success}</b> | Thất bại: <b>{fail}</b></p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="result-success">
                        <h3>✅ Hoàn tất!</h3>
                        <p>Thành công: <b>{success}</b> | Thất bại: <b>{fail}</b></p>
                    </div>
                    """, unsafe_allow_html=True)
                st.markdown(f"📂 Đã lưu tại: `{st.session_state.download_dir}`")
        else:
            st.info("👆 Tải lên hoặc chọn file JSON để bắt đầu")
    
    # Footer / Copyright
    st.markdown("---")
    
    # Donate section
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem; margin: 1rem 0; background: linear-gradient(135deg, #2a2a1e, #1a1a2e); border-radius: 12px; border: 1px solid #f39c1244;">
        <p style="color: #fff; margin: 0 0 0.5rem 0; font-size: 1rem;">Nếu tool giúp ích cho bạn, hãy mời mình<br><strong>1 ly cà phê nhé!</strong> ☕</p>
        <p style="color: #888; margin: 0.5rem 0; font-size: 0.9rem;">💳 <strong>PayPal:</strong> <a href="https://paypal.me/SoraSleep" target="_blank" style="color: #64b5f6;">paypal.me/SoraSleep</a></p>
        <p style="color: #888; margin: 0.5rem 0; font-size: 0.9rem;">🏦 <strong>MB Bank:</strong> SoraSleep</p>
        <p style="color: #666; font-size: 0.8rem; font-style: italic;">(Ngân hàng Quân đội Việt Nam)</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Copyright
    st.markdown("""
    <div style="text-align: center; padding: 2rem 1rem; margin-top: 1rem; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 12px; border: 1px solid #f39c1233;">
        <h2 style="color: #f39c12; font-style: italic; margin: 0; font-size: 1.5rem;">SoraSleep.com</h2>
        <p style="color: #666; font-size: 0.85rem; margin-top: 0.5rem;">Copyright © 2025 SoraSleep. All rights reserved.</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
