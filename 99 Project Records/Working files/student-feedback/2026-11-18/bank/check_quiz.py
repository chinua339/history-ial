from pathlib import Path
import sys,re,json
root=Path.cwd();work=Path(__file__).parent
sys.path.insert(0,str(root/'99 Project Records/Working files/student-feedback/2026-11-09/runtime-deps'))
from playwright.sync_api import sync_playwright
source=Path('C:/Users/chinu/.codex/visualizations/2026/11/18/01a1eee0-7b38-7db3-a321-fff77d2fc9e1/britain-hard-recall.html')
html=source.read_text(encoding='utf-8')
assert '\\"' not in html and '\\n' not in html
answers=[int(x) for x in re.findall(r',a:(\d),e:',html)]
assert len(answers)==30
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True)
    page=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((work/'quiz-preview.html').as_uri(),wait_until='networkidle')
    frame=page.frame_locator('iframe')
    buttons=frame.locator('#bhr-answers button')
    buttons.first.wait_for()
    assert buttons.count()==4
    sizes=buttons.evaluate_all('(els)=>els.map(e=>({width:e.getBoundingClientRect().width,height:e.getBoundingClientRect().height}))')
    assert all(s['height']>=44 for s in sizes),sizes
    page.screenshot(path=str(work/'quiz-phone-initial.png'),full_page=True)
    buttons.nth(answers[0]).tap()
    assert frame.locator('#bhr-verdict').inner_text()=='✓ Correct'
    assert buttons.locator(':enabled').count()==0
    frame.locator('#bhr-next').tap()
    buttons.nth(0).tap()
    assert 'Incorrect' in frame.locator('#bhr-verdict').inner_text()
    page.screenshot(path=str(work/'quiz-phone-feedback.png'),full_page=True)
    frame.locator('#bhr-next').tap()
    page.set_viewport_size({'width':320,'height':844})
    for i in range(2,30):
        assert frame.locator('#bhr-count').inner_text()==f'Question {i+1} of 30'
        overflow=frame.locator('#britain-hard-recall').evaluate('(e)=>e.scrollWidth > e.clientWidth+1')
        assert not overflow,i
        buttons.nth(answers[i]).tap()
        assert frame.locator('#bhr-verdict').inner_text()=='✓ Correct',i
        frame.locator('#bhr-next').tap()
    assert frame.locator('#bhr-count').inner_text()=='29 / 30 correct'
    assert 'Q2' in frame.locator('#bhr-end').inner_text()
    assert not errors,errors
    browser.close()
report={'questions':30,'correct_wrong_feedback':True,'score_and_missed_review':True,'mobile_widths':[320,390],'answer_button_sizes':sizes,'page_errors':errors,'answer_positions':{str(i):answers.count(i) for i in range(4)},'user_attempt':'not yet observed; these are automated checks only'}
(work/'quiz-verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report))
