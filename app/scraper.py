from playwright.async_api import async_playwright

async def extraer_texto_web(url: str) -> str:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )
        page = await context.new_page()
        try:
            await page.goto(url, wait_until="domcontentloaded", timeout=30000)
            texto_limpio = await page.inner_text("body")
            return texto_limpio[:15000]
        finally:
            # 'finally' asegura que Chromium se cierre incluso si falla la carga
            await browser.close()