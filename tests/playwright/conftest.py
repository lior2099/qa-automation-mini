import pytest
import os
from pathlib import Path


from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def playwright_instance():
    # Start Playwright once per session
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright_instance):
    # Launch one browser for the entire session
    browser = playwright_instance.chromium.launch(headless=True)
    yield browser
    browser.close()

@pytest.fixture
def context(browser):
    # New isolated context per test (clean cookies/localStorage)
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture
def page(context):
    # New page per test
    page = context.new_page()
    yield page

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    # Only handle test failures in the "call" phase
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            screenshots_dir = Path("reports/screenshots")
            screenshots_dir.mkdir(parents=True, exist_ok=True)

            screenshot_path = screenshots_dir / f"{item.nodeid.replace('::', '__').replace('/', '_').replace('\\', '_')}.png"
            page.screenshot(path=str(screenshot_path))

            # Attach screenshot to pytest-html report if available
            extra = getattr(rep, "extra", [])
            try:
                import pytest_html  # provided by pytest-html plugin
                extra.append(pytest_html.extras.image(str(screenshot_path)))
            except Exception:
                # If pytest-html is not installed or fails, keep the file on disk
                pass
            rep.extra = extra