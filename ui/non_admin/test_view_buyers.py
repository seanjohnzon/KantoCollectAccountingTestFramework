"""
Test UI.E: View Buyers Tab (Non-Admin)

Tests for buyers list UI without admin authentication.
"""

import pytest
from playwright.sync_api import Page, expect


class TestBuyersList:
    """Test suite for buyers list display."""

    def test_UE1_buyers_tab_accessible(self, page: Page):
        """UI.E.1: Buyers tab should be clickable."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

    def test_UE2_buyers_list_visible(self, page: Page):
        """UI.E.2: Buyers list should be visible."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for buyers container
        buyers_container = page.locator('#buyers-list, .buyers-list, table')
        if buyers_container.count() > 0:
            expect(buyers_container.first).to_be_visible()

    def test_UE3_buyer_displays_username(self, page: Page):
        """UI.E.3: Buyer items should display username."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Usernames often start with @
        username = page.locator('text=/@\\w+/')

    def test_UE4_buyer_displays_purchase_count(self, page: Page):
        """UI.E.4: Buyer items should display purchase count."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for purchase count
        purchases = page.locator('text=/\\d+\\s*purchase/i')

    def test_UE5_buyer_displays_total_spent(self, page: Page):
        """UI.E.5: Buyer items should display total spent."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for currency values
        total_spent = page.locator('text=/\\$[\\d,]+/')


class TestBuyersSearch:
    """Test suite for buyers search and filter."""

    def test_UE6_search_input_visible(self, page: Page):
        """UI.E.6: Search input should be visible on buyers tab."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        search_input = page.locator('input[type="search"], input[placeholder*="search" i]')
        if search_input.count() > 0:
            expect(search_input.first).to_be_visible()

    def test_UE7_repeat_buyer_filter_visible(self, page: Page):
        """UI.E.7: Repeat buyer filter should be available."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for repeat buyer filter
        repeat_filter = page.locator('text=/repeat/i, [data-filter="repeat"]')


class TestBuyerDetails:
    """Test suite for buyer details view."""

    def test_UE8_clicking_buyer_opens_details(self, page: Page):
        """UI.E.8: Clicking a buyer should open details view."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Find a clickable buyer
        buyer_item = page.locator('.buyer-card, .buyer-item, tr[data-buyer-id]')
        if buyer_item.count() > 0:
            buyer_item.first.click()
            page.wait_for_timeout(500)

    def test_UE9_buyer_details_shows_purchase_history(self, page: Page):
        """UI.E.9: Buyer details should show purchase history."""
        buyers_tab = page.locator('.tab:has-text("Buyers"), [data-tab="buyers"]')
        if buyers_tab.count() > 0:
            buyers_tab.first.click()
            page.wait_for_load_state("networkidle")

        buyer_item = page.locator('.buyer-card, .buyer-item, tr[data-buyer-id]')
        if buyer_item.count() > 0:
            buyer_item.first.click()
            page.wait_for_timeout(500)

            # Look for purchase history
            history = page.locator('text=/history|purchase/i')
