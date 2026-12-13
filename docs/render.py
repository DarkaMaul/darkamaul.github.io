"""Render the social card. Run from the repository root."""
from base64 import b64encode
from html import escape
from pathlib import Path
from shutil import which

import yaml
from playwright.sync_api import sync_playwright


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page(viewport={"width": 1200, "height": 630})
    hero = yaml.safe_load(Path("hugo.yaml").read_text(encoding="utf-8"))["params"]["hero"]
    role, company = hero["subtitle"].rsplit(" at ", 1)
    portrait = "data:image/jpeg;base64," + b64encode(Path("static" + hero["image"]).read_bytes()).decode()
    page.set_content(f"""
        <style>
          body {{ margin: 0; display: flex; align-items: center; height: 100vh;
                 justify-content: space-evenly; background: #f7f9fc; color: #183253;
                 font: 32px/1.45 'Open Sans', sans-serif; box-shadow: inset 0 14px #075bb9 }}
          h1 {{ font-size: 73px; letter-spacing: -3px; margin: 0 }}
          p {{ margin: 12px 0 44px }}
          small {{ color: #075bb9 }}
          img {{ width: 330px; border-radius: 24px }}
        </style>
        <div><h1>{escape(hero['title'])}</h1>
        <p>{escape(role)}<br>{escape(company)} · {escape(hero['location'])}</p>
        <small>alexis.challande.eu</small></div>
        <img src="{portrait}" alt="">
    """)
    assert page.locator("img").evaluate("el => el.naturalWidth > 0")
    page.evaluate("document.fonts.ready")
    page.screenshot(path="static/images/social.jpg", quality=94)
    browser.close()
