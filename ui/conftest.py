"""
UI Test Configuration - Playwright Fixtures.

Provides browser, page, and authenticated page fixtures for UI testing.
"""

import pytest
from typing import Generator
from playwright.sync_api import sync_playwright, Browser, Page, BrowserContext

# Test environment URL
TEST_URL = "http://localhost:8000/whatnot-sales-test"
ADMIN_KEY = "1453"


@pytest.fixture(scope="session")
def browser() -> Generator[Browser, None, None]:
    """
    Session-scoped browser instance.

    Runs headless by default. Set HEADED=1 env var for visible browser.
    """
    import os

    headless = os.environ.get("HEADED", "0") != "1"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    """
    Function-scoped browser context.

    Each test gets a fresh context with isolated storage.
    """
    context = browser.new_context(
        viewport={"width": 1280, "height": 720},
        ignore_https_errors=True,
    )
    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    """
    Function-scoped page for non-admin UI tests.

    Navigates to test URL but does NOT authenticate.
    """
    page = context.new_page()
    page.goto(TEST_URL)

    # Wait for page to be fully loaded
    page.wait_for_load_state("networkidle")

    yield page
    page.close()


@pytest.fixture(scope="function")
def admin_page(context: BrowserContext) -> Generator[Page, None, None]:
    """
    Function-scoped page with admin authentication.

    Automatically enters admin key and waits for auth to complete.
    """
    page = context.new_page()
    page.goto(TEST_URL)

    # Wait for page to be fully loaded
    page.wait_for_load_state("networkidle")

    # Enter admin key in the admin key input
    admin_input = page.locator('input[placeholder*="Admin Key"], input[type="password"]')
    if admin_input.is_visible():
        admin_input.fill(ADMIN_KEY)

        # Click authenticate button
        auth_button = page.locator('button:has-text("Authenticate"), button:has-text("Login")')
        if auth_button.is_visible():
            auth_button.click()

            # Wait for authentication to complete
            page.wait_for_timeout(500)  # Brief wait for state update

    yield page
    page.close()


@pytest.fixture(scope="function")
def reset_test_db(admin_page: Page) -> None:
    """
    Reset the test database before running a test.

    Uses the test utility endpoint to clear all data.
    """
    # Navigate to test utilities or call reset endpoint
    admin_page.evaluate("""
        async () => {
            const response = await fetch('/api/v1/admin/whatnot-test/reset-database', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-Admin-Key': '1453'
                }
            });
            return response.ok;
        }
    """)

    # Refresh page to reflect reset state
    admin_page.reload()
    admin_page.wait_for_load_state("networkidle")


# Helper functions for common UI operations

def wait_for_toast(page: Page, text: str = None, timeout: int = 5000) -> bool:
    """
    Wait for a toast notification to appear.

    Args:
        page: Playwright page
        text: Optional text to match in toast
        timeout: Max wait time in ms

    Returns:
        True if toast appeared, False otherwise
    """
    try:
        toast_selector = '.toast, .notification, [role="alert"]'
        if text:
            page.wait_for_selector(f'{toast_selector}:has-text("{text}")', timeout=timeout)
        else:
            page.wait_for_selector(toast_selector, timeout=timeout)
        return True
    except Exception:
        return False


def wait_for_modal(page: Page, timeout: int = 5000) -> bool:
    """
    Wait for a modal dialog to appear.

    Args:
        page: Playwright page
        timeout: Max wait time in ms

    Returns:
        True if modal appeared, False otherwise
    """
    try:
        modal_selector = '.modal, [role="dialog"], .dialog'
        page.wait_for_selector(modal_selector, timeout=timeout)
        return True
    except Exception:
        return False


def close_modal(page: Page) -> None:
    """Close any open modal dialog."""
    close_button = page.locator('.modal-close, [aria-label="Close"], button:has-text("Cancel")')
    if close_button.is_visible():
        close_button.click()
        page.wait_for_timeout(300)


def get_table_rows(page: Page, table_selector: str = "table tbody tr") -> int:
    """
    Get the number of rows in a table.

    Args:
        page: Playwright page
        table_selector: CSS selector for table rows

    Returns:
        Number of rows in the table
    """
    return page.locator(table_selector).count()


def click_tab(page: Page, tab_name: str) -> None:
    """
    Click on a navigation tab.

    Args:
        page: Playwright page
        tab_name: Name of the tab to click
    """
    tab = page.locator(f'.tab:has-text("{tab_name}"), [data-tab="{tab_name.lower()}"]')
    tab.click()
    page.wait_for_load_state("networkidle")


def fill_form(page: Page, fields: dict) -> None:
    """
    Fill multiple form fields.

    Args:
        page: Playwright page
        fields: Dict of {selector or label: value}
    """
    for key, value in fields.items():
        # Try as label first, then as selector
        field = page.locator(f'input[name="{key}"], input[placeholder*="{key}"], label:has-text("{key}") + input')
        if field.is_visible():
            field.fill(str(value))
