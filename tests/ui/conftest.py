"""Standalone Playwright fixtures, without a pytest browser plugin.

When a browser test fails, its page is saved to test-results/<test name>/:
  screenshot.png  what the page looked like at the moment of failure
  trace.zip       a step-by-step recording; open it with
                  python -m playwright show-trace <path to trace.zip>
CI uploads the test-results folder with every run.
"""
import re
import shutil

import pytest
from playwright.sync_api import sync_playwright

FAILED = pytest.StashKey[bool]()


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Remember whether a test failed, so the page fixture can read it afterwards."""
    report = yield
    if report.failed:
        item.stash[FAILED] = True
    return report


@pytest.fixture
def page(request):
    test_name = re.sub(r'[^\w.-]+', '-', request.node.name).strip('-')
    evidence = request.config.rootpath / 'test-results' / test_name
    shutil.rmtree(evidence, ignore_errors=True)  # drop evidence from an earlier run

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        page = context.new_page()
        yield page
        try:
            if request.node.stash.get(FAILED, False):
                evidence.mkdir(parents=True, exist_ok=True)
                # Save the trace even if the screenshot cannot be taken.
                try:
                    page.screenshot(path=evidence / 'screenshot.png', full_page=True)
                finally:
                    context.tracing.stop(path=evidence / 'trace.zip')
            else:
                context.tracing.stop()
        finally:
            context.close()
            browser.close()
