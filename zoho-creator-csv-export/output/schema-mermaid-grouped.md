# Zoho Creator Schema - Mermaid ERD

Generated from: `output\schema-complete.json`

## Options

- **Group By Application**: True
- **Max Entities**: 30

## Diagram

```mermaid
erDiagram

    %% Application: hash-tag-task-manager
    hash_tag_task_manager_actionitems {
        string ID PK
        string ActionUpdate
        datetime Date_Time_Updated
        string Date_Completed
        date Due_Date
        int Updated_by FK
    }

    hash_tag_task_manager_aug2025actionitemformreport {
        string ID PK
        string Action_Item
        string Assigned_To
        date Date_Assigned
        date Date_Due
        date Date_Completed
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string NOTES
    }

    hash_tag_task_manager_briannasopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string For_which_organization_s
        string HashTags_search_terms_or_categories
    }

    hash_tag_task_manager_davidsactionitems {
        string ID PK
        string ActionUpdate
        datetime Date_Time_Updated
        date Due_Date
        string Date_Completed
        int Updated_by FK
    }

    hash_tag_task_manager_davidsopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string File_upload
        string Task_Updates
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string Links
    }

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

    hash_tag_task_manager_hashtagssearchtermsorcategoriesreport {
        string ID PK
        string HashTag_or_Category
    }

    hash_tag_task_manager_miguelsactionitems {
        string ID PK
        string ActionUpdate
        string Assigned_To
        datetime Date_Time_Updated
        string Update_and_or_action_item
        date Due_Date
        string File_upload
        int Updated_by FK
        int ParentTask FK
    }

    hash_tag_task_manager_miguelsopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string For_which_organization_s
        string HashTags_search_terms_or_categories
    }

    hash_tag_task_manager_openactionitemsformreport {
        string ID PK
        string Action_Item
        string Assigned_To
        date Date_Assigned
        date Date_Due
        string Date_Completed
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string NOTES
    }

    hash_tag_task_manager_opengoalsstrategiesreport {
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

    hash_tag_task_manager_people {
        string ID PK
        string Name
    }

    hash_tag_task_manager_taskupdatingsubformreport {
        string ID PK
        string ActionUpdate
        string Assigned_To
        datetime Date_Time_Updated
        string Update_and_or_action_item
        date Due_Date
        string File_upload
        int Updated_by FK
    }

    hash_tag_task_manager_tysopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string File_upload
        string Task_Updates
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string Links
    }

    hash_tag_task_manager_yessysopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string For_which_organization_s
        string HashTags_search_terms_or_categories
    }

    %% Application: jobs-csv
    jobs_csv_aaronsopentodos {
        string ID PK
        string Date_Due
        string ToDo_Description
        string ToDo_Status
        string ToDoPriority
        int ToDoAssignedBy FK
        int Assigned_To FK
    }

    jobs_csv_accountreconciliationreport {
        string ID PK
        float AmountPaid
        string DatePaid
        float AmountBilled
        string CheckNumber
        string DateDue
        string Notes
        string Payment_Reconciliation_Date
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Account_used_to_pay FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_achpredictor {
        string ID PK
        float Amount_Paid
        string Date_field
        string Type_of_Payment
        string Check
        int JobID FK
        int Deposited_Into FK
        int Payment_Method FK
    }

    jobs_csv_activeemployees {
        string ID PK
        string Email
        string Employment_Status
        string Name
        string Wage_Salary_History
        string HireDate
        float Hourly_Wage
        string Participant_Impact_ID
    }

    jobs_csv_activesubcontractorsandcompliance {
        string ID PK
        bool Active
        string Corporate_or_Govt_Vendor_or_Payee
    }

    jobs_csv_adptimekeepingreport {
        string ID PK
        float Hours
        float Shift_Pay
        string Start_Time
        string Users
        string End_Time
        string Job_Number
    }

    jobs_csv_advanceapprovalform1report {
        string ID PK
        string Email
        string Requester
        float AmountRequested
        bool Is_this_advance_requested_as_a_draw_against_a_particular_subcontract_or_job
        string RequestDate
        float SubConBalance
        int JobID FK
    }

    jobs_csv_advancerepayments22nd {
        string ID PK
        float Amount_Approved
        string Issue_Date
        int SubContractor_Name FK
        int Employee_Name FK
        int What_Job_is_this_Draw_requested_for FK
    }

    jobs_csv_afs2023balancesheets {
        string ID PK
        string Account
        string Balance_Sheet_Date
        float Current_Balance
        string Entry_Type
    }

    jobs_csv_afs2023expensesforpl {
        string ID PK
        float AmountPaid
        string DatePaid
        float FinanceCharge
        float LateFee
        string Individual_1099_Payees
        string Principal_Payment1
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_afsaccountsreport {
        string ID PK
        bool AFS_Bank_Account
        string Account_Name
        string Added_Time
        bool Cash_Account
        bool Credit_Account
        string Account_Number
        string Obran_Chart_of_Accounts_Account_Number
    }

    jobs_csv_afsalltimesheets {
        string ID PK
        float Hourly_Rate
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        string EmployeeRating
        string JobNumberHiddenJobNumber
        string Job_Number
        int JobNumberHidden FK
        int Employee FK
        int Job_Number_Prop FK
    }

    jobs_csv_afsapforbalancesheet {
        string ID PK
        float AmountBilled
        string DateDue
        float PlannedPayAmount
        string AmountPaid
        string DatePaid
        string JobNumber
        int AFS_Staff_W2_Employees FK
        int Individual_1099_Payees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_afsninjacheckindownload {
        string ID PK
        string Date_Time
        string HOW
        string Did_you_share1
        string Fantastic_What_are_you_and_your_sponsor_working_on
        string Great_Tell_us_about_the_service_work_you_re_doing
        string Great_What_meeting_are_you_attending
        string So_fab_What_are_you_reading
        string Stepwork_is_the_best_What_Step_are_you_working_on
    }

    jobs_csv_afstimeclockapproval {
        string ID PK
        float Hourly_Rate
        string Time_In
        string Time_Out
        float Time_Worked
        string Time_In_Status
        string Time_Out_Status
        int Employee FK
        int Job_Number_Prop FK
    }

    %% Relationships
    hash_tag_task_manager_miguelsactionitems ||--|| jobs_csv_tasks : "Parenttask"
    jobs_csv_accountreconciliationreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_accountreconciliationreport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_accountreconciliationreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afstimeclockapproval ||--|| jobs_csv_employees : "Employee"
    jobs_csv_afs2023expensesforpl ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsalltimesheets ||--|| jobs_csv_employees : "Employee"
    jobs_csv_afsapforbalancesheet ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_afsapforbalancesheet ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afsapforbalancesheet ||--|| rising_beta_expensetypes : "Expense Type"
```
