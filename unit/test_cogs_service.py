"""
Unit tests for COGS service edge cases.

These tests verify the COGS matching logic handles edge cases correctly.
"""

import pytest
from decimal import Decimal
from unittest.mock import Mock, MagicMock
from sqlmodel import Session

from app.services.whatnot.cogs_service import (
    normalize_product_name,
    match_cogs_rule,
    apply_cogs_to_transaction,
    test_rule_against_products,
)
from app.models.whatnot import COGSMappingRule, SalesTransaction, MatchType


class TestNormalizeProductName:
    """Test product name normalization edge cases."""

    def test_normal_name(self):
        """Standard product name normalization."""
        result = normalize_product_name("Marshall D. Teach (AA) OP09-093")
        assert result == "marshall d teach aa op09-093"

    def test_none_input(self):
        """Null input should return empty string."""
        result = normalize_product_name(None)
        assert result == ""

    def test_empty_string(self):
        """Empty string should return empty string."""
        result = normalize_product_name("")
        assert result == ""

    def test_whitespace_only(self):
        """Whitespace-only input should return empty string."""
        result = normalize_product_name("   ")
        assert result == ""

    def test_special_characters_removed(self):
        """Special characters (except hyphens) should be removed."""
        result = normalize_product_name("Test! @Product# $%^&*()")
        assert result == "test product"

    def test_preserves_hyphens(self):
        """Hyphens should be preserved."""
        result = normalize_product_name("OP09-093")
        assert result == "op09-093"

    def test_collapses_multiple_spaces(self):
        """Multiple spaces should collapse to single space."""
        result = normalize_product_name("Test    Product    Name")
        assert result == "test product name"

    def test_unicode_characters(self):
        """Unicode characters should be handled gracefully."""
        result = normalize_product_name("Pokémon Card")
        # Accented characters may be stripped by regex
        assert "card" in result


class TestMatchCOGSRuleEdgeCases:
    """Test COGS rule matching edge cases."""

    def test_empty_keywords_array_no_match(self):
        """Rule with empty keywords array should not match anything."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Empty Rule",
            keywords=[],  # Empty array
            cogs_amount=Decimal("10.00"),
            match_type=MatchType.CONTAINS,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        rule_id, cogs = match_cogs_rule(mock_session, "any product name")
        assert rule_id is None
        assert cogs is None

    def test_empty_string_keyword_skipped(self):
        """Keywords that are empty strings should be skipped."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Rule with empty keyword",
            keywords=["", "  ", "valid"],  # Empty strings + valid
            cogs_amount=Decimal("10.00"),
            match_type=MatchType.CONTAINS,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        # Should only match if "valid" is in product name
        rule_id, cogs = match_cogs_rule(mock_session, "some valid product")
        assert rule_id == 1
        assert cogs == Decimal("10.00")

        # Should NOT match product without "valid"
        rule_id, cogs = match_cogs_rule(mock_session, "other product")
        assert rule_id is None
        assert cogs is None

    def test_whitespace_keyword_skipped(self):
        """Keywords that are whitespace-only should be skipped."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Whitespace rule",
            keywords=["   ", "\t", "\n"],  # All whitespace
            cogs_amount=Decimal("10.00"),
            match_type=MatchType.CONTAINS,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        rule_id, cogs = match_cogs_rule(mock_session, "any product")
        assert rule_id is None
        assert cogs is None

    def test_priority_ordering(self):
        """Higher priority rules should match first."""
        mock_session = MagicMock()
        high_priority = COGSMappingRule(
            id=1,
            rule_name="High Priority",
            keywords=["charizard"],
            cogs_amount=Decimal("100.00"),
            match_type=MatchType.CONTAINS,
            priority=100,
            is_active=True,
        )
        low_priority = COGSMappingRule(
            id=2,
            rule_name="Low Priority",
            keywords=["pokemon"],
            cogs_amount=Decimal("10.00"),
            match_type=MatchType.CONTAINS,
            priority=10,
            is_active=True,
        )
        # Return in priority order (high first)
        mock_session.exec.return_value.all.return_value = [high_priority, low_priority]

        # Product matches both rules, should get high priority
        rule_id, cogs = match_cogs_rule(mock_session, "pokemon charizard card")
        assert rule_id == 1
        assert cogs == Decimal("100.00")

    def test_inactive_rules_skipped(self):
        """Inactive rules should not be returned by query."""
        # This is more of an integration test, but validates the query behavior
        mock_session = MagicMock()
        # Query filters for is_active=True, so inactive rules shouldn't be returned
        mock_session.exec.return_value.all.return_value = []

        rule_id, cogs = match_cogs_rule(mock_session, "any product")
        assert rule_id is None
        assert cogs is None

    def test_exact_match_type(self):
        """EXACT match type requires full string match."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Exact Match",
            keywords=["booster pack"],
            cogs_amount=Decimal("5.00"),
            match_type=MatchType.EXACT,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        # Exact match
        rule_id, cogs = match_cogs_rule(mock_session, "booster pack")
        assert rule_id == 1

        # Partial match should NOT work
        rule_id, cogs = match_cogs_rule(mock_session, "booster pack bundle")
        assert rule_id is None

    def test_starts_with_match_type(self):
        """STARTS_WITH match type checks string prefix."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Starts With",
            keywords=["pokemon"],
            cogs_amount=Decimal("5.00"),
            match_type=MatchType.STARTS_WITH,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        # Starts with match
        rule_id, cogs = match_cogs_rule(mock_session, "pokemon charizard card")
        assert rule_id == 1

        # Doesn't start with
        rule_id, cogs = match_cogs_rule(mock_session, "charizard pokemon card")
        assert rule_id is None

    def test_ends_with_match_type(self):
        """ENDS_WITH match type checks string suffix."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Ends With",
            keywords=["card"],
            cogs_amount=Decimal("5.00"),
            match_type=MatchType.ENDS_WITH,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        # Ends with match
        rule_id, cogs = match_cogs_rule(mock_session, "pokemon charizard card")
        assert rule_id == 1

        # Doesn't end with
        rule_id, cogs = match_cogs_rule(mock_session, "card collection")
        assert rule_id is None


