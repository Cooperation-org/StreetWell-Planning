# Old vs. New Templates: Differences & Schema Guide

## Executive Summary

Based on the codebase analysis, there are **two distinct accounting methods** being used:

1. **OLD METHOD**: Single-entry cash-based accounting with manual calculations
2. **NEW METHOD**: Double-entry bookkeeping with Chart of Accounts (COA) integration

The demo will show both methods generating the same 2025 final P&L and Balance Sheet reports, demonstrating the evolution from manual to automated, GAAP-compliant accounting.

---

## Old Template vs. New Template Differences

### **OLD TEMPLATE (Old Method)**

#### Characteristics:
- **Single-entry accounting** approach
- **Manual calculations** and formula-based reporting
- **Cash-based** accounting (records when cash changes hands)
- **No double-entry validation** - transactions may not balance
- **Legacy Zoho reports** that pull from various sources
- **Less structured** - relies on formulas and manual aggregation
- **No Chart of Accounts** integration at transaction level

#### Key Old Template Reports:
1. **`rising_beta_expensereportforpls`** - Expense report for P&L (old method)
2. **`rising_beta_incomereportforpls`** - Income report for P&L (old method)
3. **`rising_beta_apreportforbalancesheet`** - AP report for Balance Sheet
4. **`rising_beta_risingarforbalancesheet`** - AR report for Balance Sheet
5. **`jobs_csv_afs2023balancesheets`** - AFS 2023 Balance Sheets (historical)
6. **`jobs_csv_dec312023afsarforyearendbalancesheet`** - Year-end AR report

#### Old Method Workflow:
```
Transaction Entry → Single Account → Manual Aggregation → Report Generation
```

**Example Old Entry:**
- Rent Payment: Record $1,000 in "Rental Income" account only
- No corresponding debit entry
- Balance calculated manually from multiple sources

---

### **NEW TEMPLATE (New Double-Entry Method)**

#### Characteristics:
- **Double-entry bookkeeping** - every transaction has balanced debits/credits
- **Chart of Accounts (COA)** integration at entry point
- **Accrual-based** accounting (records when transaction occurs, not when cash changes)
- **Automatic validation** - system ensures debits = credits
- **GAAP-compliant** structure
- **Structured data** - proper accounting categorization
- **Real-time balance calculations**

#### Key New Template Reports:
1. **`rising_beta_risingdoubleentrybookkeepingreport`** - Main double-entry report
2. **`rising_beta_miguelsrisingdoubleentrybookkeepingreport`** - Miguel's double-entry report
3. **`rising_beta_risingexpensecoadoubleentryreport`** - Expense with COA double-entry
4. **`rising_beta_risingincomecoadoubleentryreport`** - Income with COA double-entry
5. **`rising_beta_risingdebits`** - Debit entries with COA
6. **`rising_beta_risingincomecreditsreport`** - Income credits with COA
7. **`rising_beta_risingchartofaccountsreport`** - Chart of Accounts reference

#### New Method Workflow:
```
Transaction Entry → Select Debit Account (COA) → Select Credit Account (COA) → 
System Validates Balance → Automatic Report Generation
```

**Example New Entry (2x/COA Entry):**
- Rent Payment: 
  - **Debit**: Cash/Bank Account (1010) - $1,000
  - **Credit**: Rental Income Account (4000) - $1,000
- System validates: Debits ($1,000) = Credits ($1,000) ✓
- Automatically updates both accounts

---

## Key Differences Summary

| Aspect | Old Template | New Template |
|--------|-------------|--------------|
| **Accounting Method** | Single-entry | Double-entry |
| **COA Integration** | None at entry | Required at entry |
| **Validation** | Manual | Automatic |
| **Balance Checking** | Manual formulas | Built-in validation |
| **GAAP Compliance** | Partial | Full |
| **Transaction Structure** | Single account | Debit + Credit pair |
| **Report Generation** | Formula-based | Data-driven |
| **Audit Trail** | Limited | Complete |
| **Error Detection** | Manual review | Automatic |

---

## The "2x/COA Entry at Bottom of Form" Feature

### What It Means:
The **"2x"** refers to **double-entry** (two entries per transaction)
The **"COA"** refers to **Chart of Accounts** selection

