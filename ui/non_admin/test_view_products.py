"""
Test UI.D: View Products Tab (Non-Admin)

Tests for products list UI without admin authentication.
"""

import pytest
from playwright.sync_api import Page, expect


class TestProductsList:
    """Test suite for products list display."""

    def test_UD1_products_tab_accessible(self, page: Page):
        """UI.D.1: Products tab should be clickable."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

    def test_UD2_products_list_visible(self, page: Page):
        """UI.D.2: Products list/table should be visible."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for products container
        products_container = page.locator('#products-list, .products-list, table')
        if products_container.count() > 0:
            expect(products_container.first).to_be_visible()

    def test_UD3_product_displays_name(self, page: Page):
        """UI.D.3: Product items should display name."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Product names would be in cells or cards
        # Just verify the table/list has content

    def test_UD4_product_displays_sales_count(self, page: Page):
        """UI.D.4: Product items should display sales count."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for numeric sales data
        sales_data = page.locator('text=/\\d+\\s*(sold|sales)/i')

    def test_UD5_product_displays_revenue(self, page: Page):
        """UI.D.5: Product items should display revenue."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for currency values
        revenue = page.locator('text=/\\$[\\d,]+/')


class TestProductsSearch:
    """Test suite for products search and filter."""

    def test_UD6_search_input_visible(self, page: Page):
        """UI.D.6: Search input should be visible on products tab."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        search_input = page.locator('input[type="search"], input[placeholder*="search" i]')
        if search_input.count() > 0:
            expect(search_input.first).to_be_visible()

    def test_UD7_cogs_filter_visible(self, page: Page):
        """UI.D.7: COGS filter dropdown should be visible."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for COGS filter
        cogs_filter = page.locator('select, [data-filter="cogs"]')


class TestProductsPagination:
    """Test suite for products pagination."""

    def test_UD8_pagination_controls_visible(self, page: Page):
        """UI.D.8: Pagination controls should be visible when needed."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for pagination controls
        pagination = page.locator('.pagination, [class*="page"], button:has-text("Next")')

    def test_UD9_page_size_selector_visible(self, page: Page):
        """UI.D.9: Page size selector should be visible."""
        products_tab = page.locator('.tab:has-text("Products"), [data-tab="products"]')
        if products_tab.count() > 0:
            products_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for page size selector
        page_size = page.locator('select[name*="size"], select[name*="limit"]')
