"""Optional isolated UI smoke test; does not exercise HTTP or Excel upload."""
from pathlib import Path
import os,re
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def inline(name):
    return re.sub(r'<script src="([^"/]+)"></script>',lambda m:'<script>'+ (ROOT/m[1]).read_text()+'</script>',(ROOT/name).read_text())
with sync_playwright() as p:
    opts={'headless':True}
    if os.environ.get('CHROMIUM_PATH'):opts['executable_path']=os.environ['CHROMIUM_PATH']
    browser=p.chromium.launch(**opts)
    page=browser.new_page(accept_downloads=True); errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(inline('portfolio.html'))
    assert page.locator('#results tbody tr').count()==3
    page.locator('#demand').fill('50');page.locator('#run').click()
    assert page.locator('#results tbody tr').count()==3
    page.locator('#results tbody tr').first.click();assert page.locator('#detail tbody tr').count()==84
    with page.expect_download() as d:page.locator('#export').click()
    assert d.value.suggested_filename=='portfolio_risk.csv'
    page.close(); page=browser.new_page(); page.on("pageerror",lambda e:errors.append(str(e)))
    page.set_content(inline('studio.html'))
    page.locator('#forecastDemo').click();assert '1 changed' in page.locator('#forecastStatus').inner_text()
    page.close(); page=browser.new_page(accept_downloads=True); page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(inline('index.html'))
    assert page.locator('#results tr').count()==3
    page.locator('[data-p="1"]').click(); assert '1,640' in page.locator('#results').inner_text()
    page.locator('[data-p="2"]').click(); assert '2027-01-05' in page.locator('#results').inner_text()
    page.locator('#model').select_option('US'); assert '820' in page.locator('#interpretation').inner_text()
    page.locator('#observations').fill('Synthetic UI test only')
    with page.expect_download() as d:page.locator('#feedback').click()
    assert d.value.suggested_filename=='pilot_feedback.txt'
    assert 'Synthetic UI test only' in Path(d.value.path()).read_text()
    assert not errors,errors
    browser.close()
print('PASS: isolated Chromium portfolio, scenario, detail, CSV export and forecast demo')