### Form Structure:
```
┌─────────────────────────────────────┐
│ Transaction Entry Form              │
├─────────────────────────────────────┤
│ Date: [____]                        │
│ Amount: [____]                      │
│ Description: [____]                 │
│ Payee/Tenant: [____]                │
│ Property: [____]                    │
│                                     │
│ ─────────────────────────────────── │
│ DOUBLE-ENTRY SECTION (at bottom)    │
│ ─────────────────────────────────── │
│                                     │
│ Debit Account (COA): [Dropdown]    │
│   └─ Select from Chart of Accounts  │
│                                     │
│ Credit Account (COA): [Dropdown]   │
│   └─ Select from Chart of Accounts │
│                                     │
│ [Validate Balance] ✓                │
└─────────────────────────────────────┘
```

### Chart of Accounts Structure:
- **Assets (1000-1999)**: Cash, Accounts Receivable, Property Assets
- **Liabilities (2000-2999)**: Accounts Payable, Loans, Security Deposits
- **Revenue (4000-4999)**: Rental Income, Late Fees, Grant Income
- **Operating Expenses (6000-6999)**: Property Management, Maintenance
- **Other Expenses (7000-7999)**: Administrative, Loan Interest

---

## Schemas to Use for Building Finance Tools

### **CORE TRANSACTION SCHEMAS** (Priority 1)

#### 1. **Double-Entry Transaction Tables**

**`rising_beta_risingdoubleentrybookkeepingreport`**
- **Purpose**: Main transaction entry table
- **Key Fields**:
  - `Transaction_Amount` - Amount of transaction
  - `Transaction_Date` - When transaction occurred
  - `Account_Debited` (FK) - Debit account from COA
  - `Account_Credited1` (FK) - Credit account from COA
  - `Payee` (FK) - Who received/paid
  - `Property` (FK) - Which property
  - `Expense_Type` (FK) - Expense categorization
- **Use For**: All double-entry transactions

**`rising_beta_miguelsrisingdoubleentrybookkeepingreport`**
- **Purpose**: Miguel's specific double-entry report
- **Key Fields**: Similar to above, plus `Cost_Center`
- **Use For**: Construction operations transactions

**`rising_beta_risingexpensecoadoubleentryreport`**
- **Purpose**: Expense transactions with COA
- **Key Fields**: 
  - `Account_Debited`, `Account_Credited1`
  - `Date_Payment_Cleared` - When payment cleared bank
- **Use For**: Expense payments

**`rising_beta_risingincomecoadoubleentryreport`**
- **Purpose**: Income transactions with COA
- **Key Fields**:
  - `Account_Credited`, `Account_Debited`
  - `Tenant_Or_Other_Payor` (FK)
- **Use For**: Rent payments, income entries

#### 2. **Chart of Accounts**

**`rising_beta_risingchartofaccountsreport`**
- **Purpose**: Master Chart of Accounts
- **Key Fields**:
  - `Account_Number` - Account code (1000-7999)
  - `Account_Category` - Asset, Liability, Revenue, Expense
  - `Account_Description` - Account name
- **Use For**: Dropdown selections, account validation, report grouping

#### 3. **Supporting Reference Tables**

**`rising_beta_expensetypes`**
- **Purpose**: Expense categorization
- **Use For**: Expense type selection

**`rising_beta_properties`**
- **Purpose**: Property master list
- **Key Fields**: `RisingAssetID`, `Address`
- **Use For**: Property selection, property-level reporting

**`streetwell_payees`** (from streetwell app)
- **Purpose**: Vendor/payee master list
- **Use For**: Payee selection

**`rising_beta_organizations`**
- **Purpose**: Entity/organization master (Rising, AFS, etc.)
- **Use For**: Multi-entity accounting

---

### **REPORT GENERATION SCHEMAS** (Priority 2)

#### For P&L (Profit & Loss) Reports:

**`rising_beta_expensereportforpls`** (Old Method)
- Use for: Historical comparison, old template generation

**`rising_beta_incomereportforpls`** (Old Method)
- Use for: Historical comparison, old template generation

**`rising_beta_risingexpensecoadoubleentryreport`** (New Method)
- Use for: New template expense aggregation

