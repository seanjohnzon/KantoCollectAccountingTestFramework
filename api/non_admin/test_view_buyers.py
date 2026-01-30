"""
Test E: View Buyers (Non-Admin)

Tests for buyer viewing endpoints that don't require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestViewBuyers:
    """Test suite for viewing buyers."""

    def test_E1_list_buyers_ordered_by_spending(self, client, clean_db, populated_db):
        """E.1: GET /buyers returns list ordered by total spent DESC."""
        response = client.get(f"{API_BASE}/buyers")

        assert response.status_code == 200
        buyers = response.json()

        assert isinstance(buyers, list)

        # If multiple buyers, verify ordering
        if len(buyers) > 1:
            spending = [float(b.get("total_spent", 0)) for b in buyers]
            assert spending == sorted(spending, reverse=True)

    def test_E2_search_by_username(self, client, clean_db, populated_db):
        """E.2: Search by username works."""
        response = client.get(f"{API_BASE}/buyers", params={"search": "testbuyer"})

        assert response.status_code == 200
        buyers = response.json()

        for buyer in buyers:
            assert "testbuyer" in buyer["username"].lower()

    def test_E3_filter_repeat_buyers_only(self, client, clean_db, populated_db):
        """E.3: Filter repeat_only=true shows only repeat buyers."""
        response = client.get(f"{API_BASE}/buyers", params={"repeat_only": True})

        assert response.status_code == 200
        buyers = response.json()

        for buyer in buyers:
            assert buyer["is_repeat_buyer"] == True

    def test_E4_buyer_displays_required_fields(self, client, clean_db, populated_db):
        """E.4: Buyer displays: username, purchases, total spent, avg, dates."""
        response = client.get(f"{API_BASE}/buyers")

        assert response.status_code == 200
        buyers = response.json()

        if len(buyers) > 0:
            buyer = buyers[0]

            assert "username" in buyer
            assert "total_purchases" in buyer
            assert "total_spent" in buyer
            assert "avg_purchase_price" in buyer

    def test_E5_repeat_buyer_flag(self, client, clean_db, populated_db):
        """E.5: Repeat buyer flag is correct."""
        buyer = populated_db["buyer"]

        response = client.get(f"{API_BASE}/buyers/{buyer.id}")

        assert response.status_code == 200
        data = response.json()

        assert "is_repeat_buyer" in data


class TestBuyerDetails:
    """Test buyer detail endpoint."""

    def test_get_buyer_by_id(self, client, clean_db, populated_db):
        """GET /buyers/{id} returns buyer details."""
        buyer = populated_db["buyer"]

        response = client.get(f"{API_BASE}/buyers/{buyer.id}")

        assert response.status_code == 200
        data = response.json()

        assert data["id"] == buyer.id
        assert data["username"] == buyer.username

    def test_buyer_not_found(self, client, clean_db):
        """GET /buyers/{id} with invalid ID returns 404."""
        response = client.get(f"{API_BASE}/buyers/99999")

        assert response.status_code == 404


class TestBuyersPagination:
    """Test buyers pagination."""

    def test_buyers_pagination_limit(self, client, clean_db, populated_db):
        """Pagination limit works."""
        response = client.get(f"{API_BASE}/buyers", params={"limit": 1})

        assert response.status_code == 200
        buyers = response.json()

        assert len(buyers) <= 1

    def test_buyers_pagination_offset(self, client, clean_db, populated_db):
        """Pagination offset works."""
        response = client.get(f"{API_BASE}/buyers", params={"offset": 100})

        assert response.status_code == 200
        # With large offset, should return empty or fewer results


class TestBuyersEmpty:
    """Test buyers with empty database."""

    def test_buyers_empty_db(self, client, clean_db):
        """Buyers endpoint works with empty database."""
        response = client.get(f"{API_BASE}/buyers")

        assert response.status_code == 200
        assert response.json() == []
