"""
Test A: View Analytics (Non-Admin)

Tests for analytics endpoints that don't require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestViewAnalytics:
    """Test suite for analytics viewing."""

    def test_A1_analytics_overview_returns_totals(self, client, clean_db, populated_db):
        """A.1: GET /analytics/overview returns totals (gross, net, profit)."""
        response = client.get(f"{API_BASE}/analytics/overview")

        assert response.status_code == 200
        data = response.json()

        # Should have key metrics
        assert "total_gross_sales" in data
        assert "total_net_earnings" in data
        assert "total_profit" in data
        assert "cogs_coverage" in data

    def test_A2_top_products_sorted_by_revenue(self, client, clean_db, populated_db):
        """A.2: GET /analytics/top-products returns sorted by revenue."""
        response = client.get(f"{API_BASE}/analytics/top-products")

        assert response.status_code == 200
        products = response.json()

        assert isinstance(products, list)

        # If we have products, verify they're sorted by revenue DESC
        if len(products) > 1:
            revenues = [p.get("total_revenue", 0) for p in products]
            assert revenues == sorted(revenues, reverse=True)

    def test_A3_top_buyers_sorted_by_spending(self, client, clean_db, populated_db):
        """A.3: GET /analytics/top-buyers returns sorted by spending."""
        response = client.get(f"{API_BASE}/analytics/top-buyers")

        assert response.status_code == 200
        buyers = response.json()

        assert isinstance(buyers, list)

        # If we have buyers, verify they're sorted by total_spent DESC
        if len(buyers) > 1:
            spending = [b.get("total_spent", 0) for b in buyers]
            assert spending == sorted(spending, reverse=True)

    def test_A4_cogs_coverage_stats_displayed(self, client, clean_db, populated_db):
        """A.4: COGS coverage stats displayed correctly."""
        response = client.get(f"{API_BASE}/analytics/overview")

        assert response.status_code == 200
        data = response.json()

        # Should have COGS coverage info
        assert "cogs_coverage" in data
        coverage = data["cogs_coverage"]

        assert "total_transactions" in coverage
        assert "with_cogs" in coverage
        assert "without_cogs" in coverage
        assert "coverage_percent" in coverage

    def test_A5_products_needing_cogs_endpoint(self, client, clean_db, populated_db):
        """A.5: GET /analytics/products-needing-cogs returns list."""
        response = client.get(f"{API_BASE}/analytics/products-needing-cogs")

        assert response.status_code == 200
        products = response.json()

        assert isinstance(products, list)

    def test_A6_decimal_values_properly_formatted(self, client, clean_db, populated_db):
        """A.6: All decimal values can be converted to numbers."""
        response = client.get(f"{API_BASE}/analytics/overview")

        assert response.status_code == 200
        data = response.json()

        # Check that monetary values can be converted to float (API may return as string)
        if data.get("total_gross_sales") is not None:
            assert float(data["total_gross_sales"]) >= 0
        if data.get("total_net_earnings") is not None:
            assert float(data["total_net_earnings"]) >= 0


class TestAnalyticsEmptyDatabase:
    """Test analytics with empty database."""

    def test_analytics_overview_empty_db(self, client, clean_db):
        """Analytics overview works with empty database."""
        response = client.get(f"{API_BASE}/analytics/overview")

        assert response.status_code == 200
        data = response.json()

        # Should return zeros, not errors (values may be string or number)
        total_gross = data.get("total_gross_sales", 0)
        total_net = data.get("total_net_earnings", 0)
        assert (float(total_gross) if total_gross else 0) == 0
        assert (float(total_net) if total_net else 0) == 0

    def test_top_products_empty_db(self, client, clean_db):
        """Top products returns empty list with empty database."""
        response = client.get(f"{API_BASE}/analytics/top-products")

        assert response.status_code == 200
        assert response.json() == []

    def test_top_buyers_empty_db(self, client, clean_db):
        """Top buyers returns empty list with empty database."""
        response = client.get(f"{API_BASE}/analytics/top-buyers")

        assert response.status_code == 200
        assert response.json() == []
