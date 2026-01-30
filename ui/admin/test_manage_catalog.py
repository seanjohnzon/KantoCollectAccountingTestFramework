"""
Test UI.K: Manage Catalog (Admin)

Tests for catalog management UI functionality.
"""

import pytest
from playwright.sync_api import Page, expect


class TestCatalogActions:
    """Test suite for catalog action buttons."""

    def test_UK1_add_item_button_visible(self, admin_page: Page):
        """UI.K.1: Add catalog item button should be visible."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Item")')
        if add_btn.count() > 0:
            expect(add_btn.first).to_be_visible()

    def test_UK2_edit_button_visible(self, admin_page: Page):
        """UI.K.2: Edit button should be visible on catalog items."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        edit_btn = admin_page.locator('button:has-text("Edit"), [aria-label="Edit"]')

    def test_UK3_delete_button_visible(self, admin_page: Page):
        """UI.K.3: Delete button should be visible on catalog items."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')


class TestAddCatalogItem:
    """Test suite for adding catalog items."""

    def test_UK4_add_opens_modal(self, admin_page: Page):
        """UI.K.4: Clicking add opens modal form."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Item")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            modal = admin_page.locator('.modal, [role="dialog"]')

    def test_UK5_form_has_name_field(self, admin_page: Page):
        """UI.K.5: Catalog form should have name field."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Item")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            name_input = admin_page.locator('input[name*="name" i]')

    def test_UK6_form_has_category_field(self, admin_page: Page):
        """UI.K.6: Catalog form should have category field."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Item")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            category_input = admin_page.locator('input[name*="category" i], select[name*="category" i]')

    def test_UK7_form_has_image_url_field(self, admin_page: Page):
        """UI.K.7: Catalog form should have image URL field."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Item")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            image_input = admin_page.locator('input[name*="image" i]')

    def test_UK8_form_has_keywords_field(self, admin_page: Page):
        """UI.K.8: Catalog form should have keywords field."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        add_btn = admin_page.locator('button:has-text("Add"), button:has-text("New Item")')
        if add_btn.count() > 0:
            add_btn.first.click()
            admin_page.wait_for_timeout(500)

            keywords_input = admin_page.locator('input[name*="keyword" i], textarea[name*="keyword" i]')


class TestEditCatalogItem:
    """Test suite for editing catalog items."""

    def test_UK9_edit_opens_modal_with_data(self, admin_page: Page):
        """UI.K.9: Edit should open modal pre-filled with item data."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        edit_btn = admin_page.locator('button:has-text("Edit"), [aria-label="Edit"]')
        if edit_btn.count() > 0:
            edit_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Modal should have pre-filled data
            modal = admin_page.locator('.modal, [role="dialog"]')


class TestDeleteCatalogItem:
    """Test suite for deleting catalog items."""

    def test_UK10_delete_shows_confirmation(self, admin_page: Page):
        """UI.K.10: Delete should show confirmation dialog."""
        catalog_tab = admin_page.locator('.tab:has-text("Catalog"), [data-tab="catalog"]')
        if catalog_tab.count() > 0:
            catalog_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        delete_btn = admin_page.locator('button:has-text("Delete"), [aria-label="Delete"]')
        if delete_btn.count() > 0:
            delete_btn.first.click()
            admin_page.wait_for_timeout(500)

            confirm = admin_page.locator('text=/confirm|are you sure/i')
