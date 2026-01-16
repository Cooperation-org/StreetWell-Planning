# Streetwell - Part 1 - Mermaid ERD

**Application**: streetwell
**Entities**: 25 (showing 1-25 of 49) + 4 related entities from other applications
**Total Entities Shown**: 29
**Part**: 1 of 2
**Relationships**: 8

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    %% Related entities from hash-tag-task-manager
    hash_tag_task_manager_goalsstrategiesreport {
        string ID PK
        string Goal_or_Strategy
        string HashTags_search_terms_or_categories
        date Date_Assigned
        string Date_Completed
        date Date_Due
        string File_upload
        string Notes
        string People
    }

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

    streetwell_streetwellecosystemorgsreport {
        string ID PK
        int Auto_Number
        string Organization_Name
    }

    %% Relationships
    streetwell_affectedentitiessubformreport ||--|| streetwell_streetwellecosystemorgsreport : "Streetwell Ecosystem Orgs"
    streetwell_actionitemsprogressreports ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_actionitemsprogressreports1 ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_contactlogs ||--|| rising_beta_organizations : "Organization"
    streetwell_goalsreport ||--|| jobs_csv_clients : "Beneficiary Or Client"
    streetwell_goalsandtacticskanban ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_goalprogresssubformreport ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_leedsgeneralledgerreport ||--|| streetwell_clientscostcenters : "Clients Cost Centers"
```
