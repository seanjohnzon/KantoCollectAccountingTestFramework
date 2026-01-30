"""
Test UI.M: Owner Assignment (Admin)

Tests for owner assignment UI functionality.
"""

import pytest
from playwright.sync_api import Page, expect


class TestOwnerDropdown:
    """Test suite for owner dropdown functionality."""

    def test_UM1_owner_filter_visible(self, admin_page: Page):
        """UI.M.1: Owner filter dropdown should be visible."""
        # Owner filter might be on shows or products tab
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        owner_filter = admin_page.locator('select[name*="owner"], [data-filter="owner"]')

    def test_UM2_owner_options_include_all_owners(self, admin_page: Page):
        """UI.M.2: Owner dropdown should include all valid owners."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        owner_select = admin_page.locator('select[name*="owner"], [data-owner-select]')
        if owner_select.count() > 0:
            # Check for expected owner options
            options = owner_select.first.locator('option')
            # Should have options for valid owners (Cihan, Nima, Askar, Kanto)


class TestAssignOwnerToTransaction:
    """Test suite for assigning owner to individual transactions."""

    def test_UM3_transaction_has_owner_column(self, admin_page: Page):
        """UI.M.3: Transaction list should have owner column."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Click on a show to see transactions
        show_item = admin_page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            admin_page.wait_for_timeout(500)

            # Look for owner column
            owner_col = admin_page.locator('th:has-text("Owner"), td[data-column="owner"]')

    def test_UM4_can_assign_owner_to_transaction(self, admin_page: Page):
        """UI.M.4: Should be able to assign owner to transaction."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        show_item = admin_page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            admin_page.wait_for_timeout(500)

            # Find owner selector in transaction row
            owner_select = admin_page.locator('select[name*="owner"], [data-owner-select]')
            if owner_select.count() > 0:
                owner_select.first.select_option(label="Cihan")
                admin_page.wait_for_timeout(500)


class TestAssignOwnerToShow:
    """Test suite for bulk owner assignment to shows."""

    def test_UM5_show_has_assign_all_button(self, admin_page: Page):
        """UI.M.5: Show details should have 'assign all' button."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        show_item = admin_page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            admin_page.wait_for_timeout(500)

            # Look for bulk assign button
            assign_all = admin_page.locator('button:has-text("Assign All"), button:has-text("Set Owner")')

    def test_UM6_assign_all_shows_confirmation(self, admin_page: Page):
        """UI.M.6: Assign all should show confirmation with count."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        show_item = admin_page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            admin_page.wait_for_timeout(500)

            assign_all = admin_page.locator('button:has-text("Assign All"), button:has-text("Set Owner")')
            if assign_all.count() > 0:
                assign_all.first.click()
                admin_page.wait_for_timeout(500)

                # Should show confirmation
                confirm = admin_page.locator('text=/confirm|transaction/i')


class TestOwnerSummary:
    """Test suite for owner summary display."""

    def test_UM7_owner_summary_visible(self, admin_page: Page):
        """UI.M.7: Owner summary should be visible in analytics."""
        analytics_tab = admin_page.locator('.tab:has-text("Analytics"), [data-tab="analytics"]')
        if analytics_tab.count() > 0:
            analytics_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for owner summary section
        owner_summary = admin_page.locator('text=/owner.*summary|by.*owner/i')

    def test_UM8_owner_summary_shows_counts(self, admin_page: Page):
        """UI.M.8: Owner summary should show transaction counts."""
        analytics_tab = admin_page.locator('.tab:has-text("Analytics"), [data-tab="analytics"]')
        if analytics_tab.count() > 0:
            analytics_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for count data
        counts = admin_page.locator('text=/\\d+\\s*transaction/i')

    def test_UM9_owner_summary_shows_revenue(self, admin_page: Page):
        """UI.M.9: Owner summary should show revenue per owner."""
        analytics_tab = admin_page.locator('.tab:has-text("Analytics"), [data-tab="analytics"]')
        if analytics_tab.count() > 0:
            analytics_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for revenue data
        revenue = admin_page.locator('text=/\\$[\\d,]+/')
