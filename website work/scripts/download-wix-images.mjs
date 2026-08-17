import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(__dirname, '..');

const imageMap = {
    "https://static.wixstatic.com/media/2f6bfb_f2d65011933c4eb392dafb592f6d2f39~mv2.jpg/v1/fill/w_1899,h_670,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_f2d65011933c4eb392dafb592f6d2f39~mv2.jpg": "assets/images/hero/hero-megan-cotter.jpg",
    "https://static.wixstatic.com/media/2f6bfb_76551b93f1b4433ca441315fcb1c7dbf~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_1400262194.jpg": "assets/images/priorities/priority-energy.jpg",
    "https://static.wixstatic.com/media/2f6bfb_b5d6e1db0c004245b58c704e7492c184~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_1863583696.jpg": "assets/images/priorities/priority-healthcare.jpg",
    "https://static.wixstatic.com/media/2f6bfb_100344b58e724a87a275465e6d6d1b28~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_50567794.jpg": "assets/images/priorities/priority-forests.jpg",
    "https://static.wixstatic.com/media/2f6bfb_90cf1b1510e94bbd8b2d41fc53c15144~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/shutterstock_2038753229.jpg": "assets/images/priorities/priority-housing.jpg",
    "https://static.wixstatic.com/media/2f6bfb_9f43fc168d194565a9522b109e860959~mv2.jpg/v1/fill/w_202,h_202,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/Chariho%20middle%20school.jpg": "assets/images/priorities/priority-schools.jpg",
    "https://static.wixstatic.com/media/2f6bfb_584eb2e3a12a4f4d9a2d04a625a6b0c6~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_584eb2e3a12a4f4d9a2d04a625a6b0c6~mv2.png": "assets/images/endorsements/endorsement-1.png",
    "https://static.wixstatic.com/media/2f6bfb_8109d9361db441b898950d249f394462~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_8109d9361db441b898950d249f394462~mv2.png": "assets/images/endorsements/endorsement-2.png",
    "https://static.wixstatic.com/media/2f6bfb_d8f7637db6f849d4beba7549419cf9cc~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_d8f7637db6f849d4beba7549419cf9cc~mv2.png": "assets/images/endorsements/endorsement-3.png",
    "https://static.wixstatic.com/media/2f6bfb_4b31a89c9e7845f0ba4b8e7343e8d712~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_4b31a89c9e7845f0ba4b8e7343e8d712~mv2.png": "assets/images/endorsements/endorsement-4.png",
    "https://static.wixstatic.com/media/2f6bfb_6c8d1844b2f24c3a886a11e4c767f400~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_6c8d1844b2f24c3a886a11e4c767f400~mv2.png": "assets/images/endorsements/endorsement-5.png",
    "https://static.wixstatic.com/media/2f6bfb_009139f41b214a1dbb80b2d6a541703e~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_009139f41b214a1dbb80b2d6a541703e~mv2.png": "assets/images/endorsements/endorsement-6.png",
    "https://static.wixstatic.com/media/2f6bfb_c0e0b3c6628b49e69c17c80521e8e20e~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_c0e0b3c6628b49e69c17c80521e8e20e~mv2.png": "assets/images/endorsements/endorsement-7.png",
    "https://static.wixstatic.com/media/2f6bfb_9742d4a13e7146529712a6136d339396~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_9742d4a13e7146529712a6136d339396~mv2.png": "assets/images/endorsements/endorsement-8.png",
    "https://static.wixstatic.com/media/2f6bfb_10010834160447ecbfbf6b1462002f23~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_10010834160447ecbfbf6b1462002f23~mv2.png": "assets/images/endorsements/endorsement-9.png",
    "https://static.wixstatic.com/media/2f6bfb_a4055f756eb142fdbaf9b28b2612b588~mv2.png/v1/fill/w_136,h_136,al_c,q_85,usm_0.66_1.00_0.01,enc_auto/2f6bfb_a4055f756eb142fdbaf9b28b2612b588~mv2.png": "assets/images/endorsements/endorsement-10.png"
};

const delay = ms => new Promise(resolve => setTimeout(resolve, ms));

async function ensureDir(filePath) {
    const dir = path.dirname(filePath);
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
    }
}

async function run() {
    console.log("Launching Playwright to download images...");
    const browser = await chromium.launch({ headless: true });
    const context = await browser.newContext({
        userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        extraHTTPHeaders: {
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8'
        }
    });

    const manifest = [];
    let successCount = 0;

    for (const [url, localPath] of Object.entries(imageMap)) {
        const fullLocalPath = path.join(ROOT, localPath);
        await ensureDir(fullLocalPath);
        
        // Use the base (untransformed) URL if possible, fallback to the transformed one
        let targetUrl = url;
        if (url.includes("/v1/fill/")) {
            targetUrl = url.split("/v1/fill/")[0];
        }

        let downloaded = false;
        let finalUrl = targetUrl;
        
        console.log(`Downloading ${targetUrl} ...`);
        try {
            const page = await context.newPage();
            // Start listening for responses
            let response = null;
            
            // Navigate to the image URL directly
            response = await page.goto(targetUrl, { waitUntil: 'networkidle', referer: 'https://megancotterri.com/' });
            
            if (response && response.ok()) {
                const buffer = await response.body();
                // Avoid saving an empty or HTML error page
                if (buffer.length > 1000 && !response.headers()['content-type']?.includes('text/html')) {
                    fs.writeFileSync(fullLocalPath, buffer);
                    downloaded = true;
                    console.log(`  -> Success! Saved to ${localPath}`);
                }
            }
            
            // If base URL failed, try the transformed URL
            if (!downloaded) {
                console.log(`  -> Base URL failed or returned HTML. Trying transformed URL...`);
                finalUrl = url;
                response = await page.goto(url, { waitUntil: 'networkidle', referer: 'https://megancotterri.com/' });
                
                if (response && response.ok()) {
                    const buffer = await response.body();
                    if (buffer.length > 1000 && !response.headers()['content-type']?.includes('text/html')) {
                        fs.writeFileSync(fullLocalPath, buffer);
                        downloaded = true;
                        console.log(`  -> Success! Saved to ${localPath}`);
                    }
                }
            }
            
            await page.close();
            
            if (downloaded) {
                successCount++;
            } else {
                console.log(`  -> Failed: Could not get a valid image buffer.`);
            }
        } catch (e) {
            console.log(`  -> Error: ${e.message}`);
        }
        
        manifest.push({
            name: path.basename(localPath),
            originalUrl: finalUrl,
            localPath: localPath,
            status: downloaded ? "success" : "failed"
        });
        
        await delay(500); // Wait a bit between requests to avoid rate limits
    }

    await browser.close();

    // Write manifest
    const manifestPath = path.join(ROOT, 'assets', 'image-manifest.json');
    await ensureDir(manifestPath);
    fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2));

    console.log(`\nFinished! Downloaded ${successCount}/${Object.keys(imageMap).length} images.`);
    
    // Now verify HTML is properly referencing them (the previous script actually did the replacement,
    // but just to be sure we do it here if it's missing)
    let htmlPath = path.join(ROOT, 'index.html');
    if (fs.existsSync(htmlPath)) {
        let html = fs.readFileSync(htmlPath, 'utf-8');
        let htmlChanged = false;
        
        for (const [url, localPath] of Object.entries(imageMap)) {
            if (html.includes(url)) {
                html = html.replace(new RegExp(url.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g'), localPath);
                htmlChanged = true;
            }
        }
        
        if (htmlChanged) {
            fs.writeFileSync(htmlPath, html);
            console.log(`Updated index.html to use local paths.`);
        }
    }
}

run();