class TestApplyCOGSToTransaction:
    """Test COGS application to transactions."""

    def test_basic_cogs_application(self):
        """Basic COGS application with single quantity."""
        transaction = SalesTransaction(
            id=1,
            item_name="Test Product",
            quantity=1,
            net_earnings=Decimal("100.00"),
        )

        apply_cogs_to_transaction(transaction, Decimal("50.00"), rule_id=1)

        assert transaction.cogs == Decimal("50.00")
        assert transaction.net_profit == Decimal("50.00")
        assert transaction.roi_percent == Decimal("100.00")
        assert transaction.matched_cogs_rule_id == 1

    def test_cogs_with_quantity_multiplier(self):
        """COGS should be multiplied by quantity."""
        transaction = SalesTransaction(
            id=1,
            item_name="Test Product",
            quantity=3,
            net_earnings=Decimal("300.00"),
        )

        apply_cogs_to_transaction(transaction, Decimal("50.00"), rule_id=1)

        assert transaction.cogs == Decimal("150.00")  # 50 * 3
        assert transaction.net_profit == Decimal("150.00")  # 300 - 150
        assert transaction.roi_percent == Decimal("100.00")  # 150/150 * 100

    def test_zero_cogs(self):
        """Zero COGS should result in None ROI."""
        transaction = SalesTransaction(
            id=1,
            item_name="Free Item",
            quantity=1,
            net_earnings=Decimal("100.00"),
        )

        apply_cogs_to_transaction(transaction, Decimal("0.00"), rule_id=1)

        assert transaction.cogs == Decimal("0.00")
        assert transaction.net_profit == Decimal("100.00")
        assert transaction.roi_percent is None  # Can't divide by zero

    def test_negative_profit(self):
        """COGS higher than earnings results in negative profit."""
        transaction = SalesTransaction(
            id=1,
            item_name="Loss Item",
            quantity=1,
            net_earnings=Decimal("50.00"),
        )

        apply_cogs_to_transaction(transaction, Decimal("100.00"), rule_id=1)

        assert transaction.cogs == Decimal("100.00")
        assert transaction.net_profit == Decimal("-50.00")
        assert transaction.roi_percent == Decimal("-50.00")

    def test_no_rule_id(self):
        """COGS can be applied without a rule ID (manual entry)."""
        transaction = SalesTransaction(
            id=1,
            item_name="Manual COGS",
            quantity=1,
            net_earnings=Decimal("100.00"),
        )

        apply_cogs_to_transaction(transaction, Decimal("30.00"), rule_id=None)

        assert transaction.cogs == Decimal("30.00")
        assert transaction.matched_cogs_rule_id is None


class TestCOGSDataEdgeCases:
    """Test edge cases in data that could cause COGS issues."""

    def test_special_characters_in_product_name(self):
        """Products with special characters should normalize correctly."""
        names_and_expected = [
            ("Test! Product @#$", "test product"),
            ("(AA) Card", "aa card"),
            ("[Limited Edition]", "limited edition"),
            ("Price: $100", "price 100"),
            ("Sale @ 50% off", "sale 50 off"),
        ]
        for name, expected in names_and_expected:
            result = normalize_product_name(name)
            assert result == expected, f"Failed for {name}"

    def test_very_long_product_name(self):
        """Very long product names should normalize without error."""
        long_name = "A" * 1000
        result = normalize_product_name(long_name)
        assert result == "a" * 1000

    def test_case_insensitive_matching(self):
        """Keyword matching should be case insensitive."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Case Test",
            keywords=["CHARIZARD"],  # Uppercase keyword
            cogs_amount=Decimal("50.00"),
            match_type=MatchType.CONTAINS,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        # Lowercase product name
        rule_id, cogs = match_cogs_rule(mock_session, "charizard card")
        assert rule_id == 1

    def test_multiple_keywords_first_match_wins(self):
        """When multiple keywords could match, first one wins."""
        mock_session = MagicMock()
        rule = COGSMappingRule(
            id=1,
            rule_name="Multi Keyword",
            keywords=["pokemon", "charizard"],  # Both could match
            cogs_amount=Decimal("50.00"),
            match_type=MatchType.CONTAINS,
            priority=100,
            is_active=True,
        )
        mock_session.exec.return_value.all.return_value = [rule]

        # Product matches both keywords
        rule_id, cogs = match_cogs_rule(mock_session, "pokemon charizard")
        assert rule_id == 1  # Should match on first keyword
