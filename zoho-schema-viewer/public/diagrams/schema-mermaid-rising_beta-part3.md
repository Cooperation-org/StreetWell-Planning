# Rising-Beta - Part 3 - Mermaid ERD

**Application**: rising-beta
**Entities**: 10 (showing 51-60 of 60) + 2 related entities from other applications
**Total Entities Shown**: 12
**Part**: 3 of 3
**Relationships**: 7

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    rising_beta_risingrenovationbvaprojectcosts {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Description
        string Renovation_Project_SubTask
        int Expense_Type FK
        int Property FK
    }

    rising_beta_securitydepositreportforbalancesheet {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        string Income_Type
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_seedloandisbursementtrackers {
        string ID PK
        date Date_Disbursed
        date Date_Requested
        float Disbursement_amount
        string Notes
        string Property
        string Purpose
        int Loan_Number FK
    }

    rising_beta_staffs {
        string ID PK
    }

    rising_beta_tenantinvoicingreport {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        string PropertyRisingAssetID
        date Statement_Transaction_Date
        int Tenant_Or_Other_Payor FK
    }

    rising_beta_todaysncbbalancereport {
        string ID PK
        float Current_Available_Balance
        datetime Date_Time
    }

    rising_beta_transactiondatestraighteningoutreport {
        string ID PK
        date Due_Date
        string Income_Type
        datetime Modified_Time
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        date Date_Posted
        string Unit_Suite
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_unreconciledrisingbillspaidbutnotcleared {
        string ID PK
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        string Description
        date Due_Date
        string Bundled_Payment_Amount
        string Date_Payment_Cleared
        string Property
        int Payee FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
    }

    rising_beta_wnada2025propertyexpenses {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Upload_Receipt
        string Description
        string PropertyAddress
        bool PropertyWNADA_2025_Grant_Property
        bool PropertyWNADA_Catchment_Property
        string Unit_Suite_AptNo
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_wnadafy2025grantrisingexpensetracker {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Upload_Receipt
        string Description
        string PropertyRisingAssetID
        bool PropertyWNADA_2025_Grant_Property
        bool PropertyWNADA_Catchment_Property
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    %% Related entities from streetwell
    streetwell_payees {
        string ID PK
        string Payee_Vendor
    }

    %% Relationships
    rising_beta_risingrenovationbvaprojectcosts ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_unreconciledrisingbillspaidbutnotcleared ||--|| streetwell_payees : "Payee"
    rising_beta_unreconciledrisingbillspaidbutnotcleared ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_wnada2025propertyexpenses ||--|| streetwell_payees : "Payee"
    rising_beta_wnada2025propertyexpenses ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_wnadafy2025grantrisingexpensetracker ||--|| streetwell_payees : "Payee"
    rising_beta_wnadafy2025grantrisingexpensetracker ||--|| rising_beta_expensetypes : "Expense Type"
```
