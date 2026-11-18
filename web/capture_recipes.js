import { chromium } from 'playwright';
import * as path from 'path';

const ARTIFACT_DIR = 'C:/Users/chara/.gemini/antigravity/brain/42de19e2-267a-4fbc-96ea-876e5ee095a1';

async function captureModal() {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ viewport: { width: 420, height: 850 } });
  const page = await context.newPage();

  await page.goto('http://localhost:5173/recommendations', { waitUntil: 'networkidle' });
  await page.waitForSelector('h4');
  await page.click('h4');
  await page.waitForTimeout(1500);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '06_recipe_detail_modal.png'), fullPage: true });

  await browser.close();
  console.log('Recipe detail modal screenshot captured successfully!');
}

captureModal().catch(console.error);
