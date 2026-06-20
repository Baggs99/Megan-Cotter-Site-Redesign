import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, '..');
const TEMP_DIR = path.join(ROOT, 'assets', 'downloaded_from_wix');

async function ensureDir(filePath) {
    const dir = path.dirname(filePath);
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
    }
}

async function run() {
    console.log("Launching Playwright to capture ALL live images...");
    const browser = await chromium.launch({ headless: true });
    const context = await browser.newContext({
        userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        viewport: { width: 1280, height: 800 }
    });

    const page = await context.newPage();
    let count = 0;
    const capturedUrls = [];

    await ensureDir(path.join(TEMP_DIR, 'dummy.txt'));

    page.on('response', async (response) => {
        const url = response.url();
        if (url.includes('wixstatic.com/media/') && response.ok()) {
            try {
                const contentType = response.headers()['content-type'] || '';
                if (contentType.includes('image')) {
                    const buffer = await response.body();
                    if (buffer.length > 1000) {
                        count++;
                        
                        // Extract a decent filename from the URL hash
                        let filename = `image_${count}`;
                        const match = url.match(/([a-z0-9]+_[a-z0-9]+~mv2\.(jpg|png|jpeg|webp|avif))/i);
                        if (match) {
                            filename = match[1];
                        } else {
                            if (contentType.includes('png')) filename += '.png';
                            else if (contentType.includes('jpeg') || contentType.includes('jpg')) filename += '.jpg';
                            else if (contentType.includes('webp')) filename += '.webp';
                            else if (contentType.includes('avif')) filename += '.avif';
                        }

                        fs.writeFileSync(path.join(TEMP_DIR, filename), buffer);
                        capturedUrls.push({ url, filename });
                        console.log(`Captured: ${filename}`);
                    }
                }
            } catch (e) {
                // Ignore read errors
            }
        }
    });

    console.log(`Navigating to https://megancotterri.com/ ...`);
    try {
        await page.goto('https://megancotterri.com/', { waitUntil: 'domcontentloaded', timeout: 30000 });
    } catch(e) {}

    console.log("Scrolling to trigger lazy loads...");
    for (let i = 0; i < 20; i++) {
        try { await page.evaluate(() => window.scrollBy(0, 500)); } catch(e){}
        await page.waitForTimeout(500);
    }
    
    await browser.close();
    
    fs.writeFileSync(path.join(TEMP_DIR, 'manifest.json'), JSON.stringify(capturedUrls, null, 2));
    console.log(`\nFinished capturing ${count} live images to ${TEMP_DIR}.`);
}

run().catch(console.error);