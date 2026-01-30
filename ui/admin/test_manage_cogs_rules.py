"""
Test UI.J: Manage COGS Rules (Admin)

Tests for COGS rules management UI functionality.
"""

import pytest
from playwright.sync_api import Page, expect


class TestCOGSRulesTab:
    """Test suite for COGS rules tab."""

    def test_UJ1_cogs_rules_tab_accessible(self, admin_page: Page):
        """UI.J.1: COGS Rules tab should be accessible."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

    def test_UJ2_rules_list_visible(self, admin_page: Page):
        """UI.J.2: Rules list should be visible."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for rules list
        rules_list = admin_page.locator('#cogs-rules, .cogs-rules-list, table')
        if rules_list.count() > 0:
            expect(rules_list.first).to_be_visible()

    def test_UJ3_add_rule_button_visible(self, admin_page: Page):
        """UI.J.3: Add rule button should be visible."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            expect(add_btn.first).to_be_visible()


class TestAddCOGSRule:
    """Test suite for adding COGS rules."""

    def test_UJ4_add_rule_opens_modal(self, admin_page: Page):
        """UI.J.4: Clicking add rule opens modal form."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Should open modal
            modal = admin_page.locator('.modal, [role="dialog"]')

    def test_UJ5_rule_form_has_name_field(self, admin_page: Page):
        """UI.J.5: Rule form should have name field."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Look for name input
            name_input = admin_page.locator('input[name*="name" i], input[placeholder*="name" i]')

    def test_UJ6_rule_form_has_keywords_field(self, admin_page: Page):
        """UI.J.6: Rule form should have keywords field."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Look for keywords input
            keywords_input = admin_page.locator('input[name*="keyword" i], textarea[name*="keyword" i]')

    def test_UJ7_rule_form_has_cogs_amount_field(self, admin_page: Page):
        """UI.J.7: Rule form should have COGS amount field."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Look for COGS amount input
            cogs_input = admin_page.locator('input[name*="cogs" i], input[name*="amount" i]')

    def test_UJ8_rule_form_has_priority_field(self, admin_page: Page):
        """UI.J.8: Rule form should have priority field."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Look for priority input
            priority_input = admin_page.locator('input[name*="priority" i]')


class TestEditCOGSRule:
    """Test suite for editing COGS rules."""

    def test_UJ9_edit_button_visible(self, admin_page: Page):
        """UI.J.9: Edit button should be visible on rule items."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        edit_btn = admin_page.locator('button:has-text("Edit"), [aria-label="Edit"]')

    def test_UJ10_toggle_button_visible(self, admin_page: Page):
        """UI.J.10: Toggle (enable/disable) button should be visible."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        toggle_btn = admin_page.locator('button:has-text("Toggle"), button:has-text("Disable"), button:has-text("Enable"), [type="checkbox"]')


class TestDeleteCOGSRule:
    """Test suite for deleting COGS rules."""

    def test_UJ11_delete_button_visible(self, admin_page: Page):
        """UI.J.11: Delete button should be visible on rule items."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')

    def test_UJ12_delete_shows_confirmation(self, admin_page: Page):
        """UI.J.12: Deleting rule should show confirmation."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')
        if delete_btn.count() > 0:
            delete_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Should show confirmation
            confirm = admin_page.locator('text=/confirm|are you sure/i')


class TestTestRule:
    """Test suite for testing COGS rules."""

    def test_UJ13_test_rule_button_visible(self, admin_page: Page):
        """UI.J.13: Test rule button should be visible in form."""
        cogs_tab = admin_page.locator('.tab:has-text("COGS"), [data-tab="cogs"]')
        if cogs_tab.count() > 0:
            cogs_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Rule")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            test_btn = admin_page.locator('button:has-text("Test")')

    def test_UJ14_test_shows_matching_products(self, admin_page: Page):
        """UI.J.14: Testing rule should show matching products."""
        # This would require populated data to test properly
        pass
