"""Browser regression tests for the local vault interface.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_securevault.py
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def confirm(p):
    p.once("dialog", lambda d: d.accept())


def test_clearing_pending_operations(page):
    p = page
    pw = "example-passphrase"
    p.fill("#pw", pw)
    p.fill("#plain", "Example draft")
    p.click("#encrypt")
    p.wait_for_function(
        "document.querySelector('#msg').textContent.includes('saved')", timeout=15000
    )
    assert not p.input_value("#plain")
    original = p.evaluate("localStorage.getItem('vault')")
    for op in ["decrypt", "encrypt"]:
        p.fill("#pw", pw)
        if op == "encrypt":
            p.fill("#plain", "Replacement")
            confirm(p)
        assert p.evaluate(
            """op => {
          const el=id=>document.getElementById(id)
          window.pending=el(op).onclick()
          const locked=el('pw').disabled && el('plain').disabled && el('encrypt').disabled && el('decrypt').disabled
          el('lock').click()
          return locked
        }""",
            op,
        )
        p.evaluate("window.pending")
        assert p.inner_text("#msg") == "Screen cleared."
        assert not p.input_value("#plain") and not p.input_value("#pw")
        assert p.evaluate("localStorage.getItem('vault')") == original
    p.fill("#pw", pw)
    p.click("#decrypt")
    p.wait_for_function(
        "document.querySelector('#msg').textContent.includes('Unlocked')", timeout=15000
    )
    assert p.input_value("#plain") == "Example draft"


def test_cancelled_overwrite_keeps_saved_vault_and_unsaved_draft(page):
    page.fill("#pw", "local-example-password")
    page.fill("#plain", "Saved sample")
    page.click("#encrypt")
    page.wait_for_function(
        "document.querySelector('#msg').textContent.includes('saved')", timeout=15000
    )
    saved = page.evaluate("localStorage.getItem('vault')")
    page.fill("#pw", "different-local-example")
    page.fill("#plain", "Draft")
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.click("#encrypt")
    assert page.input_value("#plain") == "Draft"
    assert page.evaluate("localStorage.getItem('vault')") == saved
    page.click("#generate")
    assert page.inner_text("#generated")
    page.click("#lock")
    assert not page.input_value("#plain")
    assert not page.input_value("#pw")
    assert not page.inner_text("#generated")


def test_unlock_requires_confirmation_to_replace_a_draft(page):
    page.click("#decrypt")
    assert "No saved vault" in page.inner_text("#msg")
    page.fill("#pw", "example-test-passphrase")
    page.fill("#plain", "Original")
    page.click("#encrypt")
    page.wait_for_function(
        "document.querySelector('#msg').textContent.includes('saved')", timeout=15000
    )
    page.fill("#plain", "Unsaved edits")
    page.fill("#pw", "example-test-passphrase")
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.click("#decrypt")
    assert page.input_value("#plain") == "Unsaved edits"
    assert page.is_enabled("#decrypt")
    confirm(page)
    page.click("#decrypt")
    page.wait_for_function(
        "document.querySelector('#msg').textContent.includes('Unlocked')", timeout=15000
    )
    assert page.input_value("#plain") == "Original"
