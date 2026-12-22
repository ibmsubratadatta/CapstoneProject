import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, Text, JSON
from backend.app.core.database import Base

class MockCustomerModel(Base):
    __tablename__ = "mock_customers"

    customer_id = Column(String, primary_key=True, index=True)
    full_name = Column(String)
    email = Column(String)
    phone = Column(String)
    postcode = Column(String)
    segment = Column(String)  # Premier, Standard, SME, Senior
    tenure_years = Column(Integer)
    is_vulnerable = Column(Boolean, default=False)
    vulnerability_notes = Column(Text, nullable=True)

class MockAccountModel(Base):
    __tablename__ = "mock_accounts"

    account_number = Column(String, primary_key=True, index=True)
    customer_id = Column(String, index=True)
    sort_code = Column(String)
    account_type = Column(String)
    current_balance = Column(Float)
    available_balance = Column(Float)
    overdraft_limit = Column(Float, default=0.0)
    status = Column(String, default="ACTIVE")

class MockTransactionModel(Base):
    __tablename__ = "mock_transactions"

    transaction_id = Column(String, primary_key=True, index=True)
    account_number = Column(String, index=True)
    timestamp = Column(DateTime)
    amount = Column(Float)
    merchant_name = Column(String)
    mcc = Column(String)
    terminal_id = Column(String, nullable=True)
    auth_arn = Column(String, nullable=True)
    transaction_type = Column(String)
    is_disputed = Column(Boolean, default=False)

class MockAtmLogModel(Base):
    __tablename__ = "mock_atm_logs"

    id = Column(String, primary_key=True)
    atm_id = Column(String, index=True)
    timestamp = Column(DateTime)
    event_type = Column(String)
    cassette_surplus_gbp = Column(Float, default=0.0)
    error_code = Column(String, nullable=True)
    status = Column(String)

class MockCardDisputeModel(Base):
    __tablename__ = "mock_card_disputes"

    dispute_id = Column(String, primary_key=True)
    card_last4 = Column(String, index=True)
    claim_reason = Column(String)
    scheme_network = Column(String)
    chargeback_status = Column(String)
    dispute_amount = Column(Float)
