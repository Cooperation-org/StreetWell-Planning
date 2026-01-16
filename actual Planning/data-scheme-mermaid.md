# StreetWell Books - Data Schema ERD (Mermaid)

This document contains the Entity Relationship Diagram for StreetWell Books in Mermaid syntax.

## Complete Schema Diagram

```mermaid
erDiagram
    %% Core Models
    ExpenseTransaction {
        uuid id PK
        date transaction_date
        decimal transaction_amount
        string description
        string notes
        datetime created_at
        datetime updated_at
        string cost_center
        string unit_suite_apt
        boolean turnover
        date billing_period_start
        date billing_period_end
        decimal amount_due
        date due_date
        date date_paid
        decimal amount_paid
        decimal balance_due
        date date_payment_cleared
        string check_number
        string afs_invoice_number
        string renovation_project_subtask
        date date_seed_draw_issued
        boolean employee_owed_reimbursement
        date date_rising_reimbursed_employee
        string payee_account_credited
        boolean is_bundled_payment
        decimal bundled_payment_amount
        file receipt_upload
        uuid retiring_rising_account_debited_id FK
    }
    
    IncomeTransaction {
        uuid id PK
        date transaction_date
        decimal transaction_amount
        string description
        string notes
        datetime created_at
        datetime updated_at
        string unit_suite_apt
        date statement_date
        date billing_period_start
        date billing_period_end
        decimal amount_due
        date due_date
        date date_paid
        decimal amount_paid
        decimal balance_due
        date date_payment_posted
        boolean is_bundled_invoice
        decimal bundled_invoice_amount
        file receipt_statement_upload
        uuid account_debited_or_loan_number_id FK
    }
    
    %% Reference Models
    ChartOfAccount {
        uuid id PK
        int account_number UK
        string account_description
        string account_category
        string account_range
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    Property {
        uuid id PK
        string address
        string rising_asset_id
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    Payee {
        uuid id PK
        string name
        string payee_type
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    Tenant {
        uuid id PK
        string name
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    ExpenseType {
        uuid id PK
        string name
        string description
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    IncomeType {
        uuid id PK
        string name
        string description
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    User {
        uuid id PK
        string username UK
        string email
        string full_name
        string role
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    %% Reporting Models
    ProfitLossReport {
        uuid id PK
        date period_start
        date period_end
        decimal revenue_total
        decimal operating_expenses_total
        decimal other_expenses_total
        decimal net_income
        datetime generated_at
    }
    
    BalanceSheetReport {
        uuid id PK
        date as_of_date
        decimal assets_total
        decimal liabilities_total
        decimal equity
        datetime generated_at
    }
    
    MonthlyAccountView {
        uuid id PK
        int month
        int year
        decimal expenses_total
        decimal income_total
        decimal net_amount
        datetime calculated_at
    }
    
    CashFlowReport {
        uuid id PK
        date period_start
        date period_end
        decimal cash_inflows_total
        decimal cash_outflows_total
        decimal net_cash_flow
        datetime generated_at
    }
    
    AccountsPayableReport {
        uuid id PK
        date as_of_date
        decimal total_accounts_payable
        datetime generated_at
    }
    
    AccountsReceivableReport {
        uuid id PK
        date as_of_date
        decimal total_accounts_receivable
        datetime generated_at
    }
    
    %% Relationships - Transaction to References
    ChartOfAccount ||--o{ ExpenseTransaction : "account_credited"
    ChartOfAccount ||--o{ ExpenseTransaction : "account_debited"
    ChartOfAccount ||--o{ IncomeTransaction : "account_credited"
    ChartOfAccount ||--o{ IncomeTransaction : "account_debited"
    Property ||--o{ ExpenseTransaction : "belongs_to"
    Property ||--o{ IncomeTransaction : "belongs_to"
    User ||--o{ ExpenseTransaction : "created_by"
    User ||--o{ IncomeTransaction : "created_by"
    User ||--o{ ExpenseTransaction : "updated_by"
    User ||--o{ IncomeTransaction : "updated_by"
    
    %% Relationships - ExpenseTransaction
    Payee ||--o{ ExpenseTransaction : "required"
    ExpenseType ||--o{ ExpenseTransaction : "required"
    ChartOfAccount ||--o{ ExpenseTransaction : "retiring_rising_account_debited"
    
    %% Relationships - IncomeTransaction
    Tenant ||--o{ IncomeTransaction : "required"
    IncomeType ||--o{ IncomeTransaction : "optional"
    ChartOfAccount ||--o{ IncomeTransaction : "account_debited_or_loan_number"
    
    %% Relationships - Tenant to Property
    Property ||--o{ Tenant : "located_at"
    
    %% Relationships - Reports to References
    Property ||--o{ ProfitLossReport : "filter"
    Property ||--o{ BalanceSheetReport : "filter"
    Property ||--o{ CashFlowReport : "filter"
    User ||--o{ ProfitLossReport : "generated_by"
    User ||--o{ BalanceSheetReport : "generated_by"
    User ||--o{ CashFlowReport : "generated_by"
    User ||--o{ AccountsPayableReport : "generated_by"
    User ||--o{ AccountsReceivableReport : "generated_by"
    
    %% Relationships - MonthlyAccountView
    ChartOfAccount ||--o{ MonthlyAccountView : "for_account"
```

