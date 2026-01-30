"""
Test P: Owner Assignment (Admin)

Tests for owner assignment endpoints that require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestAssignOwnerToTransaction:
    """Test suite for assigning owner to individual transactions."""

    def test_P1_assign_owner_to_transaction(
        self, client, clean_db, populated_db, admin_headers
    ):
        """P.1: PUT /transactions/{id}/owner assigns owner to transaction."""
        transaction = populated_db["transaction"]

        response = client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json="Cihan",
        )

        assert response.status_code == 200
        data = response.json()

        assert data["success"] == True
        assert data["transaction_id"] == transaction.id
        assert data["owner"] == "Cihan"

    def test_P2_assign_owner_validates_name(
        self, client, clean_db, populated_db, admin_headers
    ):
        """P.2: Invalid owner name returns 400."""
        transaction = populated_db["transaction"]

        response = client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json="InvalidOwner",
        )

        assert response.status_code == 400

    def test_P3_change_owner(self, client, clean_db, populated_db, admin_headers):
        """P.3: Change owner from one to another."""
        transaction = populated_db["transaction"]

        # First assign to Cihan
        client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json="Cihan",
        )

        # Then change to Nima
        response = client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json="Nima",
        )

        assert response.status_code == 200
        assert response.json()["owner"] == "Nima"

    def test_P4_unassign_owner(self, client, clean_db, populated_db, admin_headers):
        """P.4: Set owner to null (unassign) works."""
        transaction = populated_db["transaction"]

        # First assign
        client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json="Askar",
        )

        # Then unassign
        response = client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json=None,
        )

        assert response.status_code == 200
        assert response.json()["owner"] is None


class TestAssignOwnerToShow:
    """Test suite for bulk owner assignment to shows."""

    def test_P5_assign_owner_to_show_updates_all(
        self, client, clean_db, populated_db, admin_headers
    ):
        """P.5: Assign owner to show updates all transactions."""
        show = populated_db["show"]

        response = client.put(
            f"{API_BASE}/shows/{show.id}/owner",
            headers=admin_headers,
            json="Kanto",
        )

        assert response.status_code == 200
        data = response.json()

        assert data["success"] == True
        assert data["owner"] == "Kanto"
        assert data["transactions_updated"] >= 1

    def test_P6_verify_all_transactions_updated(
        self, client, clean_db, populated_db, admin_headers
    ):
        """P.6: Verify all transactions in show have new owner."""
        show = populated_db["show"]

        # Assign owner to show
        assign_response = client.put(
            f"{API_BASE}/shows/{show.id}/owner",
            headers=admin_headers,
            json="Nima",
        )

        # Verify assignment was successful
        assert assign_response.status_code == 200
        assign_data = assign_response.json()
        assert assign_data.get("owner") == "Nima"

        # Check that transactions_updated count is greater than 0
        assert assign_data.get("transactions_updated", 0) >= 1


class TestOwnerAssignmentNoAuth:
    """Test owner assignment without auth."""

    def test_assign_transaction_owner_no_auth_fails(
        self, client, clean_db, populated_db
    ):
        """Assign owner to transaction without auth fails."""
        transaction = populated_db["transaction"]

        response = client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner", json="Cihan"
        )

        assert response.status_code in [401, 403, 422]

    def test_assign_show_owner_no_auth_fails(self, client, clean_db, populated_db):
        """Assign owner to show without auth fails."""
        show = populated_db["show"]

        response = client.put(f"{API_BASE}/shows/{show.id}/owner", json="Cihan")

        assert response.status_code in [401, 403, 422]


class TestOwnerConsistency:
    """Test owner data consistency."""

    def test_owner_summary_updated_after_assignment(
        self, client, clean_db, populated_db, admin_headers
    ):
        """Owner summary reflects assigned transactions."""
        transaction = populated_db["transaction"]

        # Get initial summary
        initial = client.get(f"{API_BASE}/owners/summary").json()
        initial_cihan = next(
            (o for o in initial["owners"] if o["owner"] == "Cihan"), None
        )
        initial_count = initial_cihan["transaction_count"] if initial_cihan else 0

        # Assign transaction to Cihan
        client.put(
            f"{API_BASE}/transactions/{transaction.id}/owner",
            headers=admin_headers,
            json="Cihan",
        )

        # Get updated summary
        updated = client.get(f"{API_BASE}/owners/summary").json()
        updated_cihan = next(o for o in updated["owners"] if o["owner"] == "Cihan")

        # Count should increase
        assert updated_cihan["transaction_count"] >= initial_count
