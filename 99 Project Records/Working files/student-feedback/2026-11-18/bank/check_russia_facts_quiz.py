from pathlib import Path
import sys,re,json
root=Path.cwd();work=Path(__file__).parent
sys.path.insert(0,str(root/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
from playwright.sync_api import sync_playwright
source=Path('C:/Users/chinu/.codex/visualizations/2026/11/18/01a1eee0-7b38-7db3-a321-fff77d2fc9e1/russia-years-facts.html')
html=source.read_text(encoding='utf-8')
assert '\\"' not in html and '\\n' not in html
answers=[q['a'] for q in json.loads((work/'russia-years-facts.json').read_text(encoding='utf-8'))]
assert len(answers)==24
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((work/'russia-facts-quiz-preview.html').as_uri(),wait_until='networkidle')
    frame=page.frame_locator('iframe')
    buttons=frame.locator('#ryf-answers button')
    buttons.first.wait_for()
    assert buttons.count()==4
    sizes=buttons.evaluate_all('(els)=>els.map(e=>({width:e.getBoundingClientRect().width,height:e.getBoundingClientRect().height}))')
    assert all(s['height']>=44 for s in sizes),sizes
    page.screenshot(path=str(work/'russia-facts-quiz-phone-initial.png'),full_page=True)
    buttons.nth(answers[0]).tap()
    assert frame.locator('#ryf-verdict').inner_text()=='✓ Correct'
    assert buttons.locator(':enabled').count()==0
    frame.locator('#ryf-next').tap()
    buttons.nth(1).tap()
    assert 'Incorrect' in frame.locator('#ryf-verdict').inner_text()
    page.screenshot(path=str(work/'russia-facts-quiz-phone-feedback.png'),full_page=True)
    frame.locator('#ryf-next').tap()
    page.set_viewport_size({'width':320,'height':844})
    for i in range(2,24):
        assert frame.locator('#ryf-count').inner_text()==f'Question {i+1} of 24'
        overflow=frame.locator('#russia-years-facts').evaluate('(e)=>e.scrollWidth > e.clientWidth+1')
        assert not overflow,i
        buttons.nth(answers[i]).tap()
        assert frame.locator('#ryf-verdict').inner_text()=='✓ Correct',i
        frame.locator('#ryf-next').tap()
    assert frame.locator('#ryf-count').inner_text()=='23 / 24 correct'
    assert 'Q2' in frame.locator('#ryf-end').inner_text()
    assert not errors,errors
    browser.close()
report={'questions':24,'correct_wrong_feedback':True,'score_and_missed_review':True,'mobile_widths':[320,390],'answer_button_sizes':sizes,'page_errors':errors,'answer_positions':{str(i):answers.count(i) for i in range(4)},'user_attempt':'not yet observed; these are automated checks only'}
(work/'russia-facts-quiz-verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report))
