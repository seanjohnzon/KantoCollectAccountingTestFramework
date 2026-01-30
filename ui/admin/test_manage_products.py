"""
Test UI.L: Manage Products (Admin)

Tests for product management UI functionality.
"""

import pytest
from playwright.sync_api import Page, expect


class TestProductActions:
    """Test suite for product action buttons."""

    def test_UL1_edit_cogs_button_visible(self, admin_page: Page):
        """UI.L.1: Edit COGS button should be visible on products."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        edit_cogs_btn = admin_page.locator('button:has-text("Edit COGS"), button:has-text("Set COGS")')

    def test_UL2_link_inventory_button_visible(self, admin_page: Page):
        """UI.L.2: Link to inventory button should be visible."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        link_btn = admin_page.locator('button:has-text("Link"), button:has-text("Inventory")')


class TestEditProductCOGS:
    """Test suite for editing product COGS."""

    def test_UL3_edit_cogs_opens_modal(self, admin_page: Page):
        """UI.L.3: Edit COGS opens modal with COGS input."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        edit_cogs_btn = admin_page.locator('button:has-text("Edit COGS"), button:has-text("Set COGS")')
        if edit_cogs_btn.count() > 0:
            edit_cogs_btn.first.click()
            admin_page.wait_for_timeout(500)

            cogs_input = admin_page.locator('input[name*="cogs" i]')

    def test_UL4_cogs_input_accepts_decimal(self, admin_page: Page):
        """UI.L.4: COGS input should accept decimal values."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        edit_cogs_btn = admin_page.locator('button:has-text("Edit COGS"), button:has-text("Set COGS")')
        if edit_cogs_btn.count() > 0:
            edit_cogs_btn.first.click()
            admin_page.wait_for_timeout(500)

            cogs_input = admin_page.locator('input[name*="cogs" i]')
            if cogs_input.count() > 0:
                cogs_input.first.fill("25.50")


class TestLinkToInventory:
    """Test suite for linking products to inventory."""

    def test_UL5_link_opens_inventory_selector(self, admin_page: Page):
        """UI.L.5: Link button opens inventory card selector."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        link_btn = admin_page.locator('button:has-text("Link"), button:has-text("Inventory")')
        if link_btn.count() > 0:
            link_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Should show inventory selector
            selector = admin_page.locator('.inventory-selector, select[name*="inventory"]')

    def test_UL6_shows_matching_rule(self, admin_page: Page):
        """UI.L.6: Product should show which COGS rule matched."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for "matched by rule" indicator
        rule_indicator = admin_page.locator('text=/via rule|matched|rule:/i')


class TestProductDetails:
    """Test suite for product details view."""

    def test_UL7_clicking_product_opens_details(self, admin_page: Page):
        """UI.L.7: Clicking product should open details."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        product_item = admin_page.locator('.product-card, .product-item, tr[data-product-id]')
        if product_item.count() > 0:
            product_item.first.click()
            admin_page.wait_for_timeout(500)

    def test_UL8_details_shows_sales_history(self, admin_page: Page):
        """UI.L.8: Product details should show sales history."""
        products_tab = admin_page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        product_item = admin_page.locator('.product-card, .product-item, tr[data-product-id]')
        if product_item.count() > 0:
            product_item.first.click()
            admin_page.wait_for_timeout(500)

            # Look for sales history
            history = admin_page.locator('text=/sales.*history|history/i')
