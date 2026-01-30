"""
Test N: Manage Catalog (Admin)

Tests for catalog management endpoints that require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestAddCatalogItem:
    """Test suite for adding catalog items."""

    def test_N1_add_catalog_item_from_url(self, client, clean_db, admin_headers):
        """N.1: POST /product-catalog/add creates item from URL."""
        payload = {
            "image_url": "https://ik.imagekit.io/homecraft/Item%20Pics/Test%20Product%20Box.jpg?v=1"
        }

        response = client.post(
            f"{API_BASE}/product-catalog/add", headers=admin_headers, json=payload
        )

        assert response.status_code == 200
        data = response.json()

        assert "id" in data
        assert "name" in data
        assert "category" in data

    def test_N2_auto_extracts_name_from_url(self, client, clean_db, admin_headers):
        """N.2: Auto-extracts product name from URL filename."""
        payload = {
            "image_url": "https://ik.imagekit.io/homecraft/Item%20Pics/Elite%20Trainer%20Box.jpg"
        }

        response = client.post(
            f"{API_BASE}/product-catalog/add", headers=admin_headers, json=payload
        )

        assert response.status_code == 200
        data = response.json()

        # Name should be extracted from filename
        assert "Elite Trainer Box" in data["name"]

    def test_N3_auto_categorizes(self, client, clean_db, admin_headers):
        """N.3: Auto-categorizes based on keywords (ETB, UPC, etc.)."""
        payload = {
            "image_url": "https://ik.imagekit.io/homecraft/Item%20Pics/Ultra%20Premium%20Collection.jpg"
        }

        response = client.post(
            f"{API_BASE}/product-catalog/add", headers=admin_headers, json=payload
        )

        assert response.status_code == 200
        data = response.json()

        # Should be categorized as UPC
        assert data["category"] == "UPC"

    def test_N4_duplicate_url_returns_400(
        self, client, clean_db, populated_db, admin_headers
    ):
        """N.4: Duplicate URL detection returns 400 error."""
        catalog_item = populated_db["catalog_item"]

        payload = {"image_url": catalog_item.image_url}

        response = client.post(
            f"{API_BASE}/product-catalog/add", headers=admin_headers, json=payload
        )

        assert response.status_code == 400
        assert "Duplicate" in response.json()["detail"]

    def test_N5_duplicate_name_returns_400(
        self, client, clean_db, populated_db, admin_headers
    ):
        """N.5: Duplicate name detection returns 400 error."""
        catalog_item = populated_db["catalog_item"]

        # Try to add with same name (different URL encoding but same file)
        payload = {
            "image_url": f"https://ik.imagekit.io/homecraft/Item%20Pics/{catalog_item.name.replace(' ', '%20')}.jpg?v=2"
        }

        response = client.post(
            f"{API_BASE}/product-catalog/add", headers=admin_headers, json=payload
        )

        # Should fail due to duplicate name
        assert response.status_code == 400


class TestUpdateCatalogItem:
    """Test suite for updating catalog items."""

    def test_N6_update_keywords(
        self, client, clean_db, populated_db, admin_headers
    ):
        """N.6: PATCH /product-catalog/{id} updates keywords."""
        catalog_item = populated_db["catalog_item"]

        response = client.patch(
            f"{API_BASE}/product-catalog/{catalog_item.id}",
            headers=admin_headers,
            json={"keywords": ["new", "keywords", "list"]},
        )

        assert response.status_code == 200
        data = response.json()

        assert "new" in data["keywords"]

    def test_N7_update_name_and_category(
        self, client, clean_db, populated_db, admin_headers
    ):
        """N.7: PATCH /product-catalog/{id} updates name and category."""
        catalog_item = populated_db["catalog_item"]

        response = client.patch(
            f"{API_BASE}/product-catalog/{catalog_item.id}",
            headers=admin_headers,
            json={"name": "Updated Name", "category": "ETB"},
        )

        assert response.status_code == 200
        data = response.json()

        assert data["name"] == "Updated Name"
        assert data["category"] == "ETB"

    def test_N8_update_rule_type_and_priority(
        self, client, clean_db, populated_db, admin_headers
    ):
        """N.8: PATCH /product-catalog/{id} updates rule_type and priority."""
        catalog_item = populated_db["catalog_item"]

        response = client.patch(
            f"{API_BASE}/product-catalog/{catalog_item.id}",
            headers=admin_headers,
            json={"rule_type": "include_all", "priority": 200},
        )

        assert response.status_code == 200
        data = response.json()

        assert data["priority"] == 200


class TestDeleteCatalogItem:
    """Test suite for deleting catalog items."""

    def test_N9_delete_catalog_item(
        self, client, clean_db, populated_db, admin_headers
    ):
        """N.9: DELETE /product-catalog/{id} removes catalog item."""
        catalog_item = populated_db["catalog_item"]
        item_id = catalog_item.id

        response = client.delete(
            f"{API_BASE}/product-catalog/{item_id}", headers=admin_headers
        )

        assert response.status_code == 204

        # Verify it's deleted - check catalog list
        list_response = client.get(f"{API_BASE}/product-catalog")
        items = list_response.json()["products"]
        item_ids = [i["id"] for i in items]
        assert item_id not in item_ids

    def test_N10_delete_not_found(self, client, clean_db, admin_headers):
        """N.10: DELETE with invalid ID returns 404."""
        response = client.delete(
            f"{API_BASE}/product-catalog/99999", headers=admin_headers
        )

        assert response.status_code == 404


class TestCatalogNoAuth:
    """Test catalog endpoints without auth."""

    def test_add_catalog_no_auth_fails(self, client, clean_db):
        """Add catalog without auth fails."""
        payload = {"image_url": "https://example.com/test.jpg"}

        response = client.post(f"{API_BASE}/product-catalog/add", json=payload)

        assert response.status_code in [401, 403, 422]

    def test_delete_catalog_no_auth_fails(self, client, clean_db, populated_db):
        """Delete catalog without auth fails."""
        catalog_item = populated_db["catalog_item"]

        response = client.delete(f"{API_BASE}/product-catalog/{catalog_item.id}")

        assert response.status_code in [401, 403, 422]
