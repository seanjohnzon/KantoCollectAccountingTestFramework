"""
Test D: View Products (Non-Admin)

Tests for product viewing endpoints that don't require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestViewProducts:
    """Test suite for viewing products."""

    def test_D1_list_products_ordered_by_revenue(self, client, clean_db, populated_db):
        """D.1: GET /products returns list ordered by revenue DESC."""
        response = client.get(f"{API_BASE}/products")

        assert response.status_code == 200
        data = response.json()

        assert "products" in data
        products = data["products"]

        assert isinstance(products, list)

        # If multiple products, verify ordering by total_gross_sales
        if len(products) > 1:
            revenues = [p.get("total_gross_sales", 0) for p in products]
            assert revenues == sorted(revenues, reverse=True)

    def test_D2_pagination_works(self, client, clean_db, populated_db):
        """D.2: Pagination works (limit/offset)."""
        response = client.get(f"{API_BASE}/products", params={"limit": 2, "offset": 0})

        assert response.status_code == 200
        data = response.json()

        assert "products" in data
        assert "total" in data
        assert "limit" in data
        assert "offset" in data

        assert data["limit"] == 2
        assert data["offset"] == 0

    def test_D3_search_by_product_name(self, client, clean_db, populated_db):
        """D.3: Search by product name works."""
        response = client.get(f"{API_BASE}/products", params={"search": "Charizard"})

        assert response.status_code == 200
        data = response.json()

        products = data["products"]
        for product in products:
            assert "charizard" in product["product_name"].lower()

    def test_D4_filter_has_cogs(self, client, clean_db, populated_db):
        """D.4: Filter has_cogs=true shows products with all transactions having COGS > 0."""
        response = client.get(f"{API_BASE}/products", params={"has_cogs": True})

        assert response.status_code == 200
        data = response.json()

        products = data["products"]
        # All returned products should have has_cogs=True
        for product in products:
            assert product.get("has_cogs") == True

    def test_D5_filter_missing_cogs(self, client, clean_db, populated_db):
        """D.5: Filter has_cogs=false shows products with any transaction missing COGS."""
        response = client.get(f"{API_BASE}/products", params={"has_cogs": False})

        assert response.status_code == 200
        data = response.json()

        products = data["products"]
        # All returned products should have has_cogs=False
        for product in products:
            assert product.get("has_cogs") == False

    def test_D6_product_displays_required_fields(self, client, clean_db, populated_db):
        """D.6: Product displays: name, sales count, avg price, total revenue, has_cogs."""
        response = client.get(f"{API_BASE}/products")

        assert response.status_code == 200
        data = response.json()

        if len(data["products"]) > 0:
            product = data["products"][0]

            assert "product_name" in product
            assert "total_quantity_sold" in product or "times_sold" in product
            assert "avg_sale_price" in product
            assert "total_gross_sales" in product
            assert "has_cogs" in product


class TestProductDetails:
    """Test product detail endpoint."""

    def test_get_product_by_id(self, client, clean_db, populated_db):
        """GET /products/{id} returns product details."""
        product = populated_db["product"]

        response = client.get(f"{API_BASE}/products/{product.id}")

        assert response.status_code == 200
        data = response.json()

        assert data["id"] == product.id
        assert "product_name" in data

    def test_product_not_found(self, client, clean_db):
        """GET /products/{id} with invalid ID returns 404."""
        response = client.get(f"{API_BASE}/products/99999")

        assert response.status_code == 404


class TestProductsEmpty:
    """Test products with empty database."""

    def test_products_empty_db(self, client, clean_db):
        """Products endpoint works with empty database."""
        response = client.get(f"{API_BASE}/products")

        assert response.status_code == 200
        data = response.json()

        assert data["products"] == []
        assert data["total"] == 0
