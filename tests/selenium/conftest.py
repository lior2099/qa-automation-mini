import pytest
import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    # Setup: create Chrome driver
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,720")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(2)

    yield driver

    # Teardown: quit browser
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshots_dir = Path("reports/screenshots")
            screenshots_dir.mkdir(parents=True, exist_ok=True)

            screenshot_path = screenshots_dir / f"{item.nodeid.replace('::', '__').replace('/', '_').replace('\\', '_')}.png"
            driver.save_screenshot(str(screenshot_path))

            extra = getattr(rep, "extra", [])
            try:
                import pytest_html
                extra.append(pytest_html.extras.image(str(screenshot_path)))
            except Exception:
                pass
            rep.extra = extra