**`rising_beta_risingincomecoadoubleentryreport`** (New Method)
- Use for: New template income aggregation

#### For Balance Sheet Reports:

**`rising_beta_apreportforbalancesheet`**
- **Purpose**: Accounts Payable for Balance Sheet
- **Use For**: Liabilities section

**`rising_beta_risingarforbalancesheet`**
- **Purpose**: Accounts Receivable for Balance Sheet
- **Use For**: Assets section

**`rising_beta_securitydepositreportforbalancesheet`**
- **Purpose**: Security deposits held
- **Use For**: Liabilities section

---

### **SPECIFIC TRANSACTION TYPE SCHEMAS** (Priority 3)

#### Rent Payments:
- **Primary**: `rising_beta_risingincomecoadoubleentryreport`
- **Supporting**: `rising_beta_newplwtenantinvoice`, `rising_beta_pastdueinvoices`

#### Loan Proceeds:
- **Primary**: `rising_beta_risingdoubleentrybookkeepingreport`
- **Supporting**: `rising_beta_afspaymentstorisingreconciliationreport`
- **Note**: Loan proceeds would debit Cash, credit Loan Payable account

#### Expense Payments:
- **Primary**: `rising_beta_risingexpensecoadoubleentryreport`
- **Supporting**: `rising_beta_pastduerisingbillsdue`, `rising_beta_risingbillsduetoday`

#### Loan Payments (e.g., Seed Commons):
- **Primary**: `rising_beta_risingdoubleentrybookkeepingreport`
- **Supporting**: `jobs_csv_seedcommonsbilling`, `jobs_csv_seedloan11635expenseanalysis`
- **Note**: Loan payment would debit Loan Payable, credit Cash

---

## Schema Relationships Map

```
rising_beta_risingchartofaccountsreport (COA Master)
    ↑
    ├── rising_beta_risingdoubleentrybookkeepingreport
    │   ├── Account_Debited (FK)
    │   └── Account_Credited1 (FK)
    │
    ├── rising_beta_risingexpensecoadoubleentryreport
    │   ├── Account_Debited (FK)
    │   └── Account_Credited1 (FK)
    │
    └── rising_beta_risingincomecoadoubleentryreport
        ├── Account_Credited (FK)
        └── Account_Debited (FK)
            │
            ├── rising_beta_properties (Property FK)
            ├── streetwell_payees (Payee FK)
            ├── rising_beta_expensetypes (Expense Type FK)
            └── rising_beta_organizations (Entity FK)
```

---

## Implementation Recommendations

### **Phase 1: Core Transaction Entry**
Start with these schemas:
1. `rising_beta_risingchartofaccountsreport` - COA reference
2. `rising_beta_risingdoubleentrybookkeepingreport` - Main transaction table
3. `rising_beta_properties` - Property reference
4. `streetwell_payees` - Payee reference
5. `rising_beta_expensetypes` - Expense type reference

### **Phase 2: Transaction Type Specialization**
Add specialized entry forms:
1. `rising_beta_risingexpensecoadoubleentryreport` - Expense entry
2. `rising_beta_risingincomecoadoubleentryreport` - Income entry

### **Phase 3: Report Generation**
Build reports from:
1. Aggregate transactions by account number
2. Group by account category (Assets, Liabilities, Revenue, Expenses)
3. Calculate balances for P&L and Balance Sheet

### **Phase 4: Old Template Support**
For comparison/backward compatibility:
1. `rising_beta_expensereportforpls` - Old expense data
2. `rising_beta_incomereportforpls` - Old income data

---

## Key Schema Fields for Demo Tasks

### **1. Enter Rent Payment**
**Schema**: `rising_beta_risingincomecoadoubleentryreport`
**Required Fields**:
- `Transaction_Amount` - Rent amount
- `Statement_Transaction_Date` - Payment date
- `Tenant_Or_Other_Payor` (FK) - Tenant
- `Property` (FK) - Property
- `Account_Debited` (FK) - Cash/Bank (1010)
- `Account_Credited` (FK) - Rental Income (4000)
- `Income_Type` - "Rental Income"

