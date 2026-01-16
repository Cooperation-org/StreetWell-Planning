# Zoho Creator Schema - Mermaid ERD

Generated from: `output\schema-complete.json`

## Options

- **Filter Application**: streetwell

## Diagram

```mermaid
erDiagram

    streetwell_accounts {
        string ID PK
        string SubAccount_Name
    }

    streetwell_actionitemsprogressreports {
        string ID PK
        string Progress_Report
        datetime Update_Date_Time
        date Action_Item_Due_Date
        string Action_item_assigned_to
        string GoalGoal_Notes
        string GoalStatus
        int Goal FK
    }

    streetwell_actionitemsprogressreports1 {
        string ID PK
        string Progress_Report
        datetime Update_Date_Time
        date Action_Item_Due_Date
        string Action_item_assigned_to
        int Goal FK
    }

    streetwell_affectedentitiessubformreport {
        string ID PK
        string Organization_Role
        int StreetWell_Ecosystem_Orgs FK
    }

    streetwell_appmetadatareport {
        string ID PK
        datetime Last_Manual_Refresh_Requested
        string Last_Automatic_Refresh_Initiated
    }

    streetwell_bankaccounts {
        string ID PK
        string Account_Category
        string New_Account_Description
        int New_Account_Number
    }

    streetwell_boauploadsreport {
        string ID PK
        string Address
        float Amount
        string Payee
        date Posted_Date
        string Reference_Number
        string Description
    }

    streetwell_calendars {
        string ID PK
        datetime Date_Added
        int Date_Day
        int Date_Month
        string Date_Year
        string Day_ID
        int Formatted
        string Day_of_Week
    }

    streetwell_checker {
        string ID PK
        int Income_or_Expense_Category FK
    }

    streetwell_clientscostcenters {
        string ID PK
        string Clients_Cost_Centers
    }

    streetwell_contactlogs {
        string ID PK
        datetime Added_Time
        string Contact
        datetime Date_Time
        string Notes
        int Organization FK
    }

    streetwell_contacts {
        string ID PK
        string Address
        string Name
        string Email
        string Organization
        string Phone_Number
        string Title
    }

    streetwell_copyofsubscriptionsbyentityreport {
        string ID PK
        float Amount
        string Product
        string Provider
        string Renewal_Date
        string Status
        string StreetWell
        string Subscription
        string Discount
    }

    streetwell_departmentorteamreport {
        string ID PK
        string Department_or_Team
    }

    streetwell_geographies {
        string ID PK
        string Geographies
    }

    streetwell_goalprogresssubformreport {
        string ID PK
        string Action_item_assigned_to
        datetime Added_Time
        datetime Modified_Time
        string Progress_Report
        date Action_Item_Due_Date
        string File_upload
        string GoalBeneficiary_or_Client
        string GoalGoal_Notes
        int Goal FK
    }

    streetwell_goalsandtacticskanban {
        string ID PK
        string Progress_Report
        int Goal FK
    }

    streetwell_goalsreport {
        string ID PK
        string Goal_Progress_Entries
        string Goal_or_Strategy
        string Department_or_Category
        date Due_Date
        string Goal_Notes
        string Goal_Team
        string Status
        int Success_Probablity
        int Goal_Manager FK
        int Beneficiary_or_Client FK
    }

    streetwell_humanbeings {
        string ID PK
        string Name
        string StreetWell_Ecosystem_Orgs
    }

    streetwell_incomeorexpensecategoriesreport {
        string ID PK
        string Income_or_Expense_Categories
    }

    streetwell_infoaccountingfinancefeatureport {
        string ID PK
        string Stakeholder
        string System_Feature
        string User_Story
    }

    streetwell_invoices {
        string ID PK
        float Amount
        string Accounting_Code
        string Approver
        datetime Created_At
        string Created_by_Email
        string Created_by_ID
        string Description
        date Due_Date
    }

    streetwell_journals {
        string ID PK
        datetime Date_Created
        string Entry_Type
        string Journal_ID
        string Ledger_ID
        string Account_Credited
        string Account_Debited
    }

    streetwell_leedsgeneralledgerreport {
        string ID PK
        string Account_Credited
        string Account_Credited_Text
        string Account_Debited
        string Account_Debited_Text
        string Client_Text
        date Date_Paid
        string Income_or_Expense
        string Our_Description
        int Clients_Cost_Centers FK
        int Income_or_Expense_Category FK
    }

    streetwell_menuaccountconfigurationtypes {
        string ID PK
        string Account_Configuration
        string Account_Type
        string Sub_category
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
    streetwell_affectedentitiessubformreport ||--|| streetwell_streetwellecosystemorgsreport : "Streetwell Ecosystem Orgs"
    streetwell_actionitemsprogressreports ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_actionitemsprogressreports1 ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_contactlogs ||--|| rising_beta_organizations : "Organization"
    streetwell_goalsreport ||--|| jobs_csv_clients : "Beneficiary Or Client"
    streetwell_resources ||--|| streetwell_servicelines : "Service Line Id"
    streetwell_streetwellstrategysettings ||--|| jobs_csv_clients : "Beneficiary Or Client"
    streetwell_swworkorderinvoices ||--|| jobs_csv_clients : "Client"
    streetwell_goalsandtacticskanban ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_goalprogresssubformreport ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_leedsgeneralledgerreport ||--|| streetwell_clientscostcenters : "Clients Cost Centers"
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