## Simplified Core Schema (Focus on Transactions)

```mermaid
erDiagram
    ChartOfAccount ||--o{ ExpenseTransaction : "credited"
    ChartOfAccount ||--o{ ExpenseTransaction : "debited"
    ChartOfAccount ||--o{ IncomeTransaction : "credited"
    ChartOfAccount ||--o{ IncomeTransaction : "debited"
    Property ||--o{ ExpenseTransaction : "belongs_to"
    Property ||--o{ IncomeTransaction : "belongs_to"
    Payee ||--o{ ExpenseTransaction : "paid_to"
    ExpenseType ||--o{ ExpenseTransaction : "categorized_as"
    Tenant ||--o{ IncomeTransaction : "paid_by"
    IncomeType ||--o{ IncomeTransaction : "categorized_as"
    Property ||--o{ Tenant : "located_at"
    User ||--o{ ExpenseTransaction : "created"
    User ||--o{ IncomeTransaction : "created"
    
    ChartOfAccount {
        int account_number UK
        string account_description
        string account_category
    }
    
    ExpenseTransaction {
        date transaction_date
        decimal transaction_amount
        string description
        string cost_center
        decimal amount_paid
        date date_paid
    }
    
    IncomeTransaction {
        date transaction_date
        decimal transaction_amount
        string description
        decimal amount_paid
        date date_paid
    }
    
    Property {
        string address
        string rising_asset_id
    }
    
    Payee {
        string name
        string payee_type
    }
    
    Tenant {
        string name
    }
    
    ExpenseType {
        string name
    }
    
    IncomeType {
        string name
    }
    
    User {
        string username
        string role
    }
```

## Chart of Accounts Structure

```mermaid
graph TD
    COA[Chart of Accounts] --> A[Assets<br/>1000-1999]
    COA --> L[Liabilities<br/>2000-2999]
    COA --> R[Revenue<br/>4000-4999]
    COA --> OE[Operating Expenses<br/>6000-6999]
    COA --> OTH[Other Expenses<br/>7000-7999]
    
    A --> A1[Cash/Bank Accounts<br/>1010, 1021]
    A --> A2[Accounts Receivable<br/>1020]
    A --> A3[Property Assets<br/>1260-1262]
    A --> A4[Carrying Costs<br/>1263-1268]
    
    L --> L1[Accounts Payable<br/>2010-2024]
    L --> L2[Security Deposits<br/>2100]
    L --> L3[Loan Payables<br/>2311-2312, 2401-2404]
    
    R --> R1[Rental Income<br/>4000]
    R --> R2[Fees & Charges<br/>4010-4099]
    R --> R3[Grant Income<br/>4090-4092]
    
    OE --> OE1[Property Management<br/>6011, 6020-6032]
    
    OTH --> OTH1[Administrative<br/>7002-7004]
    OTH --> OTH2[Loan Interest<br/>7102-7103, 7201-7204]
```

## Transaction Flow Diagram

