const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const browser = await chromium.launch();
  const context = await browser.newContext();
  const page = await context.newPage();
  
  page.on('response', async (res) => {
    const url = res.url();
    if (url.includes('6c0d04_207ba4dbe68a4f4cb472021f6e7b7b10~mv2.png')) {
      console.log('Found Richmond sign URL:', url);
      const buffer = await res.body();
      fs.writeFileSync('assets/images/priorities/priority-energy.png', buffer);
      console.log('Image downloaded successfully!');
      await browser.close();
      process.exit(0);
    }
  });

  await page.goto('https://megancotterri.com/');
})();