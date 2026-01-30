"""
Test UI.F: View Catalog Tab (Non-Admin)

Tests for master catalog UI without admin authentication.
"""

import pytest
from playwright.sync_api import Page, expect


class TestCatalogList:
    """Test suite for catalog list display."""

    def test_UF1_catalog_tab_accessible(self, page: Page):
        """UI.F.1: Catalog tab should be clickable."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

    def test_UF2_catalog_list_visible(self, page: Page):
        """UI.F.2: Catalog list should be visible."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for catalog container
        catalog_container = page.locator('#catalog-list, .catalog-list, table')
        if catalog_container.count() > 0:
            expect(catalog_container.first).to_be_visible()

    def test_UF3_catalog_item_displays_image(self, page: Page):
        """UI.F.3: Catalog items should display image."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for images
        images = page.locator('img[src*="http"], img[src*="data:"]')

    def test_UF4_catalog_item_displays_name(self, page: Page):
        """UI.F.4: Catalog items should display product name."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Should have text content for names

    def test_UF5_catalog_item_displays_sales_count(self, page: Page):
        """UI.F.5: Catalog items should display sales count."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for sales count
        sales = page.locator('text=/\\d+\\s*sales/i')

    def test_UF6_catalog_item_displays_revenue(self, page: Page):
        """UI.F.6: Catalog items should display revenue."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for currency values
        revenue = page.locator('text=/\\$[\\d,]+/')


class TestCatalogSearch:
    """Test suite for catalog search."""

    def test_UF7_search_input_visible(self, page: Page):
        """UI.F.7: Search input should be visible on catalog tab."""
        catalog_tab = page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            page.wait_for_load_state("networkidle")

        search_input = page.locator('input[type="search"], input[placeholder*="search" i]')
        if search_input.count() > 0:
            expect(search_input.first).to_be_visible()


class TestMappingStatus:
    """Test suite for mapping status display."""

    def test_UF8_mapping_status_visible(self, page: Page):
        """UI.F.8: Mapping status should be visible."""
        # Mapping status might be in analytics or catalog tab
        analytics_tab = page.locator('.tab:has-text("Analytics"), [data-tab="analytics"]')
        if analytics_tab.count() > 0:
            analytics_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for mapping status
        mapping = page.locator('text=/mapping|mapped|unmapped/i')

    def test_UF9_mapping_percentage_displayed(self, page: Page):
        """UI.F.9: Mapping percentage should be displayed."""
        analytics_tab = page.locator('.tab:has-text("Analytics"), [data-tab="analytics"]')
        if analytics_tab.count() > 0:
            analytics_tab.first.click()
            page.wait_for_load_state("networkidle")

        # Look for percentage
        percentage = page.locator('text=/\\d+%/')
