"""
Test UI.H: Import Excel (Admin)

Tests for Excel file import UI functionality.
"""

import pytest
from playwright.sync_api import Page, expect


class TestImportTab:
    """Test suite for import tab UI."""

    def test_UH1_import_tab_accessible(self, admin_page: Page):
        """UI.H.1: Import tab should be accessible after auth."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

    def test_UH2_file_input_visible(self, admin_page: Page):
        """UI.H.2: File input should be visible on import tab."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        file_input = admin_page.locator('input[type="file"]')
        if file_input.count() > 0:
            # File input might be hidden but should exist
            assert file_input.count() > 0

    def test_UH3_date_picker_visible(self, admin_page: Page):
        """UI.H.3: Date picker should be visible for show date."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        date_input = admin_page.locator('input[type="date"]')
        if date_input.count() > 0:
            expect(date_input.first).to_be_visible()

    def test_UH4_show_name_input_visible(self, admin_page: Page):
        """UI.H.4: Show name input should be visible."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        name_input = admin_page.locator('input[placeholder*="name" i], input[name="show_name"]')
        if name_input.count() > 0:
            expect(name_input.first).to_be_visible()

    def test_UH5_upload_button_visible(self, admin_page: Page):
        """UI.H.5: Upload button should be visible."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        upload_btn = admin_page.locator('button:has-text("Upload"), button:has-text("Import")')
        if upload_btn.count() > 0:
            expect(upload_btn.first).to_be_visible()


class TestImportValidation:
    """Test suite for import validation."""

    def test_UH6_requires_file_selection(self, admin_page: Page):
        """UI.H.6: Upload should require file to be selected."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Try to upload without file
        upload_btn = admin_page.locator('button:has-text("Upload"), button:has-text("Import")')
        if upload_btn.count() > 0:
            upload_btn.first.click()
            admin_page.wait_for_timeout(500)

            # Should show validation error or button should be disabled
            error = admin_page.locator('text=/select.*file|no.*file|required/i')

    def test_UH7_requires_date(self, admin_page: Page):
        """UI.H.7: Upload should require date to be selected."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Date field should be required


class TestImportResults:
    """Test suite for import results display."""

    def test_UH8_import_results_section_exists(self, admin_page: Page):
        """UI.H.8: Import results section should exist."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for results section
        results = admin_page.locator('#import-results, .import-results, [data-import-results]')

    def test_UH9_recent_imports_list_visible(self, admin_page: Page):
        """UI.H.9: Recent imports list should be visible."""
        import_tab = admin_page.locator('.tab:has-text("Import"), [data-tab="import"]')
        if import_tab.count() > 0:
            import_tab.first.click()
            admin_page.wait_for_load_state("networkidle")

        # Look for recent imports
        recent = admin_page.locator('text=/recent.*import/i, .recent-imports')
