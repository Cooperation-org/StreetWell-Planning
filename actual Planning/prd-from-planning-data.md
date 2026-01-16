---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
inputDocuments:
  - actual Planning/2025 Rising P&L_ Balance Sheet  - Chart of Accounts.md
  - actual Planning/Double Entry Bookkeeping Manual.md
  - actual Planning/old SOW.md
  - actual Planning/rising-beta#Report-All_Rising_Debits.md
  - actual Planning/rising-beta#Report-Rising_Income_Credits_Report.md
  - actual Planning/all-transactions-sheet in 2025 Rising P&L.txt
  - actual Planning/rising-beta#Report-All_Rising_Debits.txt
  - actual Planning/rising-beta#Report-Income_Report_for_P_L_s.txt
  - actual Planning/rising-beta#Report-Rising_Income_Credits_Report.txt
workflowType: 'prd-from-planning-data'
lastStep: 10
---

# Product Requirements Document - StreetWell Books (from Planning Data)

**Author:** Generated from Actual Planning Data  
**Date:** 2026-01-12  
**Source:** All documents in `actual Planning/` directory

## Executive Summary

**StreetWell Books** is a double-entry bookkeeping system designed to replace Rising LLC's fragmented Zoho-based financial ecosystem. Based on the Statement of Work (SOW), this system will serve as the foundational "source of truth" for investor-grade financial reporting, transitioning from single-entry cash accounting to GAAP-compliant accrual-based double-entry bookkeeping.

The system is built on a formal double-entry general ledger with a chart of accounts-based structure, ensuring every transaction is recorded with balanced debits and credits. The implementation is phased into two stages: **Stage 1** (Read-Only Financial System) for data consolidation and reconciliation, and **Stage 2** (Source of Truth / Operational System) for live transaction entry and operational use.

### What Makes This Special

Unlike rigid accounting platforms (e.g., QuickBooks), StreetWell Books allows the cooperative to "rule its own logic" while maintaining GAAP compliance. The system treats worker and community equity as first-class citizens alongside traditional capital investment, integrating complex governance models directly into the financial core.

## Project Classification

**Technical Type:** Web Application (Django/React or Next.js)  
**Domain:** Fintech / Real Estate / Cooperative Finance  
**Complexity:** High  
**Project Context:** Brownfield - Replacing/Extending existing Zoho data ecosystem  
**Accounting Standard:** GAAP-aligned, accrual-based double-entry bookkeeping

## Success Criteria

### User Success

*   **Speed to Truth:** Users must be able to filter and view financial data (e.g., "Total Capital Investment" across portfolio) in under 60 seconds during presentations.
*   **Operational Alignment:** Construction operations team should see project milestones that reconcile 100% with financial office's budget tracking, eliminating "spreadsheet drift."
*   **Confidence Score:** High user confidence that the system handles double-entry logic more accurately than legacy manual spreadsheets.

### Business Success

*   **Investor Validation:** Successful use of the system in a due-diligence environment to secure/advance capital raises.
*   **Legacy Replacement:** Proving technical feasibility to eventually sunset Zoho Creator as the primary financial database.
*   **Data Reconciliation:** 100% reconciliation accuracy between source Zoho CSV exports and the new system.

### Technical Success

*   **Data Integrity:** 100% reconciliation accuracy between source Zoho CSV exports and the new database.
*   **System Performance:** Dashboard query response time < 2 seconds for portfolio-wide aggregations.
*   **Calculation Precision:** Zero rounding errors in financial calculations; implementation of Decimal-based math (not floats) for all currency fields.
*   **Double-Entry Validation:** All transactions must balance (debits = credits) with automatic validation.

### Measurable Outcomes

*   **Ingestion Rate:** 100% of historical financial data successfully imported and reconciled.
*   **Feature Completeness:** Delivery of core dashboards (P&L, Balance Sheet, Cash Flow, Monthly Account Views) within defined timeline.
*   **Chart of Accounts:** Complete implementation of all account numbers (1000-7999) with proper categorization.

## Product Scope

### Stage 1 — Read-Only Financial System

**Objective:** Create a clear, reconciled, read-only view of StreetWell's financial reality by consolidating all existing data into a structured ledger without changing current operational workflows.

**Key Capabilities:**
*   Data Import & Validation from Zoho exports and spreadsheets
*   Double-Entry Ledger Reconstruction with proper Chart of Accounts
*   Read-Only Financial Dashboards (Portfolio summary, Budget vs. actual, Cash flow, Property drill-downs)
*   Cooperative Equity Tracking (read-only)
*   Controls, Auditability & Access (read-only for non-administrative users)

### Stage 2 — Source of Truth / Operational System

**Objective:** Transition StreetWell Books from a read-only reference system into the official system of record used by the team for all new financial activity.

**Key Capabilities:**
*   Enable Operational Use with controlled write access and role-based permissions
*   Live Transaction Entry with double-entry validation
*   Ongoing Reporting & Controls with real-time dashboards
*   Equity & Ownership Management with ongoing contribution tracking