### **2. Enter Loan Proceeds**
**Schema**: `rising_beta_risingdoubleentrybookkeepingreport`
**Required Fields**:
- `Transaction_Amount` - Loan amount
- `Transaction_Date` - Receipt date
- `Account_Debited` (FK) - Cash/Bank (1010)
- `Account_Credited1` (FK) - Loan Payable (e.g., 2401 for Seed Loan #11635)
- `Description` - "Loan proceeds from [lender]"

### **3. Enter Expense Payment**
**Schema**: `rising_beta_risingexpensecoadoubleentryreport`
**Required Fields**:
- `Transaction_Amount` - Expense amount
- `Date_Paid` - Payment date
- `Payee` (FK) - Vendor
- `Property` (FK) - Property
- `Account_Debited` (FK) - Expense account (6000-7999)
- `Account_Credited1` (FK) - Cash/Bank (1010)
- `Expense_Type` (FK) - Expense category

### **4. Enter Loan Payment (Seed Commons)**
**Schema**: `rising_beta_risingdoubleentrybookkeepingreport`
**Required Fields**:
- `Transaction_Amount` - Payment amount
- `Transaction_Date` - Payment date
- `Payee` (FK) - Seed Commons
- `Account_Debited` (FK) - Loan Payable - SEED/BRED Loan #11635 (2401)
- `Account_Credited1` (FK) - Cash/Bank (1010)
- `Description` - "Loan payment to Seed Commons"

### **5. Generate 2025 P&L and Balance Sheet**

#### Old Template:
- Aggregate from: `rising_beta_expensereportforpls`, `rising_beta_incomereportforpls`
- Use formulas and manual calculations
- Cash-based accounting

#### New Template:
- Aggregate from: `rising_beta_risingexpensecoadoubleentryreport`, `rising_beta_risingincomecoadoubleentryreport`
- Group by: `Account_Category` from `rising_beta_risingchartofaccountsreport`
- Sum by: Account Number ranges
- Accrual-based accounting

**P&L Structure**:
- Revenue (4000-4999): Sum of all credit entries to revenue accounts
- Expenses (6000-7999): Sum of all debit entries to expense accounts
- Net Income = Revenue - Expenses

**Balance Sheet Structure**:
- Assets (1000-1999): Sum of asset account balances
- Liabilities (2000-2999): Sum of liability account balances
- Equity = Assets - Liabilities

---

## Data Flow for New System

```
User Entry Form
    ↓
Select Transaction Type (Rent/Expense/Loan)
    ↓
Fill Basic Info (Amount, Date, Property, Payee)
    ↓
[2x/COA Entry Section at Bottom]
    ↓
Select Debit Account from COA Dropdown
    ↓
Select Credit Account from COA Dropdown
    ↓
System Validates: Debit Amount = Credit Amount
    ↓
Save to rising_beta_risingdoubleentrybookkeepingreport
    ↓
Auto-update Account Balances
    ↓
Generate Reports (P&L, Balance Sheet)
```

---

## Migration Path: Old → New

### Current State:
- Old templates still in use for historical data
- New templates being implemented for new transactions
- Both methods generating same reports for comparison

### Future State:
- All transactions use new double-entry method
- Old templates maintained for historical reference
- New templates become primary reporting method

---

## Quick Reference: Essential Schemas

| Schema Name | Purpose | Priority |
|------------|---------|----------|
| `rising_beta_risingchartofaccountsreport` | COA master | **CRITICAL** |
| `rising_beta_risingdoubleentrybookkeepingreport` | Main transactions | **CRITICAL** |
| `rising_beta_risingexpensecoadoubleentryreport` | Expense entries | **HIGH** |
| `rising_beta_risingincomecoadoubleentryreport` | Income entries | **HIGH** |
| `rising_beta_properties` | Property reference | **HIGH** |
| `streetwell_payees` | Payee reference | **HIGH** |
| `rising_beta_expensetypes` | Expense categories | **MEDIUM** |
| `rising_beta_organizations` | Entity reference | **MEDIUM** |
| `rising_beta_expensereportforpls` | Old P&L expenses | **LOW** (legacy) |
| `rising_beta_incomereportforpls` | Old P&L income | **LOW** (legacy) |

---

*This guide provides the foundation for building the finance tools demo system. Start with the CRITICAL priority schemas and build outward.*
