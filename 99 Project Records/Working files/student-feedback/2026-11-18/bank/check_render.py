from pathlib import Path
import sys
from PIL import Image
root=Path.cwd(); work=Path(__file__).parent
sys.path.insert(0,str(root/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
from playwright.sync_api import sync_playwright
im=Image.open(work/'pages/poppler-page-21.png')
im.crop((40,70,330,190)).resize((870,360)).save(work/'pages/clip-check.png')
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,channel='msedge')
    page=browser.new_page()
    page.goto((root/'01 Unit 1 - Britain 1964-90/02 Revision Banks/01 My Britain Revision Bank/My Britain Revision Bank.html').as_uri())
    page.emulate_media(media='print'); page.evaluate('document.fonts.ready')
    page.pdf(path=str(work/'raw-check.pdf'),format='A4',prefer_css_page_size=True,print_background=True)
    browser.close()
