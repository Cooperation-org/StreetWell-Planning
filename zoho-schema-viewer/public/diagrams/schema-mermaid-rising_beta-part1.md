# Rising-Beta - Part 1 - Mermaid ERD

**Application**: rising-beta
**Entities**: 25 (showing 1-25 of 60) + 5 related entities from other applications
**Total Entities Shown**: 30
**Part**: 1 of 3
**Relationships**: 28

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    %% Related entities from jobs-csv
    jobs_csv_fields {
        string ID PK
        string Address
        string Email
        string Ethnicity
        string Name
        string Racial_Category
        string SSN
        bool USWork_Eligible
        string ADP_Glide_ID
    }

    jobs_csv_properties {
        string ID PK
        string City
        int Property_ID
        bool Rising_Property
        string State
        string Street_Name
        int Street_Number
        string Street_Type
        int Zip_Code
    }

    rising_beta_afsinvoicefixerreport {
        string ID PK
        float Balance_Due
        date Date_Paid
        string AFS_Invoice
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        date Date_Payment_Cleared
        date Due_Date
        int Payee FK
        int Property FK
    }

    rising_beta_afspaymentstorisingreconciliationreport {
        string ID PK
        float Amount_Paid
        string Income_Type
        datetime PropertyAdded_Time
        string Account_Debited_Or_Loan_Number
        string Account_Debited_Or_Loan_NumberEntity_Name
        date Date_Paid
        string Notes
        string Upload_Receipt_Statement_Here
        int Rising_Account_Credited FK
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_allentitynumbers {
        string ID PK
        string Entity_Identifier
        string Human_Beings_MultiSelect
        string OrganizationEntity_ID
        string OrganizationID
        int Organization FK
    }

    rising_beta_apafsinvoices {
        string ID PK
        string AFS_Invoice
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Cost_Center
        date Date_Paid
        string Description
        date Due_Date
        int Expense_Type FK
        int Property FK
    }

    rising_beta_appaymentsmadetoafs {
        string ID PK
        float Amount_Paid
        string Cost_Center
        date Date_Paid
        string Description
        string Retiring_Rising_Account_Debited
        int Payee FK
        int Account_Credited FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_apreportforbalancesheet {
        string ID PK
        float Amount_Due
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_archiveemployeeexpensereimbursementsd {
        string ID PK
        string Description
        float Amount_Paid
        date Date_Paid
        string Notes
        int Payee FK
        int Employee_Owed_Reimbursement FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_assetbaselinereportforperformanceanalysis {
        string ID PK
        string Address
        string Current_Status_for_RE_Models
        string RisingAssetID
        string Asset_Type_Simple
        string Current_or_Anticipated_1st_or_Only_Unit_Monthly_Rent_for_models
        string Current_or_Anticipated_2nd_Unit_Rent
        string Current_or_Anticipated_3rd_Unit_Rent
        date Purchase_Date
        int neighborhood FK
    }

    rising_beta_assetperformancedebitsreport {
        string ID PK
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        string Cost_Center
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_assetperformanceincomereport {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        date Billing_Period_End_Date
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_billsduenext30days {
        string ID PK
        datetime Added_Time
        float Amount_Due
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_bvaassetbaselinereport {
        string ID PK
        string Address
        bool MAHT_2024_Grant_Property
        string RisingAssetID
        bool Seed_Commons_GGRF_Grant_Property
        bool WNADA_2025_Grant_Property
        bool WNADA_Catchment_Property
        string Asset_Type_Simple
        date Purchase_Date
    }

    rising_beta_dec312023apreport {
        string ID PK
        string AFS_Invoice
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Cost_Center
        string Description
        date Due_Date
        int Payee FK
        int Entity_Accounts_TEST_MULTI_FIELD FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
        int Account_Credited FK
    }

    rising_beta_employeeexpensereimbursementsdue {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Description
        float Balance_Due
        string Date_Rising_Reimbursed_Employee
        int Payee FK
        int Employee_Owed_Reimbursement FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_entityaccountsreport {
        string ID PK
        string Entity_Indentifier_Test_MULTI
        string Entity_NameID
        string EntityAccountIdentifier
        int Entity_Name FK
    }

    rising_beta_expensereportforpls {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Upload_Receipt
        string Cost_Center
        string Description
        string Notes
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    rising_beta_historicalincomedatafor20242035proforma {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        date Due_Date
        string Income_Type
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_historicdatafor20242033proforma {
        string ID PK
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        string Cost_Center
        string Description
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_humanbeings {
        string ID PK
        string Address
        string EntityNumberEntryLinkingForm
        string Name
        string Roles
        string Email
        string Phone_Number
    }

    rising_beta_incomedataforanalyses {
        string ID PK
        float Amount_Paid
        string Description
        string Income_Type
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        float Bundled_Invoice_Amount
        date Date_Paid
        date Date_Posted
        int Property FK
    }

    rising_beta_incomereportforpls {
        string ID PK
        float Amount_Due
        float Amount_Paid
        string Description
        string Income_Type
        date Statement_Transaction_Date
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Account_Credited FK
        int Account_Debited FK
        int Property FK
    }

    rising_beta_leasedetailsubformreport {
        string ID PK
        date Lease_End_Date
        date Lease_Start_Date
        float Monthly_Rent
        string Tenant_Move_out_Date
        string Upload_Lease
        int Properties FK
        int Tenant FK
    }

    rising_beta_mahtexpensereport {
        string ID PK
        float Amount_Due
        float Amount_Paid
        string Cost_Center
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_miguelsrisingdoubleentrybookkeepingreport {
        string ID PK
        datetime Added_Time
        float Amount_Paid
        float Balance_Due
        date Date_Paid
        float Transaction_Amount
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        string Cost_Center
        int Payee FK
        int Account_Debited FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_neighborhoods {
        string ID PK
        string Baltimore_Neighborhood
    }

    rising_beta_organizations {
        string ID PK
        string Address
        string Entity_IDID
        string OrganizationRoles
        string Organization_Name
        string Email
        string Phone_Number
        int Entity_ID FK
    }

    %% Related entities from streetwell
    streetwell_payees {
        string ID PK
        string Payee_Vendor
    }

    %% Relationships
    rising_beta_afsinvoicefixerreport ||--|| streetwell_payees : "Payee"
    rising_beta_allentitynumbers ||--|| rising_beta_organizations : "Organization"
    rising_beta_archiveemployeeexpensereimbursementsd ||--|| streetwell_payees : "Payee"
    rising_beta_archiveemployeeexpensereimbursementsd ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_apafsinvoices ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_appaymentsmadetoafs ||--|| streetwell_payees : "Payee"
    rising_beta_appaymentsmadetoafs ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_apreportforbalancesheet ||--|| streetwell_payees : "Payee"
    rising_beta_apreportforbalancesheet ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_assetbaselinereportforperformanceanalysis ||--|| rising_beta_neighborhoods : "Neighborhood"
    rising_beta_assetperformancedebitsreport ||--|| streetwell_payees : "Payee"
    rising_beta_assetperformancedebitsreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_billsduenext30days ||--|| streetwell_payees : "Payee"
    rising_beta_billsduenext30days ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_dec312023apreport ||--|| streetwell_payees : "Payee"
    rising_beta_dec312023apreport ||--|| jobs_csv_fields : "Entity Accounts Test Multi Field"
    rising_beta_dec312023apreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_employeeexpensereimbursementsdue ||--|| streetwell_payees : "Payee"
    rising_beta_employeeexpensereimbursementsdue ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_expensereportforpls ||--|| streetwell_payees : "Payee"
    rising_beta_expensereportforpls ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_historicdatafor20242033proforma ||--|| streetwell_payees : "Payee"
    rising_beta_historicdatafor20242033proforma ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_leasedetailsubformreport ||--|| jobs_csv_properties : "Properties"
    rising_beta_mahtexpensereport ||--|| streetwell_payees : "Payee"
    rising_beta_mahtexpensereport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_miguelsrisingdoubleentrybookkeepingreport ||--|| streetwell_payees : "Payee"
    rising_beta_miguelsrisingdoubleentrybookkeepingreport ||--|| rising_beta_expensetypes : "Expense Type"
```
