# 🎵 QUICK START - Suno Downloader

## ⚡ 2 BƯỚC ĐƠN GIẢN

---

## 📋 BƯỚC 1: Lấy danh sách bài hát (5-30 phút)

### 🎯 Làm gì: 
Thu thập tất cả UUID bài hát từ thư viện Suno thành file JSON.

### 📝 Cách làm:

1. **Mở file code**:
   ```
   collector_auto.js
   ```

2. **Copy toàn bộ code**:
   ```
   Ctrl + A → Ctrl + C
   ```

3. **Vào Suno**:
   ```
   https://suno.com/me
   (Đăng nhập nếu chưa)
   ```

4. **Mở Console**:
   ```
   Nhấn F12
   → Tab "Console"
   
   ⚠️ NẾU BỊ CHẶN:
   - Paste code bypass trước:
     (function(){const noop=()=>{};window.debugger=noop;})();
   - Hoặc nhấn F8 nếu bị pause
   - Xem HƯỚNG_DẪN_SỬ_DỤNG.md mục 1.4.1
   ```

5. **Bypass paste warning**:
   ```
   Nếu paste không được:
   → Gõ: allow pasting
   → Enter
   ```

6. **Paste code và chạy**:
   ```
   Ctrl + V → Enter
   ```

6. **Đợi tự động**:
   ```
   ⏱️ 500 bài: ~5 phút
   ⏱️ 1000 bài: ~10 phút
   ⏱️ 5000+ bài: ~30 phút
   
   ⚠️ KHÔNG TẮT trang!
   ⚠️ KHÔNG chuyển tab!
   ```

7. **Nhận file JSON**:
   ```
   ✅ File tự động download: suno_songs_XXX.json
   ```

---

## 🎵 BƯỚC 2: Tải nhạc (2-4 giờ cho 1000 bài)

### 🎯 Làm gì:
Dùng file JSON để tải tất cả nhạc về máy (có metadata + ảnh bìa).

### 📝 Cách làm:

1. **Chạy app**:
   ```bash
   streamlit run app.py
   ```
   → Mở http://localhost:8501

2. **Chọn thư mục lưu**:
   ```
   Sidebar → "📂 Chọn thư mục..."
   Chọn: VD: D:\Music\Suno
   ```

3. **Upload JSON**:
   ```
   Kéo thả file: suno_songs_XXX.json
   ```

4. **Bắt đầu tải**:
   ```
   Nhấn: "🚀 BẮT ĐẦU TẢI"
   ```

5. **Theo dõi**:
   ```
   📊 Tiến độ: 45/1000
   ✅ Thành công: 43
   ❌ Thất bại: 2
   ```

6. **Hoàn tất**:
   ```
   ✅ Hoàn tất!
   📂 Đã lưu tại: D:\Music\Suno
   ```

---

## 🎯 KẾT QUẢ

Bạn có:
- ✅ File MP3 chất lượng cao
- ✅ Metadata đầy đủ (Title, Artist, Copyright)
- ✅ Ảnh bìa nhúng sẵn
- ✅ Link gốc từ Suno

---

## ⚠️ LƯU Ý

### BƯỚC 1:
- ✅ Phải đăng nhập Suno
- ⚠️ KHÔNG tắt trang khi đang chạy
- ⚠️ KHÔNG chuyển sang tab khác

### BƯỚC 2:
- ✅ Kiểm tra dung lượng ổ đĩa (1000 bài ≈ 4GB)
- ⚠️ KHÔNG tắt máy khi đang tải
- ✅ Có thể nhấn "DỪNG" để hủy an toàn

---

## 🚨 Lỗi thường gặp

### "JSON contains 0 items"
→ Chạy lại BƯỚC 1

### "Download failed"
→ Bỏ qua, app tự động skip

### "Can't select folder"
→ `pip install tk`

---

## 💝 Donate

☕ Mời tác giả 1 ly cà phê nếu tool hữu ích:
- **PayPal**: paypal.me/SoraSleep
- **MB Bank**: SoraSleep

---

**🎵 Vậy là xong! Chúc bạn tải nhạc vui vẻ!**

Copyright © 2025 SoraSleep