### Growth Features (Post-Stage 2)

*   Bi-directional Sync with Zoho or other systems
*   Automated Bank Feeds (Plaid or similar)
*   Field Mobile App for on-site updates
*   Multi-tenant SaaS architecture for other cooperatives

## User Journeys

**Journey 1: Financial Manager's Investor Presentation**
A financial manager is on a call with investors. They ask, "What is your total capital investment—including purchase price, hard costs, and carrying costs—across the entire portfolio?" The manager opens the StreetWell Books dashboard, filters for "Portfolio Wide" performance, and the system instantly aggregates the data, displaying the total. The manager shares the screen, and investors are impressed by the data clarity and systems discipline.

**Journey 2: Bookkeeper's Transaction Entry**
A bookkeeper needs to enter a rent payment. They open the income transaction form, select the property and tenant, enter the amount, and then use the double-entry section at the bottom of the form to select the debit account (Cash/Bank 1010) and credit account (Rental Income 4000). The system validates that debits equal credits, and the transaction is saved. The bookkeeper feels confident because the system automatically ensures accounting accuracy.

**Journey 3: Monthly Account Review**
A finance manager needs to review monthly expenses and income for each account. They navigate to the monthly account view, select a specific month, and see all account expenses and income broken down by account number. They can filter by property to see property-specific transactions. The view matches the visualization shown in `actual Planning/image2.png`, providing clear monthly financial insights.

**Journey 4: Data Import and Reconciliation**
An administrator needs to import the latest Zoho CSV exports. They run the import script, which validates the data against the double-entry schema. The script catches missing account references and generates a detailed error log. The administrator fixes the mapping, re-runs the script, and the system reconciles all totals against source records. The administrator confirms that imported totals match source data.

## Functional Requirements

### Chart of Accounts Management

**Source:** `actual Planning/2025 Rising P&L_ Balance Sheet  - Chart of Accounts.md`

*   **FR1:** System must support Chart of Accounts with account numbers organized in the following ranges:
    *   1000-1999: Assets
    *   2000-2999: Liabilities
    *   4000-4999: Revenue
    *   6000-6999: Operating Expenses
    *   7000-7999: Other Expenses

*   **FR2:** System must include all account numbers from the Chart of Accounts document:
    *   **Assets (1000-1999):** 1010, 1020, 1021, 1260, 1261, 1262, 1263, 1264, 1265, 1266, 1267, 1268
    *   **Liabilities (2000-2999):** 2010-2024 (Accounts Payable), 2100 (Security Deposits Held), 2311-2312 (Butler/Kardia Loans), 2401-2404 (SEED/BRED Loans)
    *   **Revenue (4000-4999):** 4000-4099 (Rental Income, Late Fees, Pet Fees, Pass Through Income, Grant Income, etc.)
    *   **Operating Expenses (6000-6999):** 6011, 6020-6032 (Property Management and Maintenance)
    *   **Other Expenses (7000-7999):** 7002-7004 (Administrative Expenses), 7102-7103, 7201-7204 (Loan Interest Expenses)

*   **FR3:** System must organize accounts by category (Asset, Liability, Revenue, Expense) with account number and description.

*   **FR4:** System must support monthly account expense/income views, showing each account's expenses and income for each month in the year (as referenced in Chart of Accounts doc line 134 and `actual Planning/image2.png`).

*   **FR5:** System must provide dropdown selection of accounts from Chart of Accounts for all transaction entry forms.

### Transaction Entry - Expenses

**Source:** `actual Planning/rising-beta#Report-All_Rising_Debits.md`, `actual Planning/rising-beta#Report-All_Rising_Debits.txt`

