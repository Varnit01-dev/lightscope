import asyncio
import sys

if sys.platform == 'win32':
    asyncio.set_event_loop_policy(
        asyncio.WindowsProactorEventLoopPolicy()
    )
from playwright.async_api import async_playwright
import json
import logging
import base64


file = "titles.json"

class BrowserEngine:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    async def start(self):
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(headless=True)
        print("LightScope engine started")

    async def navigate(self, url: str) -> dict:
        self.page = await self.browser.new_page()
        await self.page.goto(url)
        title = await self.page.title()
        return {"url": url, "title": title}

    async def get_dom(self) -> dict:
        text = await self.page.evaluate("""() => {
            const clone = document.body.cloneNode(true);
            ['script', 'style', 'nav', 'footer'].forEach(tag => {
                clone.querySelectorAll(tag).forEach(el => el.remove());
            });
            return clone.innerText || clone.textContent || "";
        }""")
        links = await self.page.evaluate("""() => 
            Array.from(document.querySelectorAll('a[href]'))
                .map(a => a.href)
                .filter(h => h.startsWith('http'))
                .slice(0, 20)
        """)
        return {"text": text[:3000], "links": links}

    async def screenshot(self) -> str:
        img_bytes = await self.page.screenshot()
        return base64.b64encode(img_bytes).decode()

    async def click(self, selector: str) -> dict:
        await self.page.click(selector)
        return {"status": "clicked", "selector": selector}

    async def type_text(self, selector: str, text: str) -> dict:
        await self.page.fill(selector, text)
        return {"status": "typed", "selector": selector}

    async def stop(self) -> None:
        await self.browser.close()
        await self.playwright.stop()


async def test(url):
    engine = BrowserEngine()
    await engine.start()
    result = await engine.navigate(url)
    print(result)
    dom = await engine.get_dom()
    print(dom["text"][:200])
    await engine.stop()

if __name__ == "__main__":
    asyncio.run(
        test(
            "https://news.ycombinator.com"
        )
    )
