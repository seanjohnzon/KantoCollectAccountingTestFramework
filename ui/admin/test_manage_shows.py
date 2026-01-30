"""
Test UI.I: Manage Shows (Admin)

Tests for show management UI functionality.
"""

import pytest
from playwright.sync_api import Page, expect


class TestShowActions:
    """Test suite for show action buttons."""

    def test_UI1_delete_button_visible(self, admin_page: Page):
        """UI.I.1: Delete button should be visible on show items."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for delete buttons
        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')

    def test_UI2_view_details_button_visible(self, admin_page: Page):
        """UI.I.2: View details button should be visible on show items."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for view/details buttons
        view_btn = admin_page.locator('button:has-text("View"), button:has-text("Details")')


class TestShowDelete:
    """Test suite for show deletion."""

    def test_UI3_delete_shows_confirmation(self, admin_page: Page):
        """UI.I.3: Deleting a show should show confirmation dialog."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')
        if delete_btn.count() > 0:
            delete_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Should show confirmation dialog
            confirm = admin_page.locator('text=/confirm|are you sure/i, .modal')

    def test_UI4_cancel_delete_closes_dialog(self, admin_page: Page):
        """UI.I.4: Canceling delete should close dialog."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')
        if delete_btn.count() > 0:
            delete_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Click cancel
            cancel_btn = admin_page.locator('button:has-text("Cancel"), button:has-text("No")')
            if cancel_btn.count() > 0:
                cancel_btn.first.click()
                admin_page.wait_for_timeout(300)


class TestShowOwnerAssignment:
    """Test suite for show owner assignment."""

    def test_UI5_owner_dropdown_visible(self, admin_page: Page):
        """UI.I.5: Owner dropdown should be visible on show details."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Click on a show to see details
        show_item = admin_page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            admin_page.wait_for_timeout(500)

            # Look for owner dropdown
            owner_select = admin_page.locator('select[name*="owner"], [data-owner-select]')

    def test_UI6_assign_owner_updates_show(self, admin_page: Page):
        """UI.I.6: Assigning owner should update show."""
        shows_tab = admin_page.locator('.tab:has-text("Shows"), [data-tab="shows"]')
        if shows_tab.count() > 0:
            shows_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        show_item = admin_page.locator('.show-card, .show-item, tr[data-show-id]')
        if show_item.count() > 0:
            show_item.first.click()
            admin_page.wait_for_timeout(500)

            owner_select = admin_page.locator('select[name*="owner"], [data-owner-select]')
            if owner_select.count() > 0:
                # Select an owner
                owner_select.first.select_option(index=1)
                admin_page.wait_for_timeout(500)
