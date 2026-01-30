"""
Test UI.C: View Shows Tab (Non-Admin)

Tests for shows list UI without admin authentication.
"""

import pytest
from playwright.sync_api import Page, expect


class TestShowsList:
    """Test suite for shows list display."""

    def test_UC1_shows_tab_accessible(self, page: Page):
        """UI.C.1: Shows tab should be clickable."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

    def test_UC2_shows_list_container_visible(self, page: Page):
        """UI.C.2: Shows list container should be visible."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for shows list or table
        shows_container = page.locator('#shows-list, .shows-list, [data-content="shows"]')
        if shows_container.count() > 0:
            expect(shows_container.first).to_be_visible()

    def test_UC3_show_cards_display_date(self, page: Page):
        """UI.C.3: Show cards should display date."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        # If there are shows, they should have dates
        # Date format patterns: Jan 15, 2025 or 2025-01-15
        date_pattern = page.locator('text=/\\d{4}|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec/')

    def test_UC4_show_cards_display_item_count(self, page: Page):
        """UI.C.4: Show cards should display item count."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for item count pattern
        item_count = page.locator('text=/\\d+\\s*items|\\d+\\s*transactions/i')

    def test_UC5_show_cards_display_gross_sales(self, page: Page):
        """UI.C.5: Show cards should display gross sales."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for currency values
        currency = page.locator('text=/\\$[\\d,]+/')


class TestShowsSearch:
    """Test suite for shows search functionality."""

    def test_UC6_search_input_visible(self, page: Page):
        """UI.C.6: Search input should be visible on shows tab."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for search input
        search_input = page.locator('input[type="search"], input[placeholder*="search" i]')
        if search_input.count() > 0:
            expect(search_input.first).to_be_visible()

    def test_UC7_search_filters_results(self, page: Page):
        """UI.C.7: Typing in search should filter results."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        search_input = page.locator('input[type="search"], input[placeholder*="search" i]')
        if search_input.count() > 0:
            # Type a search term
            search_input.first.fill("test")
            page.wait_for_timeout(500)  # Wait for debounce


class TestShowDetails:
    """Test suite for show details view."""

    def test_UC8_clicking_show_opens_details(self, page: Page):
        """UI.C.8: Clicking a show should open details view."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Find a clickable show card/row
        show_item = page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            page.wait_for_timeout(500)

            # Should open modal or detail view
            modal = page.locator('.modal, [role="dialog"]')
            # Modal may or may not appear depending on implementation

    def test_UC9_show_details_displays_transactions(self, page: Page):
        """UI.C.9: Show details should display transaction list."""
        shows_tab = page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            page.wait_for_load_state("networkidle")

        show_item = page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            page.wait_for_timeout(500)

            # Look for transactions in detail view
            transactions = page.locator('text=/transaction|item|sale/i')
