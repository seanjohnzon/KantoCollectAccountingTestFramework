"""
Test F: View Owners (Non-Admin)

Tests for owner viewing endpoints that don't require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestViewOwners:
    """Test suite for viewing owners."""

    def test_F1_owners_summary_returns_all_owners(self, client, clean_db, populated_db):
        """F.1: GET /owners/summary returns all owners + Unassigned with totals."""
        response = client.get(f"{API_BASE}/owners/summary")

        assert response.status_code == 200
        data = response.json()

        assert "owners" in data
        owners = data["owners"]

        # Should have at least Unassigned
        owner_names = [o["owner"] for o in owners]

        # Standard owners should be present
        expected_owners = ["Cihan", "Nima", "Askar", "Kanto", "Unassigned"]
        for expected in expected_owners:
            assert expected in owner_names

    def test_F2_owner_card_displays_required_fields(self, client, clean_db, populated_db):
        """F.2: Owner card displays: count, revenue, earnings, COGS, profit."""
        response = client.get(f"{API_BASE}/owners/summary")

        assert response.status_code == 200
        data = response.json()

        for owner in data["owners"]:
            assert "owner" in owner
            assert "transaction_count" in owner
            assert "total_revenue" in owner
            assert "total_earnings" in owner
            assert "total_cogs" in owner
            assert "total_profit" in owner

    def test_F3_owner_transactions_paginated(self, client, clean_db, populated_db):
        """F.3: GET /owners/{owner}/transactions returns paginated transactions."""
        response = client.get(f"{API_BASE}/owners/Cihan/transactions")

        assert response.status_code == 200
        data = response.json()

        assert "owner" in data
        assert "transactions" in data
        assert "total_count" in data
        assert "limit" in data
        assert "offset" in data

    def test_F4_unassigned_transactions(self, client, clean_db, populated_db):
        """F.4: Unassigned owner returns transactions with owner=None."""
        response = client.get(f"{API_BASE}/owners/Unassigned/transactions")

        assert response.status_code == 200
        data = response.json()

        assert data["owner"] == "Unassigned"
        assert "transactions" in data

    def test_F5_invalid_owner_returns_error(self, client, clean_db):
        """F.5: Invalid owner name returns 400."""
        response = client.get(f"{API_BASE}/owners/InvalidOwner/transactions")

        assert response.status_code == 400


class TestOwnersEmpty:
    """Test owners with empty database."""

    def test_owners_summary_empty_db(self, client, clean_db):
        """Owners summary works with empty database."""
        response = client.get(f"{API_BASE}/owners/summary")

        assert response.status_code == 200
        data = response.json()

        # All owners should have 0 counts
        for owner in data["owners"]:
            assert owner["transaction_count"] == 0

    def test_owner_transactions_empty(self, client, clean_db):
        """Owner transactions endpoint works with no transactions."""
        response = client.get(f"{API_BASE}/owners/Cihan/transactions")

        assert response.status_code == 200
        data = response.json()

        assert data["transactions"] == []
        assert data["total_count"] == 0


class TestOwnersPagination:
    """Test owners pagination."""

    def test_owner_transactions_limit(self, client, clean_db, populated_db):
        """Pagination limit works for owner transactions."""
        response = client.get(
            f"{API_BASE}/owners/Unassigned/transactions", params={"limit": 2}
        )

        assert response.status_code == 200
        data = response.json()

        assert len(data["transactions"]) <= 2

    def test_owner_transactions_offset(self, client, clean_db, populated_db):
        """Pagination offset works for owner transactions."""
        response = client.get(
            f"{API_BASE}/owners/Unassigned/transactions", params={"offset": 1}
        )

        assert response.status_code == 200
        data = response.json()

        assert data["offset"] == 1
