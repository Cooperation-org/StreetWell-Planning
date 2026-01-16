# StreetWell Books - Complete Data Scheme

**Document Version:** 1.0  
**Date:** 2026-01-12  
**Source:** Consolidated from all planning documents in `actual Planning/` directory

**Quick View mermaid Chart** [Open_Chart](https://www.mermaidchart.com/app/projects/3ee9b78c-c0b4-45bd-9cdb-4253e30cf15e/diagrams/438befff-5adf-435b-9d86-000f227a07c2/share/invite/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkb2N1bWVudElEIjoiNDM4YmVmZmYtNWFkZi00MzViLTlkODYtMDAwZjIyN2EwN2MyIiwiYWNjZXNzIjoiQ29tbWVudCIsImlhdCI6MTc2ODM1OTQ3NH0.qpXD3doi20WFcmvcOKLm770NNTtbokDKj48c9eSoBZk)

---

## Table of Contents

1. [Overview](#overview)
2. [Core Data Models](#core-data-models)
3. [Chart of Accounts](#chart-of-accounts)
4. [Transaction Models](#transaction-models)
5. [Supporting Reference Models](#supporting-reference-models)
6. [Reporting Models](#reporting-models)
7. [Data Relationships](#data-relationships)
8. [Field Specifications](#field-specifications)
9. [Validation Rules](#validation-rules)
10. [Business Rules](#business-rules)

---

## Overview

This document defines the complete data schema for StreetWell Books, a double-entry bookkeeping system designed for cooperative finance management. The system follows GAAP-aligned, accrual-based double-entry accounting principles.

### Key Design Principles

- **Double-Entry Validation**: Every transaction must have balanced debits and credits
- **Decimal Precision**: All currency fields use Decimal type (not float) to prevent rounding errors
- **Accrual-Based**: Records transactions when they occur, not when cash changes hands
- **Chart of Accounts Structure**: Organized by account number ranges (1000-7999)
- **Property-Level & Portfolio-Level**: Supports both property-specific and portfolio-wide views

---

## Core Data Models

### Base Transaction Model

All transactions inherit from this base model, which enforces double-entry bookkeeping rules.

```python
class Transaction:
    # Primary Key
    id: UUID  # Unique identifier for each transaction
    
    # Core Double-Entry Fields (Required)
    transaction_date: date  # Date when transaction occurred
    account_credited: ForeignKey(ChartOfAccount)  # Account receiving credit
    account_debited: ForeignKey(ChartOfAccount)  # Account receiving debit
    transaction_amount: Decimal  # Amount (MUST use Decimal, not float)
    
    # Transaction Metadata
    description: str  # Free-text description
    property: ForeignKey(Property)  # Property associated with transaction
    notes: Optional[str]  # Additional notes
    
    # Audit Fields
    created_at: datetime  # Timestamp when record was created
    updated_at: datetime  # Timestamp when record was last updated
    created_by: ForeignKey(User)  # User who created the transaction
    updated_by: Optional[ForeignKey(User)]  # User who last updated
    
    # Validation Constraint
    # account_debited.amount MUST equal account_credited.amount
```

**Validation Rules:**
- `transaction_amount` must be positive
- `account_debited` and `account_credited` must be different accounts
- `transaction_amount` for debit must equal `transaction_amount` for credit
- Both accounts must exist in Chart of Accounts and be active

---

## Chart of Accounts

### ChartOfAccount Model

```python
class ChartOfAccount:
    # Primary Key
    id: UUID
    
    # Account Identification
    account_number: int  # 1000-7999, unique
    account_description: str  # Human-readable description
    account_category: str  # Asset, Liability, Revenue, Expense
    account_range: str  # "1000-1999", "2000-2999", "4000-4999", "6000-6999", "7000-7999"
    
    # Status
    is_active: bool  # Whether account is currently in use
    
    # Metadata
    created_at: datetime
    updated_at: datetime
```

### Account Number Ranges

| Range | Category | Description |
|-------|----------|-------------|
| 1000-1999 | Assets | Cash, Accounts Receivable, Property Assets, Carrying Costs |
| 2000-2999 | Liabilities | Accounts Payable, Security Deposits, Loan Payables |
| 4000-4999 | Revenue | Rental Income, Fees, Grants, Pass-Through Income |
| 6000-6999 | Operating Expenses | Property Management and Maintenance expenses |
| 7000-7999 | Other Expenses | Administrative Expenses, Loan Interest Expenses |

### Complete Chart of Accounts

#### Assets (1000-1999)

| Account Number | Account Description |
|---------------|---------------------|
| 1010 | Cash/Bank (NCB) 9985 |
| 1020 | Accounts Receivable – Security Deposits |
| 1021 | Cash/Bank (NCB – Security Deposits) 6128 |
| 1260 | Property Assets - Acquisition Costs |
| 1261 | Property Assets - Architect & Engineering Costs (Capitalized) |
| 1262 | Property Assets - Contractor Costs (Capitalized) |
| 1263 | Carrying Costs - Utilities (During Renovation) |
| 1264 | Carrying Costs - Builders Risk Insurance (During Renovation) |
| 1265 | Carrying Costs - Interest (During Renovation) |
| 1266 | Carrying Costs - Taxes (During Renovation) |
| 1267 | Carrying Costs - Fines & Citations (During Renovation) |
| 1268 | Carrying Costs - Miscellaneous (During Renovation) |

#### Liabilities (2000-2999)

**Accounts Payable (2010-2024)**

| Account Number | Account Description |
|---------------|---------------------|
| 2010 | Account Payables - Vendors - General |
| 2011 | Account Payables - Vendors - Architect |
| 2012 | Account Payables - Property Management and Maintenance |
| 2013 | Account Payables - Insurance |
| 2014 | Account Payables - Interest |
| 2015 | Account Payables - Utilities |
| 2016 | Account Payables - Contractor Costs |
| 2017 | Account Payables – Employee Reimbursements |
| 2018 | Account Payables – Education and Training |
| 2019 | Account Payables - Crew Meals |
| 2020 | Account Payables - Property Taxes |
| 2021 | Account Payables - Bank Charges |
| 2022 | Account Payables – Parent Subsidy |
| 2023 | Account Payables - Property Assets Acquisition Costs |
| 2024 | Account Payables – Tenant Refunds |

**Other Liabilities**

| Account Number | Account Description |
|---------------|---------------------|
| 2100 | Security Deposits Held |

**Loan Payables**

| Account Number | Account Description |
|---------------|---------------------|
| 2311 | Loan Payables – Butler Loan |
| 2312 | Loan Payables – Kardia Loan |
| 2401 | Loan Payables – SEED/BRED Loan #11635 |
| 2402 | Loan Payables – SEED/BRED Loan #11037 |
| 2403 | Loan Payables – SEED/BRED Loan #11645 |
| 2404 | Loan Payables – SEED/BRED Loan #11646 |

#### Revenue (4000-4999)

| Account Number | Account Description |
|---------------|---------------------|
| 4000 | Rental Income |
| 4010 | Late Fee Income |
| 4020 | Pet Fee Income |
| 4030 | Pass Through Utility Income |
| 4031 | Security Deposits |
| 4040 | Pass Through Maintenance Income |
| 4050 | Pass Through Court Fee Income |
| 4060 | Pass Through NSF Fee Income |
| 4070 | Tenant Refund Reimbursements (Refunds Received) |
| 4080 | Accounts Receivable - General |
| 4090 | Grant Income – DHCD |
| 4091 | Grant Income – WNADA |
| 4092 | Grant Income – MAHT |
| 4099 | Other Tenant Charges Income |

#### Operating Expenses (6000-6999)

| Account Number | Account Description |
|---------------|---------------------|
| 6011 | Property Management and Maintenance - IT Subscriptions and Services |
| 6020 | Property Management and Maintenance - General |
| 6021 | Property Management and Maintenance - Pest Control |
| 6022 | Property Management and Maintenance - Landlord's Insurance |
| 6023 | Property Management and Maintenance - PM's Wages and Benefits |
| 6024 | Property Management and Maintenance - Permits / Inspection |
| 6025 | Property Management and Maintenance - Property Taxes |
| 6026 | Property Management and Maintenance - Utilities |
| 6027 | Property Management and Maintenance - Registration and Licensing |
| 6028 | Property Management and Maintenance - PM's Mileage, Travel & Parking |
| 6029 | Property Management and Maintenance - Bank Charges Related to Tenant Transactions |
| 6030 | Property Management and Maintenance - Rent Court Expenses |
| 6031 | Property Management and Maintenance - PM's Travel and entertainment |
| 6032 | Property Management and Maintenance – Tenant Refunds |

#### Other Expenses (7000-7999)

**Administrative Expenses**

| Account Number | Account Description |
|---------------|---------------------|
| 7002 | Administrative Expense - business taxes |
| 7003 | Administrative Expense - Office Supplies |
| 7004 | Administrative Expense - Bank Fees - NSF charge |

**Loan Interest Expenses**

| Account Number | Account Description |
|---------------|---------------------|
| 7102 | Loan Interest Expense – Butler Loan |
| 7103 | Loan Interest Expense – Kardia Loan |
| 7201 | Loan Interest Expense – SEED/BRED Loan #11635 |
| 7202 | Loan Interest Expense – SEED/BRED Loan #11037 |
| 7203 | Loan Interest Expense – SEED/BRED Loan #11645 |
| 7204 | Loan Interest Expense – SEED/BRED Loan #11646 |

---

## Transaction Models

### ExpenseTransaction Model

Extends the base `Transaction` model with expense-specific fields.

```python
class ExpenseTransaction(Transaction):
    # Required Fields
    payee: ForeignKey(Payee)  # Required - Who was paid
    expense_type: ForeignKey(ExpenseType)  # Required - Type of expense
    
    # Cost Center Classification
    cost_center: str  # One of:
                      # "Administration, Overhead & Debt Service"
                      # "Property Management & Maintenance"
                      # "Capital Investment: Property Acquisition & Renovation"
    
    # Property Details
    unit_suite_apt: Optional[str]  # Unit, suite, or apartment number
    turnover: Optional[bool]  # Yes/No indicator for turnover expenses
    
    # Billing Period
    billing_period_start: Optional[date]  # Start of billing period
    billing_period_end: Optional[date]  # End of billing period
    
    # Payment Tracking
    amount_due: Optional[Decimal]  # Original amount due
    due_date: Optional[date]  # When payment was due
    date_paid: Optional[date]  # When payment was made
    amount_paid: Optional[Decimal]  # Amount actually paid
    balance_due: Decimal  # Auto-calculated: amount_due - amount_paid (read-only)
    date_payment_cleared: Optional[date]  # When payment cleared bank
    
    # Payment Details
    check_number: Optional[str]  # Check number if paid by check
    
    # Project Tracking
    afs_invoice_number: Optional[str]  # AFS invoice reference
    renovation_project_subtask: Optional[str]  # Renovation project subtask # (####### format)
    date_seed_draw_issued: Optional[date]  # Date seed draw was issued to cover expense
    
    # Employee Reimbursement
    employee_owed_reimbursement: Optional[bool]  # Employee reimbursement flag
    date_rising_reimbursed_employee: Optional[date]  # Date employee was reimbursed
    
    # Payee Account
    payee_account_credited: Optional[str]  # Payee account that was credited (multi-field)
    
    # Bundled Payment
    is_bundled_payment: Optional[bool]  # Part of bundled payment?
    bundled_payment_amount: Optional[Decimal]  # Amount if part of bundled payment
    
    # File Upload
    receipt_upload: Optional[FileField]  # Receipt file upload
    
    # Legacy Field (for migration)
    retiring_rising_account_debited: Optional[ForeignKey(ChartOfAccount)]  # Legacy field
```

**Field Notes:**
- `payee` and `expense_type` are required fields
- `balance_due` is auto-calculated and read-only
- `cost_center` must be one of the three predefined options
- `transaction_amount` should typically equal `amount_paid` when payment is complete
- Bulk edit functionality can populate `transaction_amount` from `amount_paid`

### IncomeTransaction Model

Extends the base `Transaction` model with income-specific fields.

```python
class IncomeTransaction(Transaction):
    # Required Fields
    tenant_or_payor: ForeignKey(Tenant)  # Required - Who paid (tenant or other payor)
    
    # Property Details
    unit_suite_apt: Optional[str]  # Radio buttons: "A", "B", "C", "Common Area", "Other"
    
    # Income Classification
    income_type: Optional[ForeignKey(IncomeType)]  # Type of income
    
    # Statement/Transaction Date
    statement_date: Optional[date]  # Date of statement (may differ from transaction_date)
    
    # Billing Period
    billing_period_start: Optional[date]  # Start of billing period
    billing_period_end: Optional[date]  # End of billing period
    
    # Payment Tracking
    amount_due: Optional[Decimal]  # Original amount due
    due_date: Optional[date]  # When payment was due
    date_paid: Optional[date]  # When payment was received
    amount_paid: Optional[Decimal]  # Amount actually paid
    balance_due: Decimal  # Auto-calculated: amount_due - amount_paid (read-only)
    date_payment_posted: Optional[date]  # Date payment was posted
    
    # Account Information
    rising_account_credited: Optional[ForeignKey(ChartOfAccount)]  # Rising account credited
    
    # Bundled Invoice
    is_bundled_invoice: Optional[bool]  # Part of bundled invoice/payment?
    bundled_invoice_amount: Optional[Decimal]  # Amount if part of bundled invoice
    
    # File Upload
    receipt_statement_upload: Optional[FileField]  # Receipt/statement file upload
    
    # Legacy Field (for migration)
    account_debited_or_loan_number: Optional[ForeignKey(ChartOfAccount)]  # Legacy field
```

**Field Notes:**
- `tenant_or_payor` is required
- `unit_suite_apt` uses radio button selection: A, B, C, Common Area, Other
- `balance_due` is auto-calculated and read-only
- Bundled invoice checkbox includes explanation: "Check this box if tenant or customer paid this payment along with other invoices - for example, if the tenant paid the rent and the water bill together, or the rent and a late charge together."

---

## Supporting Reference Models

### Property Model

```python
class Property:
    id: UUID
    address: str  # Physical address
    rising_asset_id: Optional[str]  # Legacy Rising asset identifier
    is_active: bool  # Whether property is currently active
    created_at: datetime
    updated_at: datetime
```

### Payee Model

```python
class Payee:
    id: UUID
    name: str  # Payee name
    payee_type: str  # "Vendor", "Contractor", "Employee", etc.
    is_active: bool  # Whether payee is currently active
    created_at: datetime
    updated_at: datetime
```

### Tenant Model

```python
class Tenant:
    id: UUID
    name: str  # Tenant name
    property: ForeignKey(Property)  # Property where tenant resides
    is_active: bool  # Whether tenant is currently active
    created_at: datetime
    updated_at: datetime
```

### ExpenseType Model

```python
class ExpenseType:
    id: UUID
    name: str  # Expense type name
    description: Optional[str]  # Description of expense type
    is_active: bool  # Whether expense type is currently active
    created_at: datetime
    updated_at: datetime
```

### IncomeType Model

```python
class IncomeType:
    id: UUID
    name: str  # Income type name
    description: Optional[str]  # Description of income type
    is_active: bool  # Whether income type is currently active
    created_at: datetime
    updated_at: datetime
```

### User Model

```python
class User:
    id: UUID
    username: str  # Unique username
    email: str  # Email address
    full_name: str  # Full name
    role: str  # User role (e.g., "admin", "bookkeeper", "viewer")
    is_active: bool
    created_at: datetime
    updated_at: datetime
```

---

## Reporting Models

### ProfitLossReport Model

```python
class ProfitLossReport:
    id: UUID
    period_start: date  # Start of reporting period
    period_end: date  # End of reporting period
    property_filter: Optional[ForeignKey(Property)]  # Optional property filter
    
    # Calculated Totals
    revenue_total: Decimal  # Sum of 4000-4999 accounts
    operating_expenses_total: Decimal  # Sum of 6000-6999 accounts
    other_expenses_total: Decimal  # Sum of 7000-7999 accounts
    net_income: Decimal  # revenue_total - (operating_expenses_total + other_expenses_total)
    
    # Account Breakdown
    account_details: List[AccountSummary]  # Breakdown by account number
    
    # Metadata
    generated_at: datetime
    generated_by: ForeignKey(User)
```

### BalanceSheetReport Model

```python
class BalanceSheetReport:
    id: UUID
    as_of_date: date  # As-of date for balance sheet
    
    # Calculated Totals
    assets_total: Decimal  # Sum of 1000-1999 accounts
    liabilities_total: Decimal  # Sum of 2000-2999 accounts
    equity: Decimal  # assets_total - liabilities_total
    
    # Account Breakdown
    account_details: List[AccountSummary]  # Breakdown by account number
    
    # Metadata
    generated_at: datetime
    generated_by: ForeignKey(User)
```

### MonthlyAccountView Model

```python
class MonthlyAccountView:
    id: UUID
    account: ForeignKey(ChartOfAccount)  # Account being viewed
    month: int  # Month (1-12)
    year: int  # Year
    
    # Calculated Totals
    expenses_total: Decimal  # Sum of debit transactions for this account in this month
    income_total: Decimal  # Sum of credit transactions for this account in this month
    net_amount: Decimal  # income_total - expenses_total
    
    # Metadata
    calculated_at: datetime
```

### AccountSummary Model

```python
class AccountSummary:
    account_number: int  # Account number from Chart of Accounts
    account_description: str  # Account description
    account_category: str  # Asset, Liability, Revenue, Expense
    balance: Decimal  # Current balance (debits - credits for assets/expenses, credits - debits for liabilities/revenue)
    transactions_count: int  # Number of transactions affecting this account
    period_start: Optional[date]  # Optional period start for filtered views
    period_end: Optional[date]  # Optional period end for filtered views
```

### CashFlowReport Model

```python
class CashFlowReport:
    id: UUID
    period_start: date
    period_end: date
    property_filter: Optional[ForeignKey(Property)]
    
    # Cash Inflows
    cash_inflows_total: Decimal  # Sum of cash receipts
    
    # Cash Outflows
    cash_outflows_total: Decimal  # Sum of cash payments
    
    # Net Cash Flow
    net_cash_flow: Decimal  # cash_inflows_total - cash_outflows_total
    
    # Breakdown
    inflows_by_account: List[AccountSummary]
    outflows_by_account: List[AccountSummary]
    
    # Metadata
    generated_at: datetime
    generated_by: ForeignKey(User)
```

### AccountsPayableReport Model

```python
class AccountsPayableReport:
    id: UUID
    as_of_date: date
    
    # Total A/P
    total_accounts_payable: Decimal  # Sum of all A/P account balances (2010-2024)
    
    # Breakdown
    payables_by_account: List[AccountSummary]  # Breakdown by A/P account
    payables_by_payee: List[PayeeSummary]  # Breakdown by payee
    
    # Metadata
    generated_at: datetime
    generated_by: ForeignKey(User)
```

### AccountsReceivableReport Model

```python
class AccountsReceivableReport:
    id: UUID
    as_of_date: date
    
    # Total A/R
    total_accounts_receivable: Decimal  # Sum of A/R account balances
    
    # Breakdown
    receivables_by_account: List[AccountSummary]  # Breakdown by A/R account
    receivables_by_tenant: List[TenantSummary]  # Breakdown by tenant
    
    # Metadata
    generated_at: datetime
    generated_by: ForeignKey(User)
```

### PayeeSummary Model

```python
class PayeeSummary:
    payee: ForeignKey(Payee)
    total_amount: Decimal  # Total amount owed to/from this payee
    transaction_count: int  # Number of transactions
    oldest_due_date: Optional[date]  # Oldest due date
```

### TenantSummary Model

```python
class TenantSummary:
    tenant: ForeignKey(Tenant)
    total_amount: Decimal  # Total amount owed by this tenant
    transaction_count: int  # Number of transactions
    oldest_due_date: Optional[date]  # Oldest due date
```

---

## Data Relationships

### Entity Relationship Diagram (Textual)

```
ChartOfAccount (1) ──< (Many) Transaction.account_credited
ChartOfAccount (1) ──< (Many) Transaction.account_debited
Property (1) ──< (Many) Transaction
Property (1) ──< (Many) Tenant
Payee (1) ──< (Many) ExpenseTransaction
Tenant (1) ──< (Many) IncomeTransaction
ExpenseType (1) ──< (Many) ExpenseTransaction
IncomeType (1) ──< (Many) IncomeTransaction
User (1) ──< (Many) Transaction.created_by
User (1) ──< (Many) Transaction.updated_by
```

### Relationship Rules

1. **Transaction → ChartOfAccount**: Many-to-One
   - Each transaction has exactly one account credited and one account debited
   - Both accounts must exist and be active

2. **Transaction → Property**: Many-to-One
   - Each transaction is associated with exactly one property
   - Property must exist and be active

3. **ExpenseTransaction → Payee**: Many-to-One
   - Each expense transaction has exactly one payee (required)
   - Payee must exist and be active

4. **ExpenseTransaction → ExpenseType**: Many-to-One
   - Each expense transaction has exactly one expense type (required)
   - Expense type must exist and be active

5. **IncomeTransaction → Tenant**: Many-to-One
   - Each income transaction has exactly one tenant/payor (required)
   - Tenant must exist and be active

6. **Tenant → Property**: Many-to-One
   - Each tenant is associated with exactly one property
   - Property must exist and be active

---

## Field Specifications

### Date Fields

All date fields use the `date` type and are stored in ISO format (YYYY-MM-DD). Display format is `dd-MMM-yyyy` (e.g., "12-Jan-2026").

**Date Fields:**
- `transaction_date`
- `statement_date`
- `billing_period_start`
- `billing_period_end`
- `due_date`
- `date_paid`
- `date_payment_cleared`
- `date_payment_posted`
- `date_seed_draw_issued`
- `date_rising_reimbursed_employee`

### Decimal/Currency Fields

All currency fields use `Decimal` type (NOT `float`) to prevent rounding errors. Precision: 2 decimal places.

**Format:** `#,###,###.##` (e.g., "1,234.56")

**Currency Fields:**
- `transaction_amount`
- `amount_due`
- `amount_paid`
- `balance_due`
- `bundled_payment_amount`
- `bundled_invoice_amount`
- All report totals and balances

### Text Fields

**Short Text (VARCHAR):**
- `description` (typically 255 characters)
- `notes` (typically 500 characters)
- `check_number` (typically 50 characters)
- `afs_invoice_number` (typically 50 characters)
- `unit_suite_apt` (typically 50 characters)
- `payee_account_credited` (typically 100 characters)

**Long Text (TEXT):**
- Extended notes or descriptions (unlimited length)

### Boolean Fields

- `turnover`
- `employee_owed_reimbursement`
- `is_bundled_payment`
- `is_bundled_invoice`
- `is_active` (on all reference models)

### File Upload Fields

- `receipt_upload` (ExpenseTransaction)
- `receipt_statement_upload` (IncomeTransaction)

**Specifications:**
- Supported formats: PDF, JPG, PNG, GIF
- Maximum file size: 10 MB
- Storage: Cloud storage (S3-compatible) with CDN access

### Dropdown/Select Fields

All dropdown fields reference active records from their respective tables:
- `property` → Property (active only)
- `payee` → Payee (active only)
- `tenant_or_payor` → Tenant (active only)
- `expense_type` → ExpenseType (active only)
- `income_type` → IncomeType (active only)
- `account_credited` → ChartOfAccount (active only)
- `account_debited` → ChartOfAccount (active only)

### Radio Button Fields

**Unit/Suite/Apt # (IncomeTransaction):**
- A
- B
- C
- Common Area
- Other

### Cost Center Field

**Cost Center (ExpenseTransaction):**
- "Administration, Overhead & Debt Service"
- "Property Management & Maintenance"
- "Capital Investment: Property Acquisition & Renovation"

---

## Validation Rules

### Double-Entry Validation

1. **Balance Validation**: `account_debited.transaction_amount` MUST equal `account_credited.transaction_amount`
2. **Account Difference**: `account_debited` and `account_credited` must be different accounts
3. **Account Existence**: Both accounts must exist in Chart of Accounts
4. **Account Active**: Both accounts must be active (`is_active = true`)

### Data Type Validation

1. **Transaction Amount**: Must be positive (> 0)
2. **Account Number**: Must be within valid ranges (1000-7999)
3. **Date Format**: All dates must be valid date values
4. **Decimal Precision**: All currency values must use Decimal type with 2 decimal places

### Referential Integrity Validation

1. **Property**: Must exist and be active
2. **Payee** (ExpenseTransaction): Must exist and be active (required)
3. **Tenant** (IncomeTransaction): Must exist and be active (required)
4. **ExpenseType** (ExpenseTransaction): Must exist and be active (required)
5. **IncomeType** (IncomeTransaction): Optional, but if provided must exist and be active
6. **ChartOfAccount**: Both credited and debited accounts must exist and be active

### Business Logic Validation

1. **Balance Due Calculation**: `balance_due = amount_due - amount_paid` (auto-calculated, read-only)
2. **Bundled Payment**: If `is_bundled_payment = true`, `bundled_payment_amount` should be provided
3. **Bundled Invoice**: If `is_bundled_invoice = true`, `bundled_invoice_amount` should be provided
4. **Billing Period**: If `billing_period_start` is provided, `billing_period_end` should be provided (and vice versa)
5. **Payment Dates**: `date_paid` should not be before `due_date` (warning, not error)
6. **Transaction Date**: `transaction_date` should not be in the future (warning, not error)

### Data Import Validation

1. **Required Fields**: All required fields must be present
2. **Account References**: All account references must exist in Chart of Accounts
3. **Property References**: All property references must exist (or be created during import)
4. **Payee References**: All payee references must exist (or be created during import)
5. **Tenant References**: All tenant references must exist (or be created during import)
6. **Date Formats**: All dates must be parseable
7. **Numeric Formats**: All amounts must be parseable as Decimal
8. **Double-Entry Balance**: All imported transactions must balance (debits = credits)

---

## Business Rules

### Accounting Standards

1. **GAAP Compliance**: System must follow Generally Accepted Accounting Principles (GAAP)
2. **Accrual-Based**: System uses accrual-based accounting (records transactions when they occur, not when cash changes hands)
3. **Consistency**: Account naming and formatting must be consistent throughout the system
4. **Terminology**: Standard accounting terminology must be used consistently (e.g., "Accounts Payable" not "Account Payables")

### Double-Entry Rules

1. **Every Transaction**: Every transaction must have exactly one debit entry and one credit entry
2. **Balance Requirement**: The debit amount must equal the credit amount for every transaction
3. **Rejection Rule**: System must reject any transaction where debits do not equal credits
4. **Error Messages**: System must provide clear error messages when validation fails

### Chart of Accounts Rules

1. **Account Number Ranges**: Account numbers must fall within defined ranges:
   - 1000-1999: Assets
   - 2000-2999: Liabilities
   - 4000-4999: Revenue
   - 6000-6999: Operating Expenses
   - 7000-7999: Other Expenses

2. **Account Descriptions**: Account descriptions must be clear and consistent
3. **Account Categories**: Account categories must be properly assigned based on account number ranges

### Data Consistency Rules

1. **Property References**: Property references must be valid and active
2. **Payee References**: Payee references must be valid and active (required for expenses)
3. **Tenant References**: Tenant references must be valid and active (required for income)
4. **Account References**: Account references (debited/credited) must be valid and active accounts from Chart of Accounts

### Reporting Rules

1. **Ledger-First**: All reports must be generated from reconciled ledger data (no derived or ad-hoc math)
2. **P&L Grouping**: P&L reports must group accounts by category and sum by account number ranges
3. **Balance Sheet Equation**: Balance Sheet reports must show Assets = Liabilities + Equity
4. **Monthly Views**: Monthly account views must show expenses (debits) and income (credits) separately

### Migration Rules

1. **Legacy Fields**: System must maintain legacy fields during migration period for backward compatibility:
   - `retiring_rising_account_debited` (ExpenseTransaction)
   - `account_debited_or_loan_number` (IncomeTransaction)

2. **Conversion Support**: System must support conversion from old single-entry cash accounting to new double-entry accrual accounting
3. **Documentation**: System must document all assumptions and corrections made during data migration

### Payroll Allocation Rules

1. **AFS Payroll Markup**: AFS 2025 payroll markup is 15%; to allocate PM wages vs Admin wages, use Zoho timeclock records × 1.15
2. **Future Approach**: Rising will submit payroll to AFS for processing, AFS will send two invoices back (PM payroll and admin), these get entered as AP liabilities

### Future Requirements (TO-DO)

1. **January 2026 Upgrades**: Plan for January 1, 2026 upgrades and changes
2. **Single Transaction Form**: Support switching to one transaction Zoho form (future enhancement)
3. **Rent Credits**: Support correct accounting for rent credits (e.g., 1823 N Pulaski, Feb 10, 2025)
4. **Wage Allocation**: Support allocation of property management wages to asset performance analyses
5. **Delinquency/Vacancy**: Support building delinquency and vacancy expenses into financials
6. **Asset Performance**: Support asset performance analysis types:
   - Net Operating Income (NOI)
   - Cash Flow Before Taxes (CFBT)
7. **Loan Compliance**: Support tracking Seed Loan statements and loan compliance record storing

---

## Indexes and Performance

### Recommended Database Indexes

1. **Transaction Table:**
   - `transaction_date` (for date range queries)
   - `property_id` (for property filtering)
   - `account_credited_id` (for account queries)
   - `account_debited_id` (for account queries)
   - Composite: `(property_id, transaction_date)` (for property-specific date ranges)

2. **ChartOfAccount Table:**
   - `account_number` (unique index)
   - `account_category` (for category filtering)

3. **ExpenseTransaction Table:**
   - `payee_id` (for payee filtering)
   - `expense_type_id` (for expense type filtering)
   - `cost_center` (for cost center filtering)

4. **IncomeTransaction Table:**
   - `tenant_or_payor_id` (for tenant filtering)
   - `income_type_id` (for income type filtering)

### Query Performance Targets

- Dashboard query response time: < 2 seconds for portfolio-wide aggregations
- Transaction filtering: < 100ms for property-level date range queries
- Report generation: < 5 seconds for monthly P&L reports
- First Contentful Paint: < 1.5 seconds for main dashboard

---

## Data Migration Considerations

### Legacy Field Mapping

During migration from Zoho to StreetWell Books, the following legacy fields are maintained:

1. **ExpenseTransaction:**
   - `retiring_rising_account_debited` → Maps to old Rising account system

2. **IncomeTransaction:**
   - `account_debited_or_loan_number` → Maps to old loan number system

### Data Import Mapping

**Zoho CSV Export → StreetWell Books:**

- Zoho "Job ID" → `Property.rising_asset_id` → `Transaction.property`
- Zoho "Payee" → `Payee.name` → `ExpenseTransaction.payee`
- Zoho "Tenant" → `Tenant.name` → `IncomeTransaction.tenant_or_payor`
- Zoho "Account" → `ChartOfAccount.account_number`
- Zoho "Amount" → `Transaction.transaction_amount` (as Decimal)
- Zoho "Date" → `Transaction.transaction_date` (parsed to date)

### Reconciliation Requirements

1. **Total Reconciliation**: Imported totals must match source Zoho totals exactly
2. **Account Reconciliation**: Each account balance must reconcile at property level
3. **Portfolio Reconciliation**: All accounts must reconcile at portfolio level
4. **Trial Balance**: Total debits must equal total credits after import

---

## Security and Access Control

### User Roles

1. **Admin**: Full access to all data, can modify transactions, manage accounts
2. **Bookkeeper**: Can create and edit transactions, view all reports
3. **Viewer**: Read-only access to dashboards and reports
4. **Auditor**: Read-only access with audit trail visibility

### Access Control Rules

1. **Stage 1 (Read-Only)**: All non-admin users have read-only access
2. **Stage 2 (Operational)**: Role-based write access with approval workflows
3. **Transaction Modification**: Only authorized users can modify transactions
4. **Account Management**: Only admins can modify Chart of Accounts
5. **Report Generation**: All authenticated users can generate reports

### Audit Trail

All transactions maintain:
- `created_at`: Timestamp of creation
- `created_by`: User who created
- `updated_at`: Timestamp of last update
- `updated_by`: User who last updated

---

## Appendix: Field Reference Quick Guide

### ExpenseTransaction Required Fields
- `property`
- `payee`
- `expense_type`
- `transaction_date`
- `account_credited`
- `account_debited`
- `transaction_amount`

### IncomeTransaction Required Fields
- `property`
- `tenant_or_payor`
- `transaction_date`
- `account_credited`
- `account_debited`
- `transaction_amount`

### Auto-Calculated Fields (Read-Only)
- `balance_due` (ExpenseTransaction, IncomeTransaction)

### Legacy Fields (Migration Period)
- `retiring_rising_account_debited` (ExpenseTransaction)
- `account_debited_or_loan_number` (IncomeTransaction)

---

**Document End**

This data scheme document represents the complete data structure for StreetWell Books. All models, fields, relationships, and business rules are defined to support GAAP-aligned, double-entry bookkeeping for cooperative finance management.
