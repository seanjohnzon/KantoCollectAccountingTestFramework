"""
API test fixtures for WhatNot Sales Tracker.

Uses the TEST database (whatnot_sales_test.db) to avoid affecting production.
"""

import pytest
from decimal import Decimal
from datetime import datetime, date
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.main import app
from app.core.whatnot_test_database import (
    get_whatnot_test_db,
    reset_test_db,
    whatnot_test_engine,
)
from app.core.config import settings
from app.models.whatnot import (
    WhatnotShow,
    SalesTransaction,
    WhatnotProduct,
    WhatnotBuyer,
    COGSMappingRule,
    ProductCatalog,
    MatchType,
    CatalogRuleType,
)


# API base URL for test endpoints
API_BASE = "/api/v1/admin/whatnot-test"


@pytest.fixture(scope="session")
def client():
    """FastAPI test client."""
    return TestClient(app)


@pytest.fixture(scope="function")
def clean_db():
    """Reset test database before each test."""
    reset_test_db()
    yield
    # No cleanup needed - next test will reset


@pytest.fixture(scope="function")
def db_session():
    """Get a database session for direct DB operations in tests."""
    with Session(whatnot_test_engine) as session:
        yield session


@pytest.fixture(scope="function")
def admin_headers():
    """Headers with admin authentication."""
    # Use Bearer token with the simple admin key (supported by OAuth2 scheme)
    return {"Authorization": f"Bearer {settings.admin_key}"}


@pytest.fixture(scope="function")
def sample_show(db_session: Session) -> WhatnotShow:
    """Create a sample show for testing."""
    show = WhatnotShow(
        show_date=date(2025, 1, 15),
        show_name="Test Stream - January 15",
        platform="WhatNot",
        total_gross_sales=Decimal("500.00"),
        total_net_earnings=Decimal("400.00"),
        total_cogs=Decimal("200.00"),
        total_net_profit=Decimal("200.00"),
        item_count=10,
        unique_buyers=5,
        avg_sale_price=Decimal("50.00"),
        excel_filename="test_stream.xlsx",
        imported_at=datetime.utcnow(),
    )
    db_session.add(show)
    db_session.commit()
    db_session.refresh(show)
    return show


@pytest.fixture(scope="function")
def sample_product(db_session: Session) -> WhatnotProduct:
    """Create a sample product for testing."""
    product = WhatnotProduct(
        product_name="Mega Charizard X ex Ultra-Premium Collection",
        normalized_name="mega charizard x ex ultra-premium collection",
        total_quantity_sold=3,
        total_gross_sales=Decimal("450.00"),
        avg_sale_price=Decimal("150.00"),
        times_sold=3,
    )
    db_session.add(product)
    db_session.commit()
    db_session.refresh(product)
    return product


@pytest.fixture(scope="function")
def sample_buyer(db_session: Session) -> WhatnotBuyer:
    """Create a sample buyer for testing."""
    buyer = WhatnotBuyer(
        username="testbuyer123",
        display_name="Test Buyer",
        total_purchases=5,
        total_spent=Decimal("250.00"),
        avg_purchase_price=Decimal("50.00"),
        first_purchase_date=date(2025, 1, 10),
        last_purchase_date=date(2025, 1, 15),
        is_repeat_buyer=True,
    )
    db_session.add(buyer)
    db_session.commit()
    db_session.refresh(buyer)
    return buyer


@pytest.fixture(scope="function")
def sample_transaction(
    db_session: Session,
    sample_show: WhatnotShow,
    sample_product: WhatnotProduct,
    sample_buyer: WhatnotBuyer,
) -> SalesTransaction:
    """Create a sample transaction for testing."""
    transaction = SalesTransaction(
        show_id=sample_show.id,
        product_id=sample_product.id,
        buyer_id=sample_buyer.id,
        transaction_date=datetime(2025, 1, 15, 14, 30),
        sku=None,
        item_name="Mega Charizard X ex Ultra-Premium Collection",
        quantity=1,
        buyer_username="testbuyer123",
        gross_sale_price=Decimal("150.00"),
        discount=Decimal("0.00"),
        whatnot_commission=Decimal("12.00"),
        whatnot_fee=Decimal("3.00"),
        payment_processing_fee=Decimal("5.00"),
        shipping=Decimal("0.00"),
        net_earnings=Decimal("130.00"),
        cogs=Decimal("100.00"),
        net_profit=Decimal("30.00"),
        roi_percent=Decimal("30.00"),
        sale_type="stream",
    )
    db_session.add(transaction)
    db_session.commit()
    db_session.refresh(transaction)
    return transaction


@pytest.fixture(scope="function")
def sample_cogs_rule(db_session: Session) -> COGSMappingRule:
    """Create a sample COGS rule for testing."""
    rule = COGSMappingRule(
        rule_name="UPC Products",
        keywords=["ultra premium", "upc"],
        cogs_amount=Decimal("120.00"),
        match_type=MatchType.CONTAINS,
        priority=100,
        is_active=True,
        category="Sealed Products",
        notes="Ultra Premium Collections",
    )
    db_session.add(rule)
    db_session.commit()
    db_session.refresh(rule)
    return rule


@pytest.fixture(scope="function")
def sample_catalog_item(db_session: Session) -> ProductCatalog:
    """Create a sample catalog item for testing."""
    catalog = ProductCatalog(
        name="Mega Charizard X ex Ultra-Premium Collection",
        category="UPC",
        image_url="https://example.com/upc.jpg",
        image_filename="upc.jpg",
        keywords=["mega charizard", "ultra premium", "upc"],
        include_keywords=["ultra premium", "upc"],
        exclude_keywords=[],
        rule_type=CatalogRuleType.INCLUDE_ANY,
        priority=100,
        sales_count=0,
        total_revenue=Decimal("0"),
    )
    db_session.add(catalog)
    db_session.commit()
    db_session.refresh(catalog)
    return catalog


@pytest.fixture(scope="function")
def populated_db(
    db_session: Session,
    sample_show,
    sample_product,
    sample_buyer,
    sample_transaction,
    sample_cogs_rule,
    sample_catalog_item,
):
    """Populate test database with sample data."""
    # Add a few more transactions for variety
    transactions = []
    for i in range(5):
        t = SalesTransaction(
            show_id=sample_show.id,
            product_id=sample_product.id,
            buyer_id=sample_buyer.id,
            transaction_date=datetime(2025, 1, 15, 14 + i, 0),
            item_name=f"Test Product {i+1}",
            quantity=1,
            buyer_username="testbuyer123",
            gross_sale_price=Decimal("50.00"),
            net_earnings=Decimal("40.00"),
            cogs=Decimal("25.00") if i % 2 == 0 else None,  # Some with COGS, some without
            net_profit=Decimal("15.00") if i % 2 == 0 else None,
            sale_type="stream",
        )
        transactions.append(t)
        db_session.add(t)

    db_session.commit()

    return {
        "show": sample_show,
        "product": sample_product,
        "buyer": sample_buyer,
        "transaction": sample_transaction,
        "cogs_rule": sample_cogs_rule,
        "catalog_item": sample_catalog_item,
        "extra_transactions": transactions,
    }


# Helper functions for tests
def get_auth_headers(admin: bool = False) -> dict:
    """Get authorization headers."""
    if admin:
        return {"Authorization": f"Bearer {settings.admin_key}"}
    return {}
