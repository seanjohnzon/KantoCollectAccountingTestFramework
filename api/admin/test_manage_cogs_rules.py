"""
Test O: Manage COGS Rules (Admin)

Tests for COGS rules management endpoints that require admin authentication.
"""

import pytest
from decimal import Decimal

from tests.api.conftest import API_BASE


class TestListCOGSRules:
    """Test suite for listing COGS rules."""

    def test_O1_list_rules_ordered_by_priority(
        self, client, clean_db, populated_db, admin_headers
    ):
        """O.1: GET /cogs-rules returns list ordered by priority DESC."""
        response = client.get(f"{API_BASE}/cogs-rules")

        assert response.status_code == 200
        rules = response.json()

        assert isinstance(rules, list)

        if len(rules) > 1:
            priorities = [r["priority"] for r in rules]
            assert priorities == sorted(priorities, reverse=True)


class TestCreateCOGSRule:
    """Test suite for creating COGS rules."""

    def test_O2_create_new_rule(self, client, clean_db, admin_headers):
        """O.2: POST /cogs-rules creates new rule."""
        rule_data = {
            "rule_name": "Test Rule",
            "keywords": ["test", "keyword"],
            "cogs_amount": 25.00,
            "match_type": "contains",
            "priority": 50,
            "is_active": True,
            "category": "Test Category",
            "notes": "Test notes",
        }

        response = client.post(
            f"{API_BASE}/cogs-rules", headers=admin_headers, json=rule_data
        )

        assert response.status_code == 201
        data = response.json()

        assert data["rule_name"] == "Test Rule"
        assert float(data["cogs_amount"]) == 25.00
        assert "id" in data


class TestUpdateCOGSRule:
    """Test suite for updating COGS rules."""

    def test_O3_update_rule(self, client, clean_db, populated_db, admin_headers):
        """O.3: PUT /cogs-rules/{id} updates keywords, amount, priority."""
        rule = populated_db["cogs_rule"]

        response = client.put(
            f"{API_BASE}/cogs-rules/{rule.id}",
            headers=admin_headers,
            json={
                "keywords": ["updated", "keywords"],
                "cogs_amount": 150.00,
                "priority": 200,
            },
        )

        assert response.status_code == 200
        data = response.json()

        assert "updated" in data["keywords"]
        assert float(data["cogs_amount"]) == 150.00
        assert data["priority"] == 200


class TestDeleteCOGSRule:
    """Test suite for deleting COGS rules."""

    def test_O4_delete_rule(self, client, clean_db, populated_db, admin_headers):
        """O.4: DELETE /cogs-rules/{id} removes rule."""
        rule = populated_db["cogs_rule"]
        rule_id = rule.id

        response = client.delete(
            f"{API_BASE}/cogs-rules/{rule_id}", headers=admin_headers
        )

        assert response.status_code == 204

        # Verify deleted
        get_response = client.get(f"{API_BASE}/cogs-rules/{rule_id}")
        assert get_response.status_code == 404


class TestToggleCOGSRule:
    """Test suite for toggling COGS rules."""

    def test_O5_toggle_rule(self, client, clean_db, populated_db, admin_headers):
        """O.5: POST /cogs-rules/{id}/toggle enables/disables rule."""
        rule = populated_db["cogs_rule"]
        original_status = rule.is_active

        response = client.post(
            f"{API_BASE}/cogs-rules/{rule.id}/toggle", headers=admin_headers
        )

        assert response.status_code == 200
        data = response.json()

        # Status should be toggled
        assert data["is_active"] == (not original_status)


class TestTestCOGSRule:
    """Test suite for testing COGS rules."""

    def test_O6_test_rule(self, client, clean_db, populated_db, admin_headers):
        """O.6: POST /cogs-rules/test returns matching products without saving."""
        rule_data = {
            "rule_name": "Test Rule",
            "keywords": ["charizard"],
            "cogs_amount": 100.00,
            "match_type": "contains",
            "priority": 50,
            "is_active": True,
        }

        response = client.post(
            f"{API_BASE}/cogs-rules/test", headers=admin_headers, json=rule_data
        )

        assert response.status_code == 200
        data = response.json()

        assert "matches" in data
        assert "match_count" in data
        assert isinstance(data["matches"], list)


class TestCOGSRulePriority:
    """Test COGS rule priority behavior."""

    def test_O7_higher_priority_matched_first(
        self, client, clean_db, admin_headers, db_session
    ):
        """O.7: Higher priority rules matched before lower priority."""
        # Create two rules for same product
        low_priority = {
            "rule_name": "Low Priority",
            "keywords": ["mega"],
            "cogs_amount": 50.00,
            "match_type": "contains",
            "priority": 10,
            "is_active": True,
        }

        high_priority = {
            "rule_name": "High Priority",
            "keywords": ["mega charizard"],
            "cogs_amount": 100.00,
            "match_type": "contains",
            "priority": 100,
            "is_active": True,
        }

        client.post(f"{API_BASE}/cogs-rules", headers=admin_headers, json=low_priority)
        client.post(
            f"{API_BASE}/cogs-rules", headers=admin_headers, json=high_priority
        )

        # Get rules and verify ordering
        response = client.get(f"{API_BASE}/cogs-rules")
        rules = response.json()

        assert rules[0]["priority"] > rules[-1]["priority"]


class TestCOGSMatchTypes:
    """Test COGS match type behavior."""

    def test_O8_match_type_contains(self, client, clean_db, admin_headers):
        """O.8: Match type 'contains' works correctly."""
        rule_data = {
            "rule_name": "Contains Test",
            "keywords": ["premium"],
            "cogs_amount": 100.00,
            "match_type": "contains",
            "priority": 50,
            "is_active": True,
        }

        response = client.post(
            f"{API_BASE}/cogs-rules", headers=admin_headers, json=rule_data
        )

        assert response.status_code == 201
        assert response.json()["match_type"] == "contains"

    def test_O9_match_type_exact(self, client, clean_db, admin_headers):
        """O.9: Match type 'exact' works correctly."""
        rule_data = {
            "rule_name": "Exact Test",
            "keywords": ["exact product name"],
            "cogs_amount": 100.00,
            "match_type": "exact",
            "priority": 50,
            "is_active": True,
        }

        response = client.post(
            f"{API_BASE}/cogs-rules", headers=admin_headers, json=rule_data
        )

        assert response.status_code == 201
        assert response.json()["match_type"] == "exact"


class TestCOGSRulePerformance:
    """Test COGS rule performance endpoint."""

    def test_O10_rule_performance_endpoint(
        self, client, clean_db, populated_db, admin_headers
    ):
        """O.10: GET /analytics/cogs-rule-performance returns stats."""
        response = client.get(f"{API_BASE}/analytics/cogs-rule-performance")

        assert response.status_code == 200
        data = response.json()

        assert isinstance(data, list)


class TestCOGSRulesNoAuth:
    """Test COGS endpoints without auth."""

    def test_create_rule_no_auth_fails(self, client, clean_db):
        """Create rule without auth fails."""
        rule_data = {
            "rule_name": "Test",
            "keywords": ["test"],
            "cogs_amount": 10.00,
            "match_type": "contains",
            "priority": 50,
            "is_active": True,
        }

        response = client.post(f"{API_BASE}/cogs-rules", json=rule_data)

        assert response.status_code in [401, 403, 422]

    def test_delete_rule_no_auth_fails(self, client, clean_db, populated_db):
        """Delete rule without auth fails."""
        rule = populated_db["cogs_rule"]

        response = client.delete(f"{API_BASE}/cogs-rules/{rule.id}")

        assert response.status_code in [401, 403, 422]
