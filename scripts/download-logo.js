const { chromium } = require('playwright');
const fs = require('fs');

(async () => {
  console.log("Launching browser for logo...");
  const browser = await chromium.launch();
  const context = await browser.newContext();
  const page = await context.newPage();
  
  page.on('response', async (res) => {
    const url = res.url();
    if (url.includes('0e6af767cf564192a1e5f4e18cef3725')) {
      console.log('Found logo URL:', url);
      const buffer = await res.body();
      fs.writeFileSync('assets/images/logo.png', buffer);
      console.log('Logo downloaded successfully!');
    }
  });

  await page.goto('https://megancotterri.com/', {waitUntil: 'networkidle'});
  await browser.close();
})();