```mermaid
flowchart TD
    START[Transaction Entry] --> TYPE{Transaction Type?}
    
    TYPE -->|Expense| EXP[Expense Transaction]
    TYPE -->|Income| INC[Income Transaction]
    
    EXP --> EXP_REQ[Required Fields:<br/>Property, Payee, Expense Type]
    EXP --> EXP_ACCT[Select Accounts:<br/>Account Credited<br/>Account Debited]
    EXP --> EXP_AMT[Enter Amount]
    EXP --> EXP_VAL{Validate<br/>Debit = Credit?}
    
    INC --> INC_REQ[Required Fields:<br/>Property, Tenant]
    INC --> INC_ACCT[Select Accounts:<br/>Account Credited<br/>Account Debited]
    INC --> INC_AMT[Enter Amount]
    INC --> INC_VAL{Validate<br/>Debit = Credit?}
    
    EXP_VAL -->|No| EXP_ERR[Error: Amounts must balance]
    EXP_VAL -->|Yes| EXP_SAVE[Save Transaction]
    
    INC_VAL -->|No| INC_ERR[Error: Amounts must balance]
    INC_VAL -->|Yes| INC_SAVE[Save Transaction]
    
    EXP_SAVE --> LEDGER[Update General Ledger]
    INC_SAVE --> LEDGER
    
    LEDGER --> REPORTS[Generate Reports:<br/>P&L, Balance Sheet,<br/>Cash Flow, etc.]
```

## Data Model Hierarchy

```mermaid
graph TD
    BASE[Transaction<br/>Base Model] --> EXP[ExpenseTransaction]
    BASE --> INC[IncomeTransaction]
    
    BASE -->|references| COA[ChartOfAccount]
    BASE -->|references| PROP[Property]
    BASE -->|references| USER[User]
    
    EXP -->|references| PAYEE[Payee]
    EXP -->|references| ETYPE[ExpenseType]
    
    INC -->|references| TENANT[Tenant]
    INC -->|references| ITYPE[IncomeType]
    
    TENANT -->|references| PROP
    
    REPORTS[Reporting Models] -->|uses| BASE
    REPORTS -->|uses| COA
    REPORTS -->|uses| PROP
    
    REPORTS --> PL[ProfitLossReport]
    REPORTS --> BS[BalanceSheetReport]
    REPORTS --> CF[CashFlowReport]
    REPORTS --> AP[AccountsPayableReport]
    REPORTS --> AR[AccountsReceivableReport]
    REPORTS --> MAV[MonthlyAccountView]
```

## Account Category Relationships

```mermaid
graph LR
    TXN[Transaction] -->|Debits| DEBIT_ACCT[Account Debited]
    TXN -->|Credits| CREDIT_ACCT[Account Credited]
    
    DEBIT_ACCT -->|1000-1999| ASSETS[Assets]
    DEBIT_ACCT -->|6000-6999| OP_EXP[Operating Expenses]
    DEBIT_ACCT -->|7000-7999| OTH_EXP[Other Expenses]
    
    CREDIT_ACCT -->|2000-2999| LIAB[Liabilities]
    CREDIT_ACCT -->|4000-4999| REV[Revenue]
    
    ASSETS -->|Increases| ASSET_BAL[Asset Balance]
    LIAB -->|Increases| LIAB_BAL[Liability Balance]
    REV -->|Increases| REV_BAL[Revenue Balance]
    OP_EXP -->|Increases| EXP_BAL[Expense Balance]
    OTH_EXP -->|Increases| EXP_BAL
```

---

## Usage Instructions

### Viewing the Diagrams

1. **In Markdown Viewers**: Most modern markdown viewers (GitHub, GitLab, VS Code with Mermaid extension) will render these diagrams automatically.

2. **Online**: Copy the mermaid code blocks to [Mermaid Live Editor](https://mermaid.live/) to view and export as PNG/SVG.

3. **VS Code**: Install the "Markdown Preview Mermaid Support" extension to view diagrams in markdown preview.

4. **Documentation**: These diagrams can be included in documentation by referencing the mermaid code blocks.

### Diagram Descriptions

1. **Complete Schema Diagram**: Full ERD showing all entities, attributes, and relationships with cardinality.

2. **Simplified Core Schema**: Focused view on core transaction relationships for easier understanding.

3. **Chart of Accounts Structure**: Hierarchical view of account categories and their ranges.

4. **Transaction Flow Diagram**: Process flow showing how transactions are created and validated.

5. **Data Model Hierarchy**: Inheritance and reference relationships between models.

6. **Account Category Relationships**: How transactions interact with different account categories.

---

**Note**: All relationships follow double-entry bookkeeping rules where every transaction must have balanced debits and credits.
