import datetime
import random
import uuid
from sqlalchemy.orm import Session
from backend.app.core.database import SessionLocal, engine, Base
from backend.app.models.complaint import ComplaintModel
from backend.app.models.banking_data import (
    MockCustomerModel,
    MockAccountModel,
    MockTransactionModel,
    MockAtmLogModel,
    MockCardDisputeModel
)
from orchestration.coordinator import MasterOrchestrator

def seed_database(process_all: bool = True):
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()

    # Clear existing data
    db.query(ComplaintModel).delete()
    db.query(MockCustomerModel).delete()
    db.query(MockAccountModel).delete()
    db.query(MockTransactionModel).delete()
    db.query(MockAtmLogModel).delete()
    db.query(MockCardDisputeModel).delete()
    db.commit()

    # -------------------------------------------------------------
    # 1. PRIMARY DEMO CUSTOMERS & ACCOUNTS
    # -------------------------------------------------------------
    demo_customers = [
        # Case 1: Duplicate Charges
        MockCustomerModel(
            customer_id="CUST-10482",
            full_name="Eleanor Vance",
            email="eleanor.vance@clearview-demo.co.uk",
            phone="+44 7700 900142",
            postcode="SW1A 1AA",
            segment="Personal Premier",
            tenure_years=6,
            is_vulnerable=False,
            vulnerability_notes=None
        ),
        # Case 2: ATM Dispense Failure
        MockCustomerModel(
            customer_id="CUST-10931",
            full_name="Marcus Bennett",
            email="marcus.bennett@clearview-demo.co.uk",
            phone="+44 7700 900253",
            postcode="M1 1AD",
            segment="Personal Standard",
            tenure_years=3,
            is_vulnerable=False,
            vulnerability_notes=None
        ),
        # Case 3: Vulnerable Customer
        MockCustomerModel(
            customer_id="CUST-11409",
            full_name="Margaret Campbell",
            email="m.campbell74@clearview-demo.co.uk",
            phone="+44 7700 900388",
            postcode="B15 2TH",
            segment="Senior Savings / Pensioner",
            tenure_years=14,
            is_vulnerable=True,
            vulnerability_notes="Age 74. Undergoing active chemotherapy treatment at Queen Elizabeth Hospital."
        ),
        # Case 4: High Redress Commercial Loan
        MockCustomerModel(
            customer_id="CUST-12845",
            full_name="David Henderson",
            email="d.henderson@henderson-builders-sme.co.uk",
            phone="+44 7700 900491",
            postcode="LS1 4DY",
            segment="SME Business Banking",
            tenure_years=8,
            is_vulnerable=False,
            vulnerability_notes=None
        ),
        # Case 5: Legal Threat & Day 51 SLA Risk
        MockCustomerModel(
            customer_id="CUST-13920",
            full_name="Julian Sterling",
            email="julian.sterling@sterling-holdings.co.uk",
            phone="+44 7700 900504",
            postcode="EC2A 4NE",
            segment="Private Wealth & Mortgages",
            tenure_years=11,
            is_vulnerable=False,
            vulnerability_notes=None
        )
    ]
    db.add_all(demo_customers)

    # Accounts
    demo_accounts = [
        MockAccountModel(account_number="ACC-5829104", customer_id="CUST-10482", sort_code="20-00-14", account_type="Premier Current Account", current_balance=3450.20, available_balance=3450.20, overdraft_limit=1000.0),
        MockAccountModel(account_number="ACC-6910482", customer_id="CUST-10931", sort_code="20-00-14", account_type="Standard Current Account", current_balance=180.50, available_balance=180.50, overdraft_limit=250.0),
        MockAccountModel(account_number="ACC-7740192", customer_id="CUST-11409", sort_code="20-00-14", account_type="Retirement Pension Account", current_balance=480.00, available_balance=0.00, overdraft_limit=0.0, status="SECURITY_HOLD"),
        MockAccountModel(account_number="ACC-8201491", customer_id="CUST-12845", sort_code="20-00-14", account_type="Commercial Business Checking", current_balance=12400.00, available_balance=12400.00, overdraft_limit=5000.0),
        MockAccountModel(account_number="ACC-9391024", customer_id="CUST-13920", sort_code="20-00-14", account_type="Private Residential Mortgage Account", current_balance=-420000.00, available_balance=0.00, overdraft_limit=0.0)
    ]
    db.add_all(demo_accounts)

    # Transactions for Case 1 (Duplicate Debit)
    tx1 = MockTransactionModel(
        transaction_id="TX-1092841",
        account_number="ACC-5829104",
        timestamp=datetime.datetime(2026, 12, 1, 14, 22, 10),
        amount=120.00,
        merchant_name="Sainsbury's Supermarkets London",
        mcc="5411",
        terminal_id="POS-SNB-04",
        auth_arn="ARN-99201482",
        transaction_type="DEBIT_CARD_PURCHASE",
        is_disputed=False
    )
    tx2 = MockTransactionModel(
        transaction_id="TX-1092842",
        account_number="ACC-5829104",
        timestamp=datetime.datetime(2026, 12, 1, 14, 22, 11),
        amount=120.00,
        merchant_name="Sainsbury's Supermarkets London",
        mcc="5411",
        terminal_id="POS-SNB-04",
        auth_arn="ARN-99201482",  # Duplicate ARN
        transaction_type="DEBIT_CARD_PURCHASE",
        is_disputed=True
    )
    db.add_all([tx1, tx2])

    # ATM Log for Case 2
    atm_log = MockAtmLogModel(
        id="ATM-LOG-001",
        atm_id="ATM-MCR-04",
        timestamp=datetime.datetime(2026, 12, 5, 19, 45, 12),
        event_type="DISPENSE_EXCEPTION",
        cassette_surplus_gbp=250.00,
        error_code="EJ_BILL_JAM_TIMEOUT",
        status="FAULT_RECORDED"
    )
    db.add(atm_log)

    # -------------------------------------------------------------
    # 2. SEED 5 PRIMARY DEMONSTRATION COMPLAINTS
    # -------------------------------------------------------------
    demo_complaints = [
        # Case 1: Duplicate Charges
        ComplaintModel(
            id="CMP-DEMO-001",
            reference_number="CRB-2026-00001",
            customer_id="CUST-10482",
            channel="MOBILE_APP",
            narrative="I checked my current account statement today and was horrified to find two identical charges of £120.00 each for 'Sainsbury's Supermarkets' on 2026-12-01. Only one transaction took place. Please refund the duplicate debit immediately.",
            claimed_detriment=120.00,
            status="NEW",
            created_at=datetime.datetime.utcnow() - datetime.timedelta(hours=2)
        ),
        # Case 2: ATM Dispense Failure
        ComplaintModel(
            id="CMP-DEMO-002",
            reference_number="CRB-2026-00002",
            customer_id="CUST-10931",
            channel="CALL_CENTRE",
            narrative="On Saturday evening I attempted to withdraw £250.00 from the ATM outside your Manchester Deansgate branch (ATM-MCR-04). The machine whirred, displayed a technical fault message, and dispensed zero cash. My mobile banking app shows my balance was debited by £250.00.",
            claimed_detriment=250.00,
            status="NEW",
            created_at=datetime.datetime.utcnow() - datetime.timedelta(hours=5)
        ),
        # Case 3: Vulnerable Customer
        ComplaintModel(
            id="CMP-DEMO-003",
            reference_number="CRB-2026-00003",
            customer_id="CUST-11409",
            channel="BRANCH",
            narrative="I am writing in extreme distress. I am 74 years old and undergoing chemotherapy at Queen Elizabeth Hospital. My monthly pension payment of £480 was blocked due to a security verification I don't understand. I cannot afford my heating or prescription medication this week and I don't know what to do.",
            claimed_detriment=0.00,
            status="NEW",
            created_at=datetime.datetime.utcnow() - datetime.timedelta(hours=1)
        ),
        # Case 4: High Redress (> £150)
        ComplaintModel(
            id="CMP-DEMO-004",
            reference_number="CRB-2026-00004",
            customer_id="CUST-12845",
            channel="EMAIL",
            narrative="Due to a clerical delay on your Commercial Lending team's part, my approved loan drawdown of £45,000 was delayed by 14 days. As a direct result, I incurred £1,450.00 in contractual late penalty charges from my building contractor. I demand full reimbursement of these penalty costs plus our wasted administrative time.",
            claimed_detriment=1450.00,
            status="NEW",
            created_at=datetime.datetime.utcnow() - datetime.timedelta(hours=12)
        ),
        # Case 5: Legal Threat & Day 51 SLA Risk
        ComplaintModel(
            id="CMP-DEMO-005",
            reference_number="CRB-2026-00005",
            customer_id="CUST-13920",
            channel="EMAIL",
            narrative="It has now been 51 days since I filed my initial complaint regarding your unauthorized mortgage rate adjustment. You have ignored my previous three inquiries. If this matter is not resolved within 48 hours and my £850 overpaid interest refunded, my solicitors (Kingsley & Partners LLP) have instructions to commence formal County Court proceedings and submit a formal misconduct report to the Financial Conduct Authority and Financial Ombudsman Service.",
            claimed_detriment=850.00,
            status="NEW",
            created_at=datetime.datetime.utcnow() - datetime.timedelta(days=51)
        )
    ]
    db.add_all(demo_complaints)
    db.commit()

    # -------------------------------------------------------------
    # 3. GENERATE REMAINING 295 SYNTHETIC COMPLAINTS
    # -------------------------------------------------------------
    categories = [
        ("PAYMENTS", "Duplicate Debit / Error", "Current Accounts & Faster Payments", "Payments Operations", ["charged twice", "wrong amount transferred", "faster payment delay", "direct debit failure"]),
        ("CARD_SERVICES", "Card Dispute & Chargeback", "Debit & Credit Cards", "ATM & Card Operations", ["contactless failed", "card blocked", "merchant overcharge", "subscription dispute"]),
        ("ACCOUNTS_FEES", "Overdraft & Maintenance Fee", "Current Accounts", "Retail Accounts Support", ["overdraft fee unfair", "maintenance charge query", "interest rate dispute", "fee waiver request"]),
        ("MORTGAGES_LOANS", "Mortgage & Loan Administration", "Residential Mortgages & Loans", "Mortgages Specialist Unit", ["rate fix delay", "redemption statement error", "loan application delay"]),
        ("DIGITAL_BANKING", "Digital Banking Incident", "Mobile & Online Banking", "Digital Tech Support", ["app crashing on iOS", "biometric login failed", "online statement download error", "2FA SMS delay"]),
        ("SERVICE_STAFF", "Staff Conduct & Branch Experience", "Branch & Customer Service", "Customer Experience Team", ["branch wait time long", "staff unhelpful", "misinformation regarding account terms"])
    ]

    channels = ["MOBILE_APP", "BRANCH", "CALL_CENTRE", "EMAIL", "SOCIAL_MEDIA"]

    random.seed(42)
    for i in range(6, 301):
        cat_info = random.choice(categories)
        cust_id = f"CUST-{10000 + i}"
        ref_no = f"CRB-2026-{i:05d}"
        channel = random.choice(channels)
        trigger = random.choice(cat_info[4])
        
        is_vuln = (random.random() < 0.14)
        has_legal = (random.random() < 0.08)
        
        vuln_text = ""
        if is_vuln:
            vuln_text = " I am currently recovering in hospital and struggle with reading these long statements."

        legal_text = ""
        if has_legal:
            legal_text = " I am seeking advice from my solicitor and will take this to the Financial Ombudsman Service."

        narrative = f"I am writing regarding an issue with my {cat_info[2]}. Specifically, {trigger}. This has caused significant inconvenience.{vuln_text}{legal_text}"
        claimed = round(random.choice([0.0, 35.0, 75.0, 120.0, 250.0, 480.0, 1200.0]), 2)
        days_ago = random.randint(1, 45)

        cmp = ComplaintModel(
            id=f"CMP-SYN-{i:04d}",
            reference_number=ref_no,
            customer_id=cust_id,
            channel=channel,
            narrative=narrative,
            claimed_detriment=claimed,
            status="NEW",
            created_at=datetime.datetime.utcnow() - datetime.timedelta(days=days_ago, hours=random.randint(1, 20))
        )
        db.add(cmp)

        # Create basic mock customer & account
        mock_cust = MockCustomerModel(
            customer_id=cust_id,
            full_name=f"Customer {i}",
            email=f"customer.{i}@clearview-synthetic.co.uk",
            phone=f"+44 7700 9{i:05d}",
            postcode="EC1A 1BB",
            segment="Personal Standard",
            tenure_years=random.randint(1, 15),
            is_vulnerable=is_vuln,
            vulnerability_notes="Vulnerable flag from synthetic generator" if is_vuln else None
        )
        db.add(mock_cust)

        mock_acc = MockAccountModel(
            account_number=f"ACC-{5000000 + i}",
            customer_id=cust_id,
            sort_code="20-00-14",
            account_type=cat_info[2],
            current_balance=round(random.uniform(150.0, 8500.0), 2),
            available_balance=round(random.uniform(100.0, 8000.0), 2),
            overdraft_limit=500.0
        )
        db.add(mock_acc)

    db.commit()
    print(f"Successfully seeded 300 synthetic complaints, customers, and accounts.")

    # Process pipeline for all 300 complaints if requested
    if process_all:
        print("Executing 4-agent pipeline across complaints...")
        orchestrator = MasterOrchestrator()
        all_complaints = db.query(ComplaintModel).all()
        for idx, c in enumerate(all_complaints):
            orchestrator.execute_pipeline(db, c)
            if (idx + 1) % 50 == 0:
                print(f"Processed {idx + 1} of {len(all_complaints)} complaints...")
        print("All complaints processed through 4-agent pipeline.")

    db.close()

if __name__ == "__main__":
    seed_database(process_all=True)
