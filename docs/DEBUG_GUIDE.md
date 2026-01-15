## 🔍 DEBUG GUIDE - Tìm vấn đề Suno scroll

### Bước 1: Xác định số bài thực tế
1. Vào https://suno.com/me
2. Scroll xuống **cuối cùng** bằng tay
3. Tìm text dạng "XXX songs" ở footer/header
4. **Cho tôi biết số này!**

### Bước 2: Test scroll container
1. F12 → Console
2. Paste code sau (test scroll):

```javascript
// Test scroll container detection
const cands = [
  '[data-radix-scroll-area-viewport]',
  '[class*="ScrollArea"]',
  '[class*="scroll"]',
  'main',
  '#root'
];

for (const sel of cands) {
  const el = document.querySelector(sel);
  if (el) {
    console.log(`✅ Found: ${sel}`);
    console.log(`   Height: ${el.scrollHeight}px`);
    console.log(`   Visible: ${el.clientHeight}px`);
    console.log(`   Scrollable: ${el.scrollHeight > el.clientHeight}`);
  }
}

// Test window scroll
console.log(`\nWindow scroll:`);
console.log(`   Total: ${document.body.scrollHeight}px`);
console.log(`   Visible: ${window.innerHeight}px`);
```

3. **Screenshot kết quả cho tôi!**

### Bước 3: Test auto scroll
```javascript
// Scroll 10 lần và count songs
let count = 0;
for (let i = 0; i < 10; i++) {
  window.scrollTo(0, document.body.scrollHeight);
  await new Promise(r => setTimeout(r, 2000));
  const songs = document.querySelectorAll('a[href*="/song/"]');
  console.log(`Scroll ${i+1}: ${songs.length} songs`);
  if (songs.length > count) count = songs.length;
}
console.log(`Final: ${count} songs`);
```

### Bước 4: Check Network tab
1. F12 → **Network tab**
2. Scroll xuống
3. Tìm API calls (filter: XHR/Fetch)
4. **Screenshot các API requests** - đặc biệt là response có chứa song IDs

### Bước 5: Alternative - Dùng API trực tiếp
Nếu tìm được API endpoint, có thể query trực tiếp thay vì scroll!

---

## 🚀 Hoặc chạy ngay Test Script:

Paste vào Console (sau khi type `allow pasting`):
