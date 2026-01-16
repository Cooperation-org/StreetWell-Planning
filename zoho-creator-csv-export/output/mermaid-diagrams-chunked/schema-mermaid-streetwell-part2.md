# Streetwell - Part 2 - Mermaid ERD

**Application**: streetwell
**Entities**: 24 (showing 26-49 of 49) + 2 related entities from other applications
**Total Entities Shown**: 26
**Part**: 2 of 2
**Relationships**: 14

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    %% Related entities from jobs-csv
    jobs_csv_clients {
        string ID PK
        string Address
        int ClientID
        string Client_Since
        string Company_Name
        string Email
        string Phone_Number
    }

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    streetwell_menuaccountfunctions {
        string ID PK
        string Account_Type
        string Increase_Decrease
        string Transaction_Type
    }

    streetwell_menuinvoicestatuses {
        string ID PK
        string Description
        string Status
    }

    streetwell_menuledgerentrystatuses {
        string ID PK
        string Description
        string Status
    }

    streetwell_menuledgereventtypes {
        string ID PK
        string Bank_Related
        string Credit_Account
        string Debit_Account
        string Description
        string Ledger_Event
    }

    streetwell_ncbuploadsreport {
        string ID PK
        string Account_Credited
        float Amount
        string Description
        date Post_Date
        string Account_Debited
        string Check_or_Reference_Number
        string Income_Expense_Asset_or_Liability
        string Income_Expense_Type
        int Client FK
    }

    streetwell_nonfundraisinggoalsstrategiesreport {
        string ID PK
        string Goal_or_Strategy
        date Due_Date
        string Goal_Notes
        string Goal_Team
        string Status
        int Success_Probablity
        int Goal_Manager FK
        int Beneficiary_or_Client FK
    }

    streetwell_notes {
        string ID PK
        string Borrower_Details
        string Default_Interest_Rate
        string Governing_Law
        string Interest_Rate
        string Lender_Details
        date Loan_Agreement_Date
        float Loan_Amount
        string Loan_Term
    }

    streetwell_organizationtypes {
        string ID PK
        string Organization_Types
    }

    streetwell_payees {
        string ID PK
        string Payee_Vendor
    }

    streetwell_profiles {
        string ID PK
        string Email
        string Profile_ID
        string Access_Group
        string Bioregion
        string Display_Name
        string Emoji
        string External_Profile_Link
        string First_Name1
    }

    streetwell_relationships {
        string ID PK
        string Partner_Group
        string Relationship
        string Relationship_Type
        string Row_ID
        string CSV_Link
        datetime Report_End_Date
        datetime Report_Start_Date
    }

    streetwell_resources {
        string ID PK
        string Category
        string Description
        string Resource_ID
        string Tool_Name
        string Website
        string Privacy_Policy
        string Terms_of_Service
        int Service_Line_ID FK
    }

    streetwell_rolesandorganizationtypesreport {
        string ID PK
        string Role_or_Organization_Type
    }

    streetwell_servicelines {
        string ID PK
        string Additional_Features
        string Compliance_Standards
        string Contact_Point
        string Delivery_Method
        string Integration_Capabilities
        string Pricing_Model
        string SLA_Terms
        string Service_Line_Category
    }

    streetwell_sheet1report {
        string ID PK
        string Name
        string Organization
        string Contacts
        string Type_of_Investments_Made
    }

    streetwell_streetwellecosystemorgsreport {
        string ID PK
        int Auto_Number
        string Organization_Name
    }

    streetwell_streetwellstrategysettings {
        string ID PK
        string Goal_Progress_Entries
        string Goal_or_Strategy
        date Due_Date
        string Goal_Notes
        string Goal_Team
        string Status
        int Success_Probablity
        int Goal_Manager FK
        int Beneficiary_or_Client FK
    }

    streetwell_summarydata {
        string ID PK
        string Account_Type
    }

    streetwell_swledger2024plreport {
        string ID PK
        float Amount
        string Income_Expense_Asset_or_Liability
        date Transaction_Date
        string Description
        string Notes
        int Payee FK
        int Account_Credited FK
        int Account_Debited FK
        int Income_Expense_Type FK
        int Client FK
    }

    streetwell_swledger2024startingfreshreport {
        string ID PK
        datetime Added_Time
        float Amount
        bool Bill_this_expense_to_client
        string Description
        datetime Modified_Time
        date Transaction_Date
        string Books_Reconciliation
        string Bundled_Transaction_Amount
        int Payee FK
        int Client FK
        int Account_Credited FK
        int Income_Expense_Type FK
        int Account_Debited FK
    }

    streetwell_swledger2025plreport {
        string ID PK
        float Amount
        string Description
        date Transaction_Date
        string Income_Expense_Asset_or_Liability
        string Notes
        int Payee FK
        int Account_Credited FK
        int Account_Debited FK
        int Income_Expense_Type FK
        int Client FK
    }

    streetwell_swworkorderinvoices {
        string ID PK
        string Job_Identifier_Field
        string Project_Description_Scope_of_Work
        int Work_Order_Invoice_Number
        string Date_Client_Invoiced
        date Date_Work_Completed
        date Work_Approval_Date
        int Client FK
    }

    streetwell_toolcategories {
        string ID PK
        string Category_Name
        string Description
    }

    streetwell_transactioncategories {
        string ID PK
        string Transaction_Category
    }

    %% Relationships
    streetwell_resources ||--|| streetwell_servicelines : "Service Line Id"
    streetwell_streetwellstrategysettings ||--|| jobs_csv_clients : "Beneficiary Or Client"
    streetwell_swworkorderinvoices ||--|| jobs_csv_clients : "Client"
    streetwell_ncbuploadsreport ||--|| jobs_csv_clients : "Client"
    streetwell_nonfundraisinggoalsstrategiesreport ||--|| jobs_csv_clients : "Beneficiary Or Client"
    streetwell_swledger2024plreport ||--|| streetwell_payees : "Payee"
    streetwell_swledger2024plreport ||--|| rising_beta_expensetypes : "Income Expense Type"
    streetwell_swledger2024plreport ||--|| jobs_csv_clients : "Client"
    streetwell_swledger2024startingfreshreport ||--|| streetwell_payees : "Payee"
    streetwell_swledger2024startingfreshreport ||--|| jobs_csv_clients : "Client"
    streetwell_swledger2024startingfreshreport ||--|| rising_beta_expensetypes : "Income Expense Type"
    streetwell_swledger2025plreport ||--|| streetwell_payees : "Payee"
    streetwell_swledger2025plreport ||--|| rising_beta_expensetypes : "Income Expense Type"
    streetwell_swledger2025plreport ||--|| jobs_csv_clients : "Client"
```