*   **FR6:** System must support expense transaction entry with the following required fields:
    *   Property (dropdown with all properties)
    *   Payee (dropdown with all payees, required)
    *   Expense Type (dropdown with expense types, required)
    *   Transaction Date (calendar date picker, dd-MMM-yyyy format)
    *   Account Credited (dropdown with all accounts from COA)
    *   Account Debited (dropdown with all accounts from COA)
    *   Transaction Amount (number input, formatted as #,###,###.##, must use Decimal type)

*   **FR7:** System must support the following optional fields for expense transactions:
    *   Unit/Suite/Apt# (text field)
    *   Turnover? (Yes/No indicator)
    *   Billing Period Start Date (calendar, dd-MMM-yyyy)
    *   Billing Period End Date (calendar, dd-MMM-yyyy)
    *   Payee Account (Account Credited) (multi-field)
    *   Description (text field)
    *   Notes (text field)
    *   Amount Due (number, formatted as #,###,###.##)
    *   Due Date (calendar, dd-MMM-yyyy)
    *   Date Paid (calendar, dd-MMM-yyyy)
    *   Amount Paid (number, formatted as #,###,###.##)
    *   Balance Due (auto-calculated, read-only)
    *   Date Payment Cleared (calendar, dd-MMM-yyyy)
    *   Check # (text field)
    *   AFS Invoice # (text field)
    *   Renovation Project SubTask # (number field, ####### format)
    *   Date Seed Draw Issued to Cover This Expense (calendar, dd-MMM-yyyy)
    *   Employee Owed Reimbursement (indicator)
    *   Date Rising Reimbursed Employee (calendar)
    *   Upload Receipt (drag and drop or file input)

*   **FR8:** System must support Cost Center classification with the following options:
    *   Administration, Overhead & Debt Service
    *   Property Management & Maintenance
    *   Capital Investment: Property Acquisition & Renovation

*   **FR9:** System must support bundled payment handling:
    *   Part of Bundled Payment? (checkbox)
    *   Bundled Payment Amount (number field)

*   **FR10:** System must support bulk edit functionality that populates Transaction Amount from Amount Paid when both "Trigger Bulk Edit" and "Execute Bulk Edit" are used.

*   **FR11:** System must validate double-entry balance: Transaction Amount for Account Debited must equal Transaction Amount for Account Credited.

*   **FR12:** System must maintain legacy field "(Retiring) Rising Account Debited" for backward compatibility during migration.

### Transaction Entry - Income

**Source:** `actual Planning/rising-beta#Report-Rising_Income_Credits_Report.md`, `actual Planning/rising-beta#Report-Rising_Income_Credits_Report.txt`, `actual Planning/rising-beta#Report-Income_Report_for_P_L_s.txt`

*   **FR13:** System must support income transaction entry with the following required fields:
    *   Property (dropdown with all properties)
    *   Tenant (Or Other Payor) (dropdown with all tenants, required)
    *   Statement/Transaction Date (calendar date picker)
    *   Account Credited (dropdown with all accounts from COA)
    *   Account Debited (dropdown with all accounts from COA)
    *   Transaction Amount (number input, must use Decimal type)

*   **FR14:** System must support the following optional fields for income transactions:
    *   Unit/Suite/Apt # (radio buttons: A, B, C, Common Area, Other)
    *   Income Type (dropdown with predefined options)
    *   Description (text field)
    *   Notes (text field)
    *   Billing Period Start Date (calendar)
    *   Billing Period End Date (calendar)
    *   Amount Due (number input)
    *   Due Date (calendar)
    *   Amount Paid (number input)
    *   Date Paid (calendar)
    *   Balance Due (auto-calculated, read-only)
    *   Date Payment Posted (calendar)
    *   Rising Account Credited (dropdown with all accounts)
    *   Upload Receipt/Statement Here (drag and drop or file input)

*   **FR15:** System must support bundled invoice/payment handling:
    *   Part of Bundled Invoice/Payment? (checkbox with explanation text)
    *   Bundled Invoice Amount (number field)

*   **FR16:** System must validate double-entry balance: Transaction Amount for Account Credited must equal Transaction Amount for Account Debited.

*   **FR17:** System must maintain legacy field "Account Debited (Or Loan Number)" for backward compatibility during migration.

### Double-Entry Bookkeeping Core

**Source:** `actual Planning/old SOW.md` (Section on Transaction Entry, Section 2: Accounting System)

*   **FR18:** System must enforce double-entry bookkeeping rules: every transaction must have balanced debits and credits (debit amount = credit amount).

*   **FR19:** System must use accrual-based accounting (records when transaction occurs, not when cash changes hands).

*   **FR20:** System must support a single canonical transaction interface where a bookkeeper enters:
    *   Transaction Date
    *   Account Credited
    *   Account Debited
    *   Transaction Amount
    *   Transaction Description (free-text)
    *   Income / Expense Type (lookup field)
    *   Check Number or Reference ID (optional)
    *   Receipt Upload (optional)
    *   Payment bundling and/or transaction splitting (as needed)

*   **FR21:** System must automatically validate that debits equal credits before allowing transaction save.

*   **FR22:** System must support property-level and portfolio-level sub-ledgers.

*   **FR23:** System must ensure all accounts reconcile at both property level and portfolio level.

### Reporting Requirements

**Source:** `actual Planning/old SOW.md` (Section 3.3), `actual Planning/2025 Rising P&L_ Balance Sheet  - Chart of Accounts.md` (line 134), `actual Planning/all-transactions-sheet in 2025 Rising P&L.txt`, `actual Planning/image.png`, `actual Planning/image2.png`

*   **FR24:** System must generate Profit & Loss (P&L) Statements with:
    *   Revenue section (4000-4999 accounts)
    *   Operating Expenses section (6000-6999 accounts)
    *   Other Expenses section (7000-7999 accounts)
    *   Net Income calculation (Revenue - Expenses)
    *   Support for monthly, quarterly, and yearly time periods
    *   Property-level and portfolio-level views

*   **FR25:** System must generate Balance Sheets with:
    *   Assets section (1000-1999 accounts)
    *   Liabilities section (2000-2999 accounts)
    *   Equity calculation (Assets - Liabilities)
    *   As-of-date reporting
    *   Property-level and portfolio-level views

*   **FR26:** System must support monthly account expense/income views showing each account's expenses and income for each month in the year (as shown in `actual Planning/image2.png`).

*   **FR27:** System must support property-level filtering, allowing users to filter transactions and reports by specific property (as referenced in `actual Planning/image.png` and `all-transactions-sheet in 2025 Rising P&L.txt`).

*   **FR28:** System must support portfolio-level aggregation, allowing users to view aggregated financial data across all properties.

*   **FR29:** System must generate Budget vs. Actual reporting derived from the ledger (not Excel-based).

*   **FR30:** System must generate Cash Flow reports showing incoming vs. outgoing funds over a selected date range.

*   **FR31:** System must generate Accounts Payable (A/P) reports.

*   **FR32:** System must generate Accounts Receivable (A/R) reports.

*   **FR33:** System must generate Balance Sheet Inflows and Outflows reports.

*   **FR34:** System must support custom reporting capability, enabling finance managers to generate custom reports or dashboards using underlying transaction and account data without modifying source records.

*   **FR35:** System must generate all reports from reconciled ledger data (no derived or ad-hoc math).

*   **FR36:** System must support transaction filtering by:
    *   Property
    *   Account (income and expenses)
    *   Date range
    *   Expense Type
    *   Income Type
    *   Cost Center

### Data Import & Export

**Source:** `actual Planning/old SOW.md` (Section 3.1: Data Import & Validation)

*   **FR37:** System must import historical financial and project data from:
    *   Zoho CSV exports
    *   Existing spreadsheets and files

*   **FR38:** System must normalize all imported data into the general ledger structure.

*   **FR39:** System must validate completeness and internal consistency of imported data.

*   **FR40:** System must reconcile imported totals against source records.

*   **FR41:** System must identify and document gaps, assumptions, and inconsistencies in imported data.

*   **FR42:** System must generate a detailed error log for any records that fail validation, identifying the specific row and error type.

*   **FR43:** System must support export of financial data in multiple formats:
    *   CSV
    *   JSON
    *   Excel (XLSX)

*   **FR44:** System must support export of Chart of Accounts, transactions, and reports.

### Access Control & Security

**Source:** `actual Planning/old SOW.md` (Section 3.5: Controls, Auditability & Access, Section 5.1: Enable Operational Use)

*   **FR45:** System must support read-only access for non-administrative users in Stage 1.

*   **FR46:** System must prevent editing of financial records in Stage 1 (read-only mode).

*   **FR47:** System must support controlled write access to authorized users in Stage 2.

*   **FR48:** System must support role-based permissions with granular access control.

*   **FR49:** System must establish governance and review workflows for transaction entry and modification.

*   **FR50:** System must provide transaction-level traceability with clear audit trails.

*   **FR51:** System must support property-level sub-ledgers for audit purposes.

### Cooperative Equity Tracking (Future)

**Source:** `actual Planning/old SOW.md` (Section 3.4: Cooperative Equity Tracking)

*   **FR52:** System must record historical stakeholder contributions:
    *   Cash
    *   Time
    *   Resources

*   **FR53:** System must apply agreed contribution-to-equity logic (e.g., Slicing Pie model).

*   **FR54:** System must calculate current equity allocations based on contribution history.

*   **FR55:** System must display contribution history and ownership distribution.

*   **FR56:** System must support automatic equity recalculation based on agreed rules (Stage 2).

*   **FR57:** System must provide real-time ownership visibility (Stage 2).

## Non-Functional Requirements

### Performance

*   **NFR1:** Dashboard query response time must be < 2 seconds for portfolio-wide aggregations.
*   **NFR2:** System must support concurrent access by multiple users without performance degradation.
*   **NFR3:** First Contentful Paint for main dashboard must be < 1.5 seconds.
*   **NFR4:** Interaction response time for filtering/sorting portfolio view must be < 100ms.

### Data Integrity & Accuracy

*   **NFR5:** All currency calculations must use Decimal type (not float) to prevent rounding errors.
*   **NFR6:** System must enforce double-entry balance validation on every transaction (debits must equal credits).
*   **NFR7:** System must maintain data integrity constraints (foreign keys, referential integrity).
*   **NFR8:** System must support data reconciliation processes to verify accuracy against source systems.

### Security & Privacy

*   **NFR9:** System must protect sensitive financial information with appropriate access controls.
*   **NFR10:** System must support audit logging for all financial transactions and data modifications.
*   **NFR11:** System must balance transparency with security, ensuring not all data is universally exposed.
*   **NFR12:** System must support role-based access control (RBAC) with granular permissions.

### Compliance & Standards

*   **NFR13:** System must be GAAP-aligned and suitable for CPA review and investor diligence.
*   **NFR14:** System must support accrual-based double-entry bookkeeping standards.
*   **NFR15:** System must maintain clear account definitions and transaction-level traceability for audit purposes.
*   **NFR16:** System must support standard accounting practices and terminology.

### Usability

*   **NFR17:** System must provide intuitive user interface for transaction entry with clear double-entry section.
*   **NFR18:** System must support responsive design for mobile device access (for field users).
*   **NFR19:** System must provide clear error messages when validation fails (e.g., unbalanced transactions).
*   **NFR20:** System must support drag-and-drop file upload for receipts and statements.

### Reliability & Availability

*   **NFR21:** System must maintain high availability for financial reporting and transaction entry.
*   **NFR22:** System must support data backup and recovery procedures.
*   **NFR23:** System must handle data import errors gracefully without corrupting existing data.

### Scalability

*   **NFR24:** System must support growth in number of transactions, properties, and accounts.
*   **NFR25:** System must support multi-tenant architecture for future SaaS deployment (post-Stage 2).

## Data Model Specifications

### Chart of Accounts Model

**Source:** `actual Planning/2025 Rising P&L_ Balance Sheet  - Chart of Accounts.md`

```python
class ChartOfAccount:
    account_number: int  # 1000-7999
    account_description: str
    account_category: str  # Asset, Liability, Revenue, Expense
    account_range: str  # "1000-1999", "2000-2999", etc.
    is_active: bool
    created_at: datetime
    updated_at: datetime
```

**Account Categories:**
*   **Assets (1000-1999):** Cash/Bank accounts, Accounts Receivable, Property Assets, Carrying Costs
*   **Liabilities (2000-2999):** Accounts Payable, Security Deposits Held, Loan Payables
*   **Revenue (4000-4999):** Rental Income, Late Fees, Pet Fees, Pass Through Income, Grant Income
*   **Operating Expenses (6000-6999):** Property Management and Maintenance expenses
*   **Other Expenses (7000-7999):** Administrative Expenses, Loan Interest Expenses

### Transaction Model (Base)

**Source:** `actual Planning/old SOW.md`, `actual Planning/rising-beta#Report-All_Rising_Debits.md`, `actual Planning/rising-beta#Report-Rising_Income_Credits_Report.md`

```python
class Transaction:
    id: UUID
    transaction_date: date
    account_credited: ForeignKey(ChartOfAccount)  # FK to COA
    account_debited: ForeignKey(ChartOfAccount)  # FK to COA
    transaction_amount: Decimal  # NOT float - must use Decimal type
    description: str
    property: ForeignKey(Property)  # FK to Property
    created_at: datetime
    updated_at: datetime
    created_by: ForeignKey(User)
    
    # Validation: account_debited.amount must equal account_credited.amount
```

### Expense Transaction Model

**Source:** `actual Planning/rising-beta#Report-All_Rising_Debits.md`

```python
class ExpenseTransaction(Transaction):
    payee: ForeignKey(Payee)  # FK to Payee, required
    expense_type: ForeignKey(ExpenseType)  # FK to ExpenseType, required
    cost_center: str  # Administration/Overhead, Property Management, Capital Investment
    unit_suite_apt: str  # Optional
    turnover: bool  # Yes/No
    billing_period_start: date  # Optional
    billing_period_end: date  # Optional
    amount_due: Decimal  # Optional
    due_date: date  # Optional
    date_paid: date  # Optional
    amount_paid: Decimal  # Optional
    balance_due: Decimal  # Auto-calculated, read-only
    date_payment_cleared: date  # Optional
    check_number: str  # Optional
    afs_invoice_number: str  # Optional
    renovation_project_subtask: str  # Optional, ####### format
    date_seed_draw_issued: date  # Optional
    employee_owed_reimbursement: bool  # Optional
    date_rising_reimbursed_employee: date  # Optional
    is_bundled_payment: bool  # Optional
    bundled_payment_amount: Decimal  # Optional
    receipt_upload: FileField  # Optional
    payee_account_credited: str  # Optional, multi-field
    retiring_rising_account_debited: ForeignKey(ChartOfAccount)  # Legacy field
```

### Income Transaction Model

**Source:** `actual Planning/rising-beta#Report-Rising_Income_Credits_Report.md`

```python
class IncomeTransaction(Transaction):
    tenant_or_payor: ForeignKey(Tenant)  # FK to Tenant, required
    income_type: ForeignKey(IncomeType)  # FK to IncomeType
    unit_suite_apt: str  # Radio buttons: A, B, C, Common Area, Other
    statement_date: date  # Optional
    billing_period_start: date  # Optional
    billing_period_end: date  # Optional
    amount_due: Decimal  # Optional
    due_date: date  # Optional
    date_paid: date  # Optional
    amount_paid: Decimal  # Optional
    balance_due: Decimal  # Auto-calculated, read-only
    date_payment_posted: date  # Optional
    rising_account_credited: ForeignKey(ChartOfAccount)  # Optional
    is_bundled_invoice: bool  # Optional
    bundled_invoice_amount: Decimal  # Optional
    receipt_statement_upload: FileField  # Optional
    account_debited_or_loan_number: ForeignKey(ChartOfAccount)  # Legacy field
```

### Supporting Reference Models

```python
class Property:
    id: UUID
    address: str
    rising_asset_id: str
    is_active: bool

class Payee:
    id: UUID
    name: str
    payee_type: str  # Vendor, Contractor, Employee
    is_active: bool

class Tenant:
    id: UUID
    name: str
    property: ForeignKey(Property)
    is_active: bool

class ExpenseType:
    id: UUID
    name: str
    description: str
    is_active: bool

class IncomeType:
    id: UUID
    name: str
    description: str
    is_active: bool
```

### Reporting Models

```python
class ProfitLossReport:
    period_start: date
    period_end: date
    property_filter: Optional[ForeignKey(Property)]
    revenue_total: Decimal  # Sum of 4000-4999 accounts
    operating_expenses_total: Decimal  # Sum of 6000-6999 accounts
    other_expenses_total: Decimal  # Sum of 7000-7999 accounts
    net_income: Decimal  # revenue_total - (operating_expenses_total + other_expenses_total)
    account_details: List[AccountSummary]  # Breakdown by account

class BalanceSheetReport:
    as_of_date: date
    property_filter: Optional[ForeignKey(Property)]
    assets_total: Decimal  # Sum of 1000-1999 accounts
    liabilities_total: Decimal  # Sum of 2000-2999 accounts
    equity: Decimal  # assets_total - liabilities_total
    account_details: List[AccountSummary]  # Breakdown by account

class MonthlyAccountView:
    account: ForeignKey(ChartOfAccount)
    month: int  # 1-12
    year: int
    expenses_total: Decimal  # Sum of debit transactions
    income_total: Decimal  # Sum of credit transactions
    net_amount: Decimal  # income_total - expenses_total

class AccountSummary:
    account_number: int
    account_description: str
    account_category: str
    balance: Decimal
    transactions_count: int
```

## Business Rules

**Source:** `actual Planning/Double Entry Bookkeeping Manual.md`, `actual Planning/old SOW.md`

### Accounting Standards

*   **BR1:** System must follow GAAP (Generally Accepted Accounting Principles) standards.
*   **BR2:** System must use accrual-based accounting (records transactions when they occur, not when cash changes hands).
*   **BR3:** System must maintain consistency and accuracy in account naming and formatting.
*   **BR4:** System must support standard accounting terminology (e.g., "Accounts Payable" vs "Account Payables" - must be consistent).

### Double-Entry Validation Rules

*   **BR5:** Every transaction must have exactly one debit entry and one credit entry.
*   **BR6:** The debit amount must equal the credit amount for every transaction.
*   **BR7:** System must reject any transaction where debits do not equal credits.
*   **BR8:** System must provide clear error messages when validation fails.

### Chart of Accounts Rules

*   **BR9:** Account numbers must fall within defined ranges:
    *   1000-1999: Assets
    *   2000-2999: Liabilities
    *   4000-4999: Revenue
    *   6000-6999: Operating Expenses
    *   7000-7999: Other Expenses
*   **BR10:** Account descriptions must be clear and consistent.
*   **BR11:** Account categories must be properly assigned based on account number ranges.

### Data Consistency Rules

*   **BR12:** Property references must be valid and active.
*   **BR13:** Payee references must be valid and active.
*   **BR14:** Tenant references must be valid and active.
*   **BR15:** Account references (debited/credited) must be valid and active accounts from Chart of Accounts.

### Reporting Rules

*   **BR16:** All reports must be generated from reconciled ledger data (no derived or ad-hoc math).
*   **BR17:** P&L reports must group accounts by category and sum by account number ranges.
*   **BR18:** Balance Sheet reports must show Assets = Liabilities + Equity.
*   **BR19:** Monthly account views must show expenses (debits) and income (credits) separately.

### Migration Rules

*   **BR20:** System must maintain legacy fields during migration period for backward compatibility.
*   **BR21:** System must support conversion from old single-entry cash accounting to new double-entry accrual accounting.
*   **BR22:** System must document all assumptions and corrections made during data migration.

### TO-DO Items Affecting Requirements

**Source:** `actual Planning/Double Entry Bookkeeping Manual.md` (TO-DO section)

*   **BR23:** System should plan for January 1, 2026 upgrades and changes.
*   **BR24:** System should support switching to one transaction Zoho form (future enhancement).
*   **BR25:** System should support correct accounting for rent credits (e.g., 1823 N Pulaski, Feb 10, 2025).
*   **BR26:** System should support allocation of property management wages to asset performance analyses.
*   **BR27:** System should support building delinquency and vacancy expenses into financials.
*   **BR28:** System should support asset performance analysis types:
    *   Net Operating Income (NOI)
    *   Cash Flow Before Taxes (CFBT)
*   **BR29:** System should support tracking Seed Loan statements and loan compliance record storing.

### Payroll Allocation Rules

**Source:** `actual Planning/Double Entry Bookkeeping Manual.md` (SOME THINGS TO NOTE section)

*   **BR30:** AFS 2025 payroll markup is 15%; to allocate PM wages vs Admin wages, use Zoho timeclock records × 1.15.
*   **BR31:** Future approach: Rising will submit payroll to AFS for processing, AFS will send two invoices back (PM payroll and admin), these get entered as AP liabilities.

## Validation Requirements

### Double-Entry Validation

*   **VR1:** System must validate that debit amount equals credit amount before saving any transaction.
*   **VR2:** System must reject transactions where debit amount ≠ credit amount with clear error message.
*   **VR3:** System must prevent saving transactions with missing required accounts (debited or credited).

### Data Type Validation

*   **VR4:** System must validate that transaction amounts are positive numbers.
*   **VR5:** System must validate that transaction amounts use Decimal type (not float) to prevent rounding errors.
*   **VR6:** System must validate that account numbers are within valid ranges (1000-7999).
*   **VR7:** System must validate that dates are in valid format (dd-MMM-yyyy for display, ISO format for storage).

### Referential Integrity Validation

*   **VR8:** System must validate that Property references exist and are active.
*   **VR9:** System must validate that Payee references exist and are active (required for expenses).
*   **VR10:** System must validate that Tenant references exist and are active (required for income).
*   **VR11:** System must validate that Account Credited and Account Debited references exist in Chart of Accounts.
*   **VR12:** System must validate that Expense Type references exist (required for expenses).
*   **VR13:** System must validate that Income Type references exist (optional for income).

### Data Import Validation

*   **VR14:** System must validate imported CSV data for:
    *   Missing required fields
    *   Invalid account references
    *   Invalid date formats
    *   Invalid numeric formats
    *   Missing Job IDs (for property linking)
*   **VR15:** System must generate detailed error logs for validation failures during import.
*   **VR16:** System must reconcile imported totals against source records.

### Reconciliation Validation

*   **VR17:** System must verify that all accounts reconcile at property level.
*   **VR18:** System must verify that all accounts reconcile at portfolio level.
*   **VR19:** System must verify that trial balance balances (total debits = total credits).

## Phased Implementation Plan

### Stage 1: Read-Only Financial System

**Objective:** Create a clear, reconciled, read-only view of StreetWell's financial reality.

**Deliverables:**
1. Reconciled Double-Entry Ledger (Read-Only)
   *   Fully balanced historical records
   *   Property- and portfolio-level views
2. Read-Only Financial Dashboards
   *   Portfolio summary
   *   Budget vs. actual
   *   Cash flow
   *   Property drill-downs
3. Cooperative Equity Module (Read-Only)
   *   Contribution tracking
   *   Current equity allocations
   *   Transparent calculation logic
4. Data Reconciliation Report
   *   Confirmation that imported totals match source data
   *   Documentation of assumptions, corrections, and gaps
5. System Documentation
   *   Ledger structure
   *   Chart of accounts
   *   Accounting assumptions
   *   Dashboard definitions
   *   Known limitations

**Access Control:**
*   Read-only access for non-administrative users
*   No editing of financial records
*   Introduction of audit-ready structures

### Stage 2: Source of Truth / Operational System

**Objective:** Transition StreetWell Books from read-only reference system to official system of record.

**Deliverables:**
1. Fully operational double-entry ledger
2. StreetWell Books designated as official source of truth
3. Live financial dashboards
4. Updated documentation reflecting operational usage

**Key Features:**
*   Controlled write access to authorized users
*   Role-based permissions
*   Governance and review workflows
*   Live transaction entry with double-entry validation
*   Real-time dashboards
*   Continuous reconciliation processes
*   Ongoing contribution tracking
*   Automatic equity recalculation
*   Real-time ownership visibility

## Traceability Matrix

| Requirement ID | Source Document | Source Location | Notes |
|---------------|----------------|-----------------|-------|
| FR1-FR5 | 2025 Rising P&L_ Balance Sheet - Chart of Accounts.md | Lines 7-134 | Chart of Accounts structure and monthly view requirement |
| FR6-FR12 | rising-beta#Report-All_Rising_Debits.md | Entire document | Expense transaction structure |
| FR6-FR12 | rising-beta#Report-All_Rising_Debits.txt | Entire document | Expense form fields |
| FR13-FR17 | rising-beta#Report-Rising_Income_Credits_Report.md | Entire document | Income transaction structure |
| FR13-FR17 | rising-beta#Report-Rising_Income_Credits_Report.txt | Entire document | Income form fields |
| FR13-FR17 | rising-beta#Report-Income_Report_for_P_L_s.txt | Entire document | Income report structure |
| FR18-FR23 | old SOW.md | Section 2, Section on Transaction Entry | Double-entry core requirements |
| FR24-FR36 | old SOW.md | Section 3.3 | Reporting requirements |
| FR24-FR36 | 2025 Rising P&L_ Balance Sheet - Chart of Accounts.md | Line 134 | Monthly account view requirement |
| FR24-FR36 | all-transactions-sheet in 2025 Rising P&L.txt | Entire document | Property filtering requirement |
| FR24-FR36 | image.png, image2.png | Visual references | Visualization requirements |
| FR37-FR44 | old SOW.md | Section 3.1 | Data import/export requirements |
| FR45-FR51 | old SOW.md | Section 3.5, Section 5.1 | Access control requirements |
| FR52-FR57 | old SOW.md | Section 3.4 | Cooperative equity requirements |
| NFR1-NFR4 | old SOW.md | Implied from user journeys | Performance requirements |
| NFR5-NFR8 | old SOW.md | Section 2 | Data integrity requirements |
| NFR9-NFR12 | old SOW.md | Section 3.5, Section on Auditability | Security requirements |
| NFR13-NFR16 | old SOW.md | Section 2 | Compliance requirements |
| NFR17-NFR20 | rising-beta#Report-All_Rising_Debits.md | Form fields section | Usability requirements |
| BR1-BR4 | Double Entry Bookkeeping Manual.md | Table of Contents, Policies section | Accounting standards |
| BR5-BR8 | old SOW.md | Section 2 | Double-entry validation rules |
| BR9-BR11 | 2025 Rising P&L_ Balance Sheet - Chart of Accounts.md | Account ranges | Chart of Accounts rules |
| BR12-BR15 | rising-beta#Report-All_Rising_Debits.md | Field requirements | Data consistency rules |
| BR16-BR19 | old SOW.md | Section 2, Section 3.3 | Reporting rules |
| BR20-BR22 | old SOW.md | Section 3.1, Section 3.2 | Migration rules |
| BR23-BR29 | Double Entry Bookkeeping Manual.md | TO-DO section | Future requirements |
| BR30-BR31 | Double Entry Bookkeeping Manual.md | SOME THINGS TO NOTE | Payroll allocation rules |
| VR1-VR3 | old SOW.md | Section 2 | Double-entry validation |
| VR4-VR7 | rising-beta#Report-All_Rising_Debits.md | Form field formats | Data type validation |
| VR8-VR13 | rising-beta#Report-All_Rising_Debits.md | Field requirements | Referential integrity |
| VR14-VR16 | old SOW.md | Section 3.1 | Data import validation |
| VR17-VR19 | old SOW.md | Section 3.2 | Reconciliation validation |

## Appendix A: Complete Chart of Accounts

**Source:** `actual Planning/2025 Rising P&L_ Balance Sheet  - Chart of Accounts.md`

### Assets (1000-1999)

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

### Liabilities (2000-2999)

#### Accounts Payable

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

#### Other Liabilities

| Account Number | Account Description |
|---------------|---------------------|
| 2100 | Security Deposits Held |

#### Loan Payables

| Account Number | Account Description |
|---------------|---------------------|
| 2311 | Loan Payables – Butler Loan |
| 2312 | Loan Payables – Kardia Loan |
| 2401 | Loan Payables – SEED/BRED Loan #11635 |
| 2402 | Loan Payables – SEED/BRED Loan #11037 |
| 2403 | Loan Payables – SEED/BRED Loan #11645 |
| 2404 | Loan Payables – SEED/BRED Loan #11646 |

### Revenue (4000-4999)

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

### Operating Expenses (6000-6999)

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

### Other Expenses (7000-7999)

#### Administrative Expenses

| Account Number | Account Description |
|---------------|---------------------|
| 7002 | Administrative Expense - business taxes |
| 7003 | Administrative Expense - Office Supplies |
| 7004 | Administrative Expense - Bank Fees - NSF charge |

#### Loan Interest Expenses

| Account Number | Account Description |
|---------------|---------------------|
| 7102 | Loan Interest Expense – Butler Loan |
| 7103 | Loan Interest Expense – Kardia Loan |
| 7201 | Loan Interest Expense – SEED/BRED Loan #11635 |
| 7202 | Loan Interest Expense – SEED/BRED Loan #11037 |
| 7203 | Loan Interest Expense – SEED/BRED Loan #11645 |
| 7204 | Loan Interest Expense – SEED/BRED Loan #11646 |

## Appendix B: Cost Center Classifications

**Source:** `actual Planning/rising-beta#Report-All_Rising_Debits.md`

1. **Administration, Overhead & Debt Service** - Administrative and overhead expenses, debt service
2. **Property Management & Maintenance** - Property management and maintenance expenses
3. **Capital Investment: Property Acquisition & Renovation** - Capital expenses for property acquisition and renovation

## Appendix C: Unit/Suite/Apt Options

**Source:** `actual Planning/rising-beta#Report-Rising_Income_Credits_Report.md`

For income transactions, Unit/Suite/Apt # field supports:
*   A
*   B
*   C
*   Common Area
*   Other

---

**Document Status:** Complete  
**Last Updated:** 2026-01-12  
**Next Review:** After Stage 1 implementation
