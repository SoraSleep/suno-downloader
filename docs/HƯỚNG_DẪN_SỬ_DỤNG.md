# 🎵 HƯỚNG DẪN SỬ DỤNG SUNO DOWNLOADER

## 📖 Mục lục
1. [Giới thiệu](#giới-thiệu)
2. [Chuẩn bị](#chuẩn-bị)
3. [Bước 1: Thu thập danh sách bài hát](#bước-1-thu-thập-danh-sách-bài-hát)
4. [Bước 2: Tải nhạc với Streamlit](#bước-2-tải-nhạc-với-streamlit)
5. [Tính năng](#tính-năng)
6. [Xử lý lỗi](#xử-lý-lỗi)
7. [FAQ - Câu hỏi thường gặp](#faq)

---

## 🎯 Giới thiệu

**Suno Downloader** là công cụ tải nhạc từ Suno.com với đầy đủ **metadata** và **ảnh bìa**.

### ✨ Điểm nổi bật:
- ✅ Tự động thu thập danh sách từ thư viện Suno (5000+ bài)
- ✅ Tải hàng loạt với file JSON
- ✅ Tự động nhúng metadata ID3 (Title, Artist, Copyright)
- ✅ Tự động thêm ảnh bìa vào file MP3
- ✅ Giao diện đẹp, dễ sử dụng
- ✅ Hỗ trợ dừng/tiếp tục (giữ lại bài đã tải)

---

## 🔧 Chuẩn bị

### Yêu cầu:
- **Python 3.8+**
- **Trình duyệt**: Chrome hoặc Edge
- **Tài khoản Suno** (đã đăng nhập)

### Cài đặt thư viện:
```bash
cd c:\Users\ADMIN\.gemini\antigravity\playground\molten-hubble\suno_downloader
pip install streamlit aiohttp Pillow mutagen
```

---

## 📋 BƯỚC 1: Thu thập danh sách bài hát

### 🎯 Mục tiêu: 
Lấy danh sách tất cả bài hát từ thư viện Suno của bạn thành file JSON.

### 📝 Hướng dẫn chi tiết:

#### **1.1. Mở file code collector**
Mở file: `collector_auto.js` trong thư mục `suno_downloader`

**Cách mở:**
- Nhấn chuột phải → **Open With** → **Notepad** hoặc editor bất kỳ
- Hoặc kéo thả vào VS Code

#### **1.2. Copy toàn bộ code**
- Nhấn **Ctrl + A** (chọn tất cả)
- Nhấn **Ctrl + C** (copy)

#### **1.3. Mở trang Suno.com**
1. Mở trình duyệt Chrome/Edge
2. Vào trang: **https://suno.com/me**
3. **Đăng nhập** nếu chưa đăng nhập
4. Đợi trang load hoàn toàn (thấy danh sách bài hát)

#### **1.4. Mở Console Developer**
- Nhấn phím **F12** (hoặc **Ctrl + Shift + I**)
- Chọn tab **Console** (ở phía trên cùng)

#### **🛡️ 1.4.1. Bypass DevTools Detection (QUAN TRỌNG!)**

**Vấn đề:** Một số website (bao gồm Suno) phát hiện DevTools và chặn code.

**Dấu hiệu bị chặn:**
- Console hiển thị cảnh báo màu đỏ
- Script không chạy hoặc bị dừng giữa chừng
- Xuất hiện thông báo: "Debugger paused" hoặc "Stop!"

**🔧 Giải pháp chi tiết:**

**Cách 1: Disable Debugger Statements (Khuyến nghị)**

1. **Tìm tab "Sources"** trong DevTools (cạnh tab Console)
2. **Tìm icon ⏸️ (Pause)** ở góc phải trên
3. **Tìm checkbox "Disable JavaScript"** - KHÔNG tích vào đây
4. **Tìm icon ⚙️ (Settings)** hoặc **3 chấm ⋮** → **Settings**
5. Trong Settings, tìm phần **"Debugger"**
6. ✅ **Tích vào**: 
   - `Disable JavaScript source maps`
   - `Disable async stack traces`
7. **Đóng Settings**
8. **Quay lại tab Console**

**Cách 2: Override Debugger (Nâng cao)**

Paste code này TRƯỚC khi paste collector script:

```javascript
// Bypass debugger
(function() {
    const noop = () => {};
    window.debugger = noop;
    Object.defineProperty(window, 'debugger', {
        get: () => noop,
        set: noop
    });
    console.log('✅ Debugger bypassed!');
})();
```

**Cách 3: Sử dụng Incognito Mode**

1. Đóng tất cả cửa sổ Chrome
2. Mở **Chrome Incognito** (Ctrl + Shift + N)
3. Vào Suno.com/me và đăng nhập
4. F12 → Console
5. Paste code

**Cách 4: Disable Extensions**

1. F12 → Tab **Sources**
2. **Right-click** vào trang → **Inspect**
3. Góc phải trên, click **⋮** → **More tools** → **Developer tools settings**
4. Tắt tất cả Extensions trong DevTools

**Cách 5: Manual Breakpoint Skip**

Nếu script bị pause ở debugger:
1. Nhìn tab **Sources**, tìm dòng code bị highlight
2. Nhấn phím **F8** (Resume script execution)
3. Hoặc click nút **▶️** góc phải trên
4. Nếu bị pause lại → nhấn F8 liên tục cho đến khi chạy

**🎯 Test bypass thành công:**

Sau khi bypass, paste code test:
```javascript
console.log('✅ DevTools is working!');
```

Nếu thấy `✅ DevTools is working!` → OK, tiếp tục!

#### **⚠️ 1.4.2. Bypass Paste Warning (QUAN TRỌNG!)**

**Vấn đề:** Chrome/Edge sẽ **chặn paste** code lần đầu để bảo vệ người dùng.

**Dấu hiệu:**
- Khi nhấn Ctrl+V, **KHÔNG có gì xuất hiện**
- Hoặc hiển thị warning màu đỏ:
  ```
  Warning: Don't paste code into the DevTools Console 
  that you don't understand or haven't reviewed yourself.
  ```

**🔧 Giải pháp:**

**Bước 1:** Khi thấy warning, **GÕ CHÍNH XÁC** vào Console:
```
allow pasting
```

**Quan trọng:**
- ✅ Gõ chữ thường: `allow pasting` (có dấu cách)
- ❌ KHÔNG gõ: `Allow Pasting`, `allow-pasting`, `allowpasting`
- ✅ Nhấn **Enter** sau khi gõ

**Bước 2:** Console sẽ hiển thị:
```
✅ Pasting is now allowed
```

**Bước 3:** GIỜ MỚI paste code collector (Ctrl+V)

**💡 Lưu ý:**
- Chỉ cần gõ 1 lần duy nhất
- Lần sau paste sẽ không cần gõ lại
- Nếu refresh trang → phải gõ lại

**🎯 Test:**
Paste code test này để kiểm tra:
```javascript
console.log('✅ Paste is working!');
```

Nếu thấy `✅ Paste is working!` → Thành công!

#### **1.5. Paste code và chạy**
1. Click vào khung Console (dưới dấu `>`)
2. Nhấn **Ctrl + V** (paste code)
3. Nhấn **Enter** để chạy

#### **1.6. Đợi thu thập tự động**

Bạn sẽ thấy:
- 🎵 Hộp thông báo màu xanh góc phải hiển thị số bài
- Console log tiến độ: `[10] 156 songs | scroll: 8000px`
- Trang **tự động cuộn xuống** liên tục

**⏱️ Thời gian:**
- 500 bài: ~3-5 phút
- 1000 bài: ~5-10 phút
- 5000+ bài: ~15-30 phút

**💡 Lưu ý:**
- ⚠️ **KHÔNG TẮT trang** trong lúc chạy!
- ⚠️ **KHÔNG chuyển tab** khác (có thể làm chậm)
- ✅ Có thể thu nhỏ cửa sổ và làm việc khác

#### **1.7. Nhận file JSON**

Khi hoàn tất:
- Hộp thông báo đổi màu **XANH LÁ** và hiển thị "✅ DONE!"
- File JSON tự động **download** về máy
- Tên file: `suno_songs_XXX.json` (XXX là số lượng bài)

**Ví dụ:** `suno_songs_2847.json`

---

## 🚀 BƯỚC 2: Tải nhạc với Streamlit

### 🎯 Mục tiêu:
Sử dụng file JSON vừa lấy được để tải tất cả bài hát về máy.

### 📝 Hướng dẫn chi tiết:

#### **2.1. Chạy Streamlit App**
Mở **Command Prompt** hoặc **PowerShell** và chạy:
```bash
cd c:\Users\ADMIN\.gemini\antigravity\playground\molten-hubble\suno_downloader
streamlit run app.py
```

Trình duyệt tự động mở: **http://localhost:8501**

#### **2.2. Chọn thư mục lưu nhạc**
1. Nhìn sang **sidebar bên phải**
2. Nhấn nút **"📂 Chọn thư mục..."**
3. Chọn nơi bạn muốn lưu nhạc (VD: `D:\Music\Suno`)
4. Thư mục hiện tại hiển thị ngay bên dưới

> 💡 **Mặc định**: Nhạc sẽ lưu vào `downloads` trong thư mục app

#### **2.3. Upload file JSON**
1. Kéo thả file `suno_songs_XXX.json` vào khung **"📤 Chọn file JSON"**
2. Hoặc nhấn **"Browse files"** để chọn file
3. App hiển thị: ✅ **"Đã tải XXX bài từ file"**

#### **2.4. Xem danh sách bài hát (tùy chọn)**
- Nhấn vào **"📋 Xem danh sách (XXX bài)"** để preview
- Hiển thị 50 bài đầu tiên

#### **2.5. Bắt đầu tải nhạc**
1. Nhấn nút lớn **"🚀 BẮT ĐẦU TẢI"**
2. Theo dõi tiến độ:
   - **Bài đang tải**: Tên bài hiện tại (màu vàng)
   - **Thanh tiến độ**: % hoàn thành
   - **Thống kê real-time**: 
     - 📊 Tiến độ: 45/1000
     - ✅ Thành công: 43
     - ❌ Thất bại: 2

#### **2.6. Dừng/Tiếp tục (nếu cần)**
- Nhấn **"⏹️ DỪNG"** để hủy
- Các bài đã tải **được giữ nguyên**
- Có thể chạy lại để tải tiếp phần còn lại

#### **2.7. Hoàn tất!**
Khi xong, bạn thấy:
```
✅ Hoàn tất!
Thành công: 998 | Thất bại: 2
📂 Đã lưu tại: D:\Music\Suno
```

---

## 🎯 Tính năng

### 1. 📥 Thu thập tự động thông minh
- **Auto-scroll**: Tự động cuộn hết thư viện
- **Network hooking**: Bắt API requests để thu thập UUID
- **DOM parsing**: Đọc tên bài từ giao diện
- **Dedupe**: Tự động loại bỏ trùng lặp

### 2. 🎨 Tải nhạc với metadata đầy đủ
Mỗi file MP3 chứa:
- **🎵 Title**: Tên bài hát
- **👤 Artist**: RoganovDA
- **📀 Publisher**: RoganovDA
- **©️ Copyright**: Copyright © RoganovDA
- **🔗 Source URL**: Link gốc từ Suno
- **🖼️ Cover Art**: Ảnh bìa nhúng vào file

### 3. 🚀 Tải song song tối ưu
- **5 audio** + **1 cover** cùng lúc
- **Retry thông minh**: 5 lần với exponential backoff
- **Timeout**: 90 giây/file
- **Dedupe**: Bỏ qua file đã tồn tại

### 4. 🛡️ Xử lý lỗi tự động
- Tự động bỏ qua bài lỗi
- Log chi tiết vào `errors.log`
- Giữ nguyên bài đã tải

### 5. 📊 Thống kê Real-time
- Số bài đang thu thập (Bước 1)
- Bài đang tải hiện tại (Bước 2)
- Tỷ lệ thành công/thất bại
- Thanh tiến độ trực quan

---

## 🚨 Xử lý lỗi

### ❌ Lỗi BƯỚC 1 (Thu thập)

#### **"Không tìm thấy scroll container"**
**Nguyên nhân:** Trang Suno thay đổi cấu trúc.

**Giải pháp:**
1. Refresh trang (F5)
2. Đợi load hoàn toàn
3. Thử lại

#### **"Cuộn nhưng không thấy bài mới"**
**Nguyên nhân:** Đã hết bài hoặc mạng chậm.

**Giải pháp:**
1. Đợi thêm 1-2 phút
2. Script tự dừng sau 50 lần cuộn không có bài mới
3. Download JSON như bình thường

#### **"Console báo lỗi"**
**Giải pháp:**
1. Clear console (icon 🚫)
2. Copy lại code mới
3. Paste và Enter lại

---

### ❌ Lỗi BƯỚC 2 (Tải nhạc)

#### **"JSON contains 0 items"**
**Nguyên nhân:** File JSON rỗng hoặc sai định dạng.

**Giải pháp:**
1. Mở file JSON bằng Notepad
2. Kiểm tra có dạng:
   ```json
   [{"id":"...", "title":"...", "url":"..."}]
   ```
3. Nếu rỗng `[]` → chạy lại Bước 1

#### **"Download failed"**
**Nguyên nhân:**
- Bài hát đã xóa khỏi Suno
- Mạng không ổn định
- Suno CDN lỗi

**Giải pháp:**
- Bỏ qua (app tự động skip)
- Xem `errors.log` để biết bài nào lỗi
- Có thể thử lại sau

#### **"Can't select folder"**
**Nguyên nhân:** Thiếu thư viện tkinter.

**Giải pháp:**
```bash
pip install tk
```

---

## 📂 Kết quả

### File MP3 bạn nhận được:

```
D:\Music\Suno\
├── Tên bài hát 1.mp3      (+ metadata + cover)
├── Tên bài hát 2.mp3      (+ metadata + cover)
├── Tên bài hát v2.mp3     (trùng tên → tự động đổi)
└── ...
```

### Mở file MP3 trong Windows Media Player / VLC:
- ✅ Hiển thị tên bài
- ✅ Hiển thị artist: RoganovDA
- ✅ Hiển thị ảnh bìa
- ✅ Có link gốc trong Properties

---

## ❓ FAQ - Câu hỏi thường gặp

### **Q1: Tại sao phải chạy 2 bước riêng?**
A: Bước 1 (JavaScript) chạy trong trình duyệt để lấy danh sách. Bước 2 (Python) tải nhạc từ danh sách đó.

### **Q2: Có thể tải mà không cần Bước 1?**
A: Có, nếu bạn đã có file JSON từ nguồn khác (extension, API, tự tạo).

### **Q3: File JSON lấy 1 lần có dùng mãi được không?**
A: Không. Nếu bạn tạo bài mới trên Suno, cần chạy lại Bước 1 để cập nhật.

### **Q4: Tải được bao nhiêu bài cùng lúc?**
A: 5 audio + 1 cover song song. Không giới hạn tổng số.

### **Q5: Mất bao lâu để tải 1000 bài?**
A: Khoảng 2-4 giờ (tùy mạng). Mỗi bài ~3-5MB, tốc độ ~5 bài/phút.

### **Q6: Có thể tắt máy trong lúc tải không?**
A: KHÔNG! Phải để máy chạy. Nếu tắt → nhấn DỪNG trước, bài đã tải được giữ lại.

### **Q7: File MP3 chất lượng bao nhiêu?**
A: Chất lượng gốc từ Suno (128-320kbps tùy bài).

### **Q8: Tải lại bài cũ có bị trùng không?**
A: Không. App tự động đổi tên thành `Tên bài v2.mp3`, `v3.mp3`...

### **Q9: Có thể chia sẻ file JSON cho người khác không?**
A: Có, nhưng họ chỉ tải được bài **public**. Bài private cần tài khoản chủ sở hữu.

### **Q10: Code có an toàn không?**
A: 100% mã nguồn mở, chạy local, KHÔNG gửi dữ liệu đi đâu.

---

## 💡 Tips & Tricks

### ⚡ Tăng tốc độ:
1. Dùng mạng cáp (không dùng WiFi)
2. Tắt VPN/Proxy
3. Đóng tab/app khác

### 🎯 Tránh lỗi:
1. Bước 1: Không chuyển tab trong lúc thu thập
2. Bước 2: Không di chuyển/đổi tên file JSON đang upload
3. Kiểm tra dung lượng ổ đĩa (1000 bài ≈ 4GB)

### 🔄 Backup:
- Copy file JSON sang USB/Cloud (phòng mất)
- Export JSON định kỳ (mỗi tháng) để cập nhật

---

## 💝 Donate

Nếu tool giúp bạn tải được hàng ngàn bài nhạc, hãy mời tác giả **1 ly cà phê** nhé! ☕

- **PayPal**: [paypal.me/SoraSleep](https://paypal.me/SoraSleep)
- **MB Bank**: **SoraSleep**  
  *(Ngân hàng Quân đội Việt Nam)*

---

## 📜 Tóm tắt nhanh

### **QUY TRÌNH 2 BƯỚC:**

```
📋 BƯỚC 1: THU THẬP DANH SÁCH
1. Mở file collector_auto.js
2. Copy toàn bộ code (Ctrl+A, Ctrl+C)
3. Vào https://suno.com/me (đăng nhập)
4. Nhấn F12 → Tab Console
5. Paste code (Ctrl+V) → Enter
6. Đợi 5-30 phút (tùy số bài)
7. File JSON tự động download

🎵 BƯỚC 2: TẢI NHẠC
1. Chạy: streamlit run app.py
2. Chọn thư mục lưu nhạc
3. Upload file JSON
4. Nhấn "BẮT ĐẦU TẢI"
5. Đợi hoàn tất!
```

---

## 📞 Hỗ trợ

- **Website**: SoraSleep.com
- **Issues**: Tạo issue trên GitHub
- **Telegram**: @slow_rda (tác giả gốc)

---

**🎵 Chúc bạn thu thập và tải nhạc thành công!**

**Copyright © 2025 SoraSleep. All rights reserved.**
