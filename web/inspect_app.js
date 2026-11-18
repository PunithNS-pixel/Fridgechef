import { chromium } from 'playwright';
import * as fs from 'fs';
import * as path from 'path';

const ARTIFACT_DIR = 'C:/Users/chara/.gemini/antigravity/brain/42de19e2-267a-4fbc-96ea-876e5ee095a1';

async function inspect() {
  console.log('Launching Chromium...');
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ viewport: { width: 420, height: 850 } }); // mobile-first view
  const page = await context.newPage();

  const logs = [];
  page.on('console', msg => logs.push(`[${msg.type()}] ${msg.text()}`));
  page.on('pageerror', err => logs.push(`[PAGE_ERROR] ${err.message}`));

  console.log('Navigating to http://localhost:5173...');
  await page.goto('http://localhost:5173', { waitUntil: 'networkidle' });

  // 1. Dashboard
  console.log('1. Checking Dashboard...');
  await page.waitForTimeout(2000);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '01_dashboard.png'), fullPage: true });

  // 2. Inventory
  console.log('2. Checking Inventory...');
  await page.click('a[href="/inventory"]');
  await page.waitForTimeout(2000);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '02_inventory.png'), fullPage: true });

  // Add Item in Inventory
  console.log('Adding "Fresh Mint" in Inventory...');
  const addBtn = await page.$('button:has-text("Add Item")');
  if (addBtn) {
    await addBtn.click();
    await page.waitForTimeout(500);
    // Fill the item name in modal
    await page.fill('div[role="dialog"] input[type="text"], input[placeholder*="Tomato"]', 'Fresh Mint');
    // Click the Add Item submit button inside modal
    const submitBtn = await page.$('div[role="dialog"] button:has-text("Add Item")');
    if (submitBtn) await submitBtn.click();
    await page.waitForTimeout(2000);
    await page.screenshot({ path: path.join(ARTIFACT_DIR, '03_inventory_after_add.png'), fullPage: true });
  }

  // 3. Scan
  console.log('3. Checking Scan...');
  await page.click('a[href="/scan"]');
  await page.waitForTimeout(1500);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '04_scan.png'), fullPage: true });

  // 4. Recipes
  console.log('4. Checking Recipes...');
  await page.click('a[href="/recommendations"]');
  await page.waitForTimeout(2000);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '05_recipes.png'), fullPage: true });

  // Recipe detail modal
  const cookBtn = await page.$('div:has-text("Cook"), span:has-text("Cook")');
  if (cookBtn) {
    await cookBtn.click();
    await page.waitForTimeout(1000);
    await page.screenshot({ path: path.join(ARTIFACT_DIR, '06_recipe_modal.png'), fullPage: true });
    // Click close/done
    const closeBtn = await page.$('button:has-text("Done"), button:has-text("Cancel"), button[aria-label="Close"]');
    if (closeBtn) await closeBtn.click();
    await page.waitForTimeout(500);
  }

  // 5. Meal Plan
  console.log('5. Checking Meal Plan...');
  await page.click('a[href="/plan"]');
  await page.waitForTimeout(1500);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '07_meal_plan.png'), fullPage: true });

  // 6. Shopping List
  console.log('6. Checking Shopping...');
  await page.click('a[href="/shopping"]');
  await page.waitForTimeout(1500);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '08_shopping.png'), fullPage: true });

  // 7. Settings
  console.log('7. Checking Settings...');
  await page.click('a[href="/settings"]');
  await page.waitForTimeout(1500);
  await page.screenshot({ path: path.join(ARTIFACT_DIR, '09_settings.png'), fullPage: true });

  await browser.close();
  console.log('SUCCESS: All 7 screens inspected and screenshots saved!');
  fs.writeFileSync(path.join(ARTIFACT_DIR, 'inspection_logs.json'), JSON.stringify(logs, null, 2));
}

inspect().catch(err => {
  console.error('Inspection failed:', err);
  process.exit(1);
});
