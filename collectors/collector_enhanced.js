// SUNO COLLECTOR - ENHANCED VERSION
// Captures FULL audio URLs (MP3/WAV/FLAC) from API responses
// Paste in F12 Console on suno.com/me

(async () => {
    console.log('🚀 SUNO COLLECTOR - ENHANCED Audio URL Edition');
    console.log('📊 Captures MP3/WAV/FLAC URLs from API');
    console.log('⏱️  This will take 10-30 minutes\n');

    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const songs = new Map();
    const uuidRe = /([0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})/i;

    // Collect songs with audio URLs
    function upsert(id, data = {}) {
        const existing = songs.get(id) || {};
        songs.set(id, {
            id,
            title: data.title || existing.title || 'Untitled',
            url: data.url || existing.url || `https://suno.com/song/${id}`,
            // Audio URLs (may be empty if not found)
            audio_url: data.audio_url || existing.audio_url || null,
            video_url: data.video_url || existing.video_url || null,
            // Detected formats
            has_mp3: data.has_mp3 || existing.has_mp3 || false,
            has_wav: data.has_wav || existing.has_wav || false,
            has_flac: data.has_flac || existing.has_flac || false,
        });
    }

    // Hook network requests to capture API responses
    const _fetch = window.fetch;
    window.fetch = async (...args) => {
        const res = await _fetch(...args);

        try {
            const clone = res.clone();
            const text = await clone.text();

            // Try to parse as JSON
            let data;
            try {
                data = JSON.parse(text);
            } catch {
                // Not JSON, try regex matching for UUIDs
                const matches = [...text.matchAll(new RegExp(uuidRe, 'gi'))];
                for (const m of matches) {
                    upsert(m[1].toLowerCase());
                }
                return res;
            }

            // Parse JSON response for song data
            const processItem = (item) => {
                if (!item || typeof item !== 'object') return;

                const id = (item.id || item.uuid || item.song_id || '').toLowerCase();
                if (!id || !uuidRe.test(id)) return;

                const songData = {
                    title: item.title || item.display_name || item.metadata?.title,
                    url: item.url || `https://suno.com/song/${id}`,
                };

                // Look for audio URLs in various fields
                const possibleAudioKeys = [
                    'audio_url', 'audioUrl', 'audio_file', 'audioFile',
                    'video_url', 'videoUrl', 'media_url', 'mediaUrl',
                    'download_url', 'downloadUrl', 'stream_url', 'streamUrl'
                ];

                for (const key of possibleAudioKeys) {
                    const url = item[key];
                    if (url && typeof url === 'string') {
                        if (url.includes('.mp3')) {
                            songData.audio_url = url;
                            songData.has_mp3 = true;
                        } else if (url.includes('.wav')) {
                            songData.audio_url = url;
                            songData.has_wav = true;
                        } else if (url.includes('.flac')) {
                            songData.audio_url = url;
                            songData.has_flac = true;
                        } else if (url.includes('cdn') || url.includes('audio')) {
                            songData.audio_url = url;
                            // Try to guess format from URL
                            if (!songData.audio_url.includes('.')) {
                                // Try both
                                songData.has_mp3 = true; // Assume MP3 by default
                            }
                        }
                    }
                }

                // Also check nested objects
                if (item.metadata) processItem(item.metadata);
                if (item.audio) processItem(item.audio);
                if (item.media) processItem(item.media);

                upsert(id, songData);
            };

            // Handle different response structures
            if (Array.isArray(data)) {
                data.forEach(processItem);
            } else if (data.songs && Array.isArray(data.songs)) {
                data.songs.forEach(processItem);
            } else if (data.clips && Array.isArray(data.clips)) {
                data.clips.forEach(processItem);
            } else if (data.data) {
                if (Array.isArray(data.data)) {
                    data.data.forEach(processItem);
                } else {
                    processItem(data.data);
                }
            } else {
                processItem(data);
            }

        } catch (e) {
            console.error('Error parsing response:', e);
        }

        return res;
    };

    // Collect from DOM
    function collectFromDom() {
        const links = document.querySelectorAll('a[href*="/song/"]');
        for (const link of links) {
            const m = link.href.match(uuidRe);
            if (m) {
                const id = m[1].toLowerCase();
                upsert(id, {
                    title: link.textContent.trim(),
                    url: link.href
                });
            }
        }
    }

    // Find scrollable container
    function findScrollContainer() {
        const selectors = [
            '[data-radix-scroll-area-viewport]',
            'main',
            '[class*="ScrollArea"] > div',
            'div[style*="overflow: auto"]',
            'div[style*="overflow-y: auto"]'
        ];

        for (const sel of selectors) {
            const el = document.querySelector(sel);
            if (el && el.scrollHeight > el.clientHeight) {
                console.log(`📍 Found scroll container: ${sel}`);
                return el;
            }
        }

        const divs = document.querySelectorAll('div');
        for (const div of divs) {
            const style = getComputedStyle(div);
            if ((style.overflowY === 'auto' || style.overflowY === 'scroll')
                && div.scrollHeight > div.clientHeight + 500) {
                console.log(`📍 Found scrollable div: ${div.className.substring(0, 30)}`);
                return div;
            }
        }

        console.log('📍 Using window scroll');
        return null;
    }

    function scrollDown(container, amount) {
        if (container) {
            container.scrollTop += amount;
            return container.scrollTop;
        } else {
            window.scrollBy(0, amount);
            return window.scrollY;
        }
    }

    function getScrollPos(container) {
        return container ? container.scrollTop : window.scrollY;
    }

    function getMaxScroll(container) {
        if (container) {
            return container.scrollHeight - container.clientHeight;
        }
        return document.body.scrollHeight - window.innerHeight;
    }

    // Status display
    const statusDiv = document.createElement('div');
    statusDiv.style.cssText = 'position:fixed;top:10px;right:10px;background:#667eea;color:white;padding:20px;border-radius:12px;font-size:16px;z-index:99999;box-shadow:0 4px 20px rgba(0,0,0,0.3);min-width:250px;';
    document.body.appendChild(statusDiv);

    function updateStatus(msg) {
        const mp3Count = Array.from(songs.values()).filter(s => s.has_mp3).length;
        const wavCount = Array.from(songs.values()).filter(s => s.has_wav).length;
        const flacCount = Array.from(songs.values()).filter(s => s.has_flac).length;

        statusDiv.innerHTML = `
            <div style="font-size:24px;font-weight:bold;">🎵 ${songs.size}</div>
            <div style="font-size:12px;margin-top:5px;">songs collected</div>
            <div style="font-size:11px;margin-top:10px;opacity:0.8;">
                MP3: ${mp3Count} | WAV: ${wavCount} | FLAC: ${flacCount}
            </div>
            <div style="font-size:10px;margin-top:5px;opacity:0.6;">${msg}</div>
        `;
    }

    // Initial collect
    collectFromDom();
    updateStatus('Finding scroll container...');

    await sleep(2000);

    const scrollContainer = findScrollContainer();

    // AUTO SCROLL LOOP
    console.log('\n🔄 Starting auto-scroll...');
    updateStatus('Scrolling...');

    let noNewCount = 0;
    let lastCount = songs.size;
    let scrolls = 0;
    const maxScrolls = 10000;
    const scrollAmount = 800;
    const scrollDelay = 500;

    for (let i = 0; i < maxScrolls; i++) {
        const before = getScrollPos(scrollContainer);
        scrollDown(scrollContainer, scrollAmount);
        await sleep(scrollDelay);
        const after = getScrollPos(scrollContainer);

        collectFromDom();
        scrolls++;

        if (i % 10 === 0) {
            updateStatus(`Scroll ${scrolls} | Pos: ${Math.round(after)}px`);
            const mp3 = Array.from(songs.values()).filter(s => s.has_mp3).length;
            const wav = Array.from(songs.values()).filter(s => s.has_wav).length;
            console.log(`  [${scrolls}] ${songs.size} songs | MP3: ${mp3} | WAV: ${wav}`);
        }

        if (songs.size === lastCount) {
            noNewCount++;
        } else {
            noNewCount = 0;
        }
        lastCount = songs.size;

        if (noNewCount >= 50) {
            console.log(`\n⏹️ No new songs after 50 scrolls, stopping`);
            break;
        }

        if (after >= getMaxScroll(scrollContainer) - 10) {
            console.log(`\n⏹️ Reached bottom of page`);
            await sleep(2000);
            collectFromDom();
            if (after >= getMaxScroll(scrollContainer) - 10) {
                break;
            }
        }
    }

    collectFromDom();

    console.log(`\n✅ ✅ ✅ COLLECTION COMPLETE!`);
    console.log(`📊 Total: ${songs.size} songs`);

    const list = Array.from(songs.values());
    const mp3Count = list.filter(s => s.has_mp3).length;
    const wavCount = list.filter(s => s.has_wav).length;
    const flacCount = list.filter(s => s.has_flac).length;
    const withUrls = list.filter(s => s.audio_url).length;

    console.log(`📁 With audio URLs: ${withUrls}`);
    console.log(`🎵 MP3: ${mp3Count} | WAV: ${wavCount} | FLAC: ${flacCount}`);

    // Export
    const json = JSON.stringify(list, null, 2);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `suno_songs_enhanced_${list.length}.json`;
    a.click();
    URL.revokeObjectURL(url);

    statusDiv.style.background = '#4CAF50';
    updateStatus('DONE!');

    console.log(`\n📁 Downloaded: suno_songs_enhanced_${list.length}.json`);
    console.log('\n📝 Sample songs with audio URLs:');
    list.filter(s => s.audio_url).slice(0, 5).forEach((s, i) => {
        console.log(`  ${i + 1}. ${s.title}`);
        console.log(`     Audio: ${s.audio_url}`);
        console.log(`     Formats: ${s.has_mp3 ? 'MP3' : ''} ${s.has_wav ? 'WAV' : ''} ${s.has_flac ? 'FLAC' : ''}`);
    });

})();
