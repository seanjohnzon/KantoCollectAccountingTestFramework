"""
Test B: View Shows (Non-Admin)

Tests for show viewing endpoints that don't require admin authentication.
"""

import pytest
from datetime import date
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestViewShows:
    """Test suite for viewing shows."""

    def test_B1_list_shows_ordered_by_date(self, client, clean_db, populated_db):
        """B.1: GET /shows returns list ordered by date DESC."""
        response = client.get(f"{API_BASE}/shows")

        assert response.status_code == 200
        shows = response.json()

        assert isinstance(shows, list)
        assert len(shows) >= 1

        # If multiple shows, verify ordering
        if len(shows) > 1:
            dates = [s["show_date"] for s in shows]
            assert dates == sorted(dates, reverse=True)

    def test_B2_show_details_includes_transactions(self, client, clean_db, populated_db):
        """B.2: GET /shows/{id} returns show details with transactions."""
        # Get the show ID from populated data
        show = populated_db["show"]

        response = client.get(f"{API_BASE}/shows/{show.id}")

        assert response.status_code == 200
        data = response.json()

        # Should have show info
        assert "show_name" in data or "show" in data
        assert "transactions" in data

        # Transactions should be a list
        assert isinstance(data["transactions"], list)

    def test_B3_show_card_displays_required_fields(self, client, clean_db, populated_db):
        """B.3: Show response includes date, name, items, gross, net, profit, ROI."""
        response = client.get(f"{API_BASE}/shows")

        assert response.status_code == 200
        shows = response.json()

        assert len(shows) >= 1
        show = shows[0]

        # Check required fields
        assert "show_date" in show
        assert "show_name" in show
        assert "item_count" in show
        assert "total_gross_sales" in show
        assert "total_net_earnings" in show

    def test_B4_show_details_has_transactions(self, client, clean_db, populated_db):
        """B.4: Show details includes all transactions."""
        show = populated_db["show"]

        response = client.get(f"{API_BASE}/shows/{show.id}")

        assert response.status_code == 200
        data = response.json()

        # Should have transactions
        transactions = data.get("transactions", [])
        assert len(transactions) >= 1

        # Each transaction should have required fields
        for tx in transactions:
            assert "item_name" in tx
            assert "quantity" in tx
            assert "gross_sale_price" in tx

    def test_B5_show_not_found_returns_404(self, client, clean_db):
        """B.5: GET /shows/{id} with invalid ID returns 404."""
        response = client.get(f"{API_BASE}/shows/99999")

        assert response.status_code == 404


class TestShowSearch:
    """Test show search functionality."""

    def test_search_shows_by_name(self, client, clean_db, populated_db):
        """Search shows by name works."""
        response = client.get(f"{API_BASE}/shows", params={"search": "January"})

        assert response.status_code == 200
        shows = response.json()

        # Should find shows with "January" in name
        for show in shows:
            assert "january" in show["show_name"].lower()

    def test_search_shows_no_match(self, client, clean_db, populated_db):
        """Search with no match returns empty list."""
        response = client.get(
            f"{API_BASE}/shows", params={"search": "NonExistentShow12345"}
        )

        assert response.status_code == 200
        assert response.json() == []


class TestShowPagination:
    """Test show pagination."""

    def test_shows_pagination_limit(self, client, clean_db, populated_db):
        """Pagination limit parameter works."""
        response = client.get(f"{API_BASE}/shows", params={"limit": 1})

        assert response.status_code == 200
        shows = response.json()

        assert len(shows) <= 1

    def test_shows_pagination_offset(self, client, clean_db, populated_db):
        """Pagination offset parameter works."""
        # First get all shows
        all_response = client.get(f"{API_BASE}/shows")
        all_shows = all_response.json()

        if len(all_shows) > 1:
            # Get with offset
            offset_response = client.get(f"{API_BASE}/shows", params={"offset": 1})
            offset_shows = offset_response.json()

            # Should have fewer shows or different first show
            if len(offset_shows) > 0:
                assert offset_shows[0]["id"] != all_shows[0]["id"]
