"""Render the public CV and social card. Run from the repository root."""
from base64 import b64encode
from html import escape
from pathlib import Path
from shutil import which
from urllib.parse import urljoin

import yaml
from playwright.sync_api import sync_playwright


def load(name):
    return yaml.safe_load(Path(name).read_text(encoding="utf-8"))


def link(label, url):
    href = urljoin("https://alexis.challande.eu/", url)
    return f'<a href="{escape(href)}">{escape(label)}</a>'


def references(items):
    for item in items:
        url = item["url"] if "url" in item else item["links"][0][1]
        yield f'<p>{link(item["title"], url)} · {escape(item["venue"])}</p>'


def advisories(items):
    for item in items:
        links = [link(name, url) for name, url in item["links"] if "-" in name]
        yield (f'<tr><td>{item["year"]}</td><td>{escape(item["project"])}</td>'
               f'<td>{" · ".join(links)}</td></tr>')


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page(viewport={"width": 1200, "height": 630})
    page.set_content(Path("docs/cv.html").read_text(encoding="utf-8"))
    for name in ("publications", "writing", "disclosures"):
        render = advisories if name == "disclosures" else references
        rows = "".join(render(load(f"data/{name}.yaml")))
        page.locator(f"#{name}").evaluate("(el, rows) => el.innerHTML = rows", rows)
    page.pdf(path="static/uploads/challande-cv.pdf", prefer_css_page_size=True)

    hero = load("hugo.yaml")["params"]["hero"]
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
        <p>Security Engineer &amp; Researcher<br>Trail of Bits · Paris, France</p>
        <small>alexis.challande.eu</small></div>
        <img src="{portrait}" alt="">
    """)
    assert page.locator("img").evaluate("el => el.naturalWidth > 0")
    page.screenshot(path="static/images/social.jpg", quality=94)
    browser.close()
