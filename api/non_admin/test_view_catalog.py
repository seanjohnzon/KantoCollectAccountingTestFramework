"""
Test G: View Master Catalog (Non-Admin)

Tests for catalog viewing endpoints that don't require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestViewCatalog:
    """Test suite for viewing master catalog."""

    def test_G1_catalog_returns_items_with_stats(self, client, clean_db, populated_db):
        """G.1: GET /product-catalog returns catalog items with sales/revenue."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        assert "products" in data
        assert "totalProducts" in data

    def test_G2_catalog_item_displays_required_fields(
        self, client, clean_db, populated_db
    ):
        """G.2: Catalog item displays: image, name, category, sales, revenue."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        if len(data["products"]) > 0:
            item = data["products"][0]

            assert "id" in item
            assert "name" in item
            assert "category" in item
            assert "imageUrl" in item
            assert "sales" in item
            assert "revenue" in item

    def test_G3_catalog_items_ordered_by_priority(self, client, clean_db, populated_db):
        """G.3: Catalog items ordered by priority DESC."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        products = data["products"]

        if len(products) > 1:
            priorities = [p.get("priority", 0) for p in products]
            assert priorities == sorted(priorities, reverse=True)

    def test_G4_catalog_item_has_rule_info(self, client, clean_db, populated_db):
        """G.4: Catalog item includes rule type and keywords."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        if len(data["products"]) > 0:
            item = data["products"][0]

            # Should have rule-related fields
            assert "ruleType" in item or "rule_type" in item
            assert "includeKeywords" in item or "keywords" in item


class TestCatalogMatching:
    """Test catalog matching functionality."""

    def test_catalog_sales_count_calculated(self, client, clean_db, populated_db):
        """Sales count is calculated based on matched transactions."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        # At least one item should have sales count (from sample data)
        if len(data["products"]) > 0:
            # Sales count should be a number
            for item in data["products"]:
                assert isinstance(item["sales"], int)
                assert item["sales"] >= 0

    def test_catalog_revenue_calculated(self, client, clean_db, populated_db):
        """Revenue is calculated based on matched transactions."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        if len(data["products"]) > 0:
            for item in data["products"]:
                assert isinstance(item["revenue"], (int, float))
                assert item["revenue"] >= 0


class TestCatalogEmpty:
    """Test catalog with empty database."""

    def test_catalog_empty_db(self, client, clean_db):
        """Catalog endpoint works with empty database."""
        response = client.get(f"{API_BASE}/product-catalog")

        assert response.status_code == 200
        data = response.json()

        assert data["products"] == []
        assert data["totalProducts"] == 0


class TestMappingStatus:
    """Test mapping status endpoint."""

    def test_mapping_status_returns_counts(self, client, clean_db, populated_db):
        """GET /analytics/mapping-status returns mapping counts."""
        response = client.get(f"{API_BASE}/analytics/mapping-status")

        assert response.status_code == 200
        data = response.json()

        assert "total_transactions" in data
        assert "mapped" in data
        assert "unmapped" in data
        assert "mapping_percentage" in data

    def test_mapping_status_percentage_valid(self, client, clean_db, populated_db):
        """Mapping percentage is between 0 and 100."""
        response = client.get(f"{API_BASE}/analytics/mapping-status")

        assert response.status_code == 200
        data = response.json()

        percentage = data["mapping_percentage"]
        assert 0 <= percentage <= 100

    def test_mapping_status_empty_db(self, client, clean_db):
        """Mapping status works with empty database."""
        response = client.get(f"{API_BASE}/analytics/mapping-status")

        assert response.status_code == 200
        data = response.json()

        assert data["total_transactions"] == 0
        assert data["mapped"] == 0
        assert data["unmapped"] == 0
