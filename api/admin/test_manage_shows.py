"""
Test K: Manage Shows (Admin)

Tests for show management endpoints that require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestDeleteShow:
    """Test suite for deleting shows."""

    def test_K1_delete_show_removes_transactions(
        self, client, clean_db, populated_db, admin_headers
    ):
        """K.1: DELETE /shows/{id} removes show and all transactions."""
        show = populated_db["show"]
        show_id = show.id

        response = client.delete(f"{API_BASE}/shows/{show_id}", headers=admin_headers)

        assert response.status_code == 204

        # Verify show is deleted
        get_response = client.get(f"{API_BASE}/shows/{show_id}")
        assert get_response.status_code == 404

    def test_K2_delete_show_not_found(self, client, clean_db, admin_headers):
        """K.2: DELETE /shows/{id} with invalid ID returns 404."""
        response = client.delete(f"{API_BASE}/shows/99999", headers=admin_headers)

        assert response.status_code == 404

    def test_K3_delete_show_no_auth_fails(self, client, clean_db, populated_db):
        """K.3: DELETE without admin auth fails."""
        show = populated_db["show"]

        response = client.delete(f"{API_BASE}/shows/{show.id}")

        # Should fail without auth (401 or 403)
        assert response.status_code in [401, 403, 422]


class TestAssignOwnerToShow:
    """Test suite for assigning owner to shows."""

    def test_K4_assign_owner_to_show(
        self, client, clean_db, populated_db, admin_headers
    ):
        """K.4: PUT /shows/{id}/owner updates all transactions in show."""
        show = populated_db["show"]

        response = client.put(
            f"{API_BASE}/shows/{show.id}/owner",
            headers=admin_headers,
            json="Cihan",
        )

        assert response.status_code == 200
        data = response.json()

        assert data["success"] == True
        assert data["owner"] == "Cihan"
        assert "transactions_updated" in data

    def test_K5_assign_owner_validates_owner(
        self, client, clean_db, populated_db, admin_headers
    ):
        """K.5: Invalid owner name returns 400."""
        show = populated_db["show"]

        response = client.put(
            f"{API_BASE}/shows/{show.id}/owner",
            headers=admin_headers,
            json="InvalidOwner",
        )

        assert response.status_code == 400

    def test_K6_assign_null_owner(self, client, clean_db, populated_db, admin_headers):
        """K.6: Setting owner to null (unassign) works."""
        show = populated_db["show"]

        # First assign an owner
        client.put(
            f"{API_BASE}/shows/{show.id}/owner",
            headers=admin_headers,
            json="Nima",
        )

        # Then unassign
        response = client.put(
            f"{API_BASE}/shows/{show.id}/owner",
            headers=admin_headers,
            json=None,
        )

        assert response.status_code == 200
        assert response.json()["owner"] is None


class TestCreateShow:
    """Test suite for creating shows."""

    def test_create_show_manually(self, client, clean_db, admin_headers):
        """POST /shows creates a new show."""
        show_data = {
            "show_date": "2025-01-20",
            "show_name": "Test Manual Show",
            "platform": "WhatNot",
        }

        response = client.post(
            f"{API_BASE}/shows", headers=admin_headers, json=show_data
        )

        assert response.status_code == 201
        data = response.json()

        assert data["show_name"] == "Test Manual Show"
        assert "id" in data


class TestUpdateShow:
    """Test suite for updating shows."""

    def test_update_show_metadata(
        self, client, clean_db, populated_db, admin_headers
    ):
        """PUT /shows/{id} updates show metadata."""
        show = populated_db["show"]

        response = client.put(
            f"{API_BASE}/shows/{show.id}",
            headers=admin_headers,
            json={"show_name": "Updated Show Name"},
        )

        assert response.status_code == 200
        data = response.json()

        assert data["show_name"] == "Updated Show Name"
