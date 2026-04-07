#!/usr/bin/env python3
"""
Playwright test script for WeChat article templates.
Takes screenshots of each template in iPhone 12 Pro viewport (390x844).
"""
import asyncio
import os
from pathlib import Path
from playwright.async_api import async_playwright

TEMPLATES = [
    "editorial-minimal",
    "warm-humanist",
    "tech-slate",
    "brand-accent",
    "night-ink",
]

PREVIEW_DIR = Path(__file__).parent
SCREENSHOT_DIR = PREVIEW_DIR / "screenshots"

# iPhone 12 Pro viewport
VIEWPORT = {"width": 390, "height": 844}
DEVICE_SCALE_FACTOR = 3


async def main():
    SCREENSHOT_DIR.mkdir(exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch()

        for name in TEMPLATES:
            html_file = PREVIEW_DIR / f"{name}.html"
            if not html_file.exists():
                print(f"  SKIP {name}: HTML file not found")
                continue

            context = await browser.new_context(
                viewport=VIEWPORT,
                device_scale_factor=DEVICE_SCALE_FACTOR,
            )
            page = await context.new_page()

            file_url = f"file://{html_file.resolve()}"
            await page.goto(file_url)
            await page.wait_for_load_state("networkidle")

            # Full page screenshot
            screenshot_path = SCREENSHOT_DIR / f"{name}-full.png"
            await page.screenshot(path=str(screenshot_path), full_page=True)
            print(f"  OK {name}: {screenshot_path}")

            # Above-the-fold screenshot (first screen)
            fold_path = SCREENSHOT_DIR / f"{name}-fold.png"
            await page.screenshot(path=str(fold_path), full_page=False)
            print(f"  OK {name} (fold): {fold_path}")

            await context.close()

        await browser.close()

    print(f"\nAll screenshots saved to {SCREENSHOT_DIR}")


if __name__ == "__main__":
    asyncio.run(main())
