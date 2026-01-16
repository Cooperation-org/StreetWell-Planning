# Zoho Creator Schema - Combined Mermaid ERD (All Chunks)

This file contains all chunked diagrams combined into one Mermaid code block.

**Total Applications**: 5
**Total Diagram Files Combined**: 19

## Combined Diagram

```mermaid
erDiagram

    %% ========================================
    %% Application: hash-tag-task-manager
    %% ========================================

    %% --- schema-mermaid-hash_tag_task_manager.md ---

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
    %% Relationships
    hash_tag_task_manager_miguelsactionitems ||--|| jobs_csv_tasks : "Parenttask"


    %% ========================================
    %% Application: jobs-csv
    %% ========================================

    %% --- Part 2 of 12 (schema-mermaid-jobs_csv-part1.md) ---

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
    jobs_csv_accountsreconcilopenchecks {
        string ID PK
        float AmountPaid
        string DatePaid
        string AFS_Staff_W2_Employees
        float AmountBilled
        string CheckNumber
        string Individual_1099_Payees
        int Account_used_to_pay FK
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
    jobs_csv_afsaropeninvoicesreport {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Status
        string Total_Payments_Received
        int Client1 FK
        int Property FK
    }
    jobs_csv_afsbctreconciliation {
        string ID PK
        float AmountPaid
        string DatePaid
        string AFS_Staff_W2_Employees
        string CheckNumber
        string Individual_1099_Payees
        int Payee_Corp_Govt FK
    }
    jobs_csv_afschartofaccountsreport {
        string ID PK
        string Account_Category
        string Account_Description
        int Account_Number
    }
    jobs_csv_afsexpensesreportforpl {
        string ID PK
        float AmountPaid
        string DatePaid
        float LateFee
        float FinanceCharge
        float Principal_Payment1
        int Individual_1099_Payees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_afsincomereportforpl {
        string ID PK
        float Amount_Paid
        string Date_field
        string Deposited_IntoAccount_Name
        string JobIDClient1
        string JobIDJob_Category
        int JobID FK
    }
    jobs_csv_afsjobsglideexportreport {
        string ID PK
        string Anticipated_Payment_Date
        string JobIdentifierField
        string JobNumber
        string Job_Category
        bool Post_to_Job_Site
        string Status
        float Total_Budget_Cap
        float AFS_Price
        int Squadron_Leader FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_afsl2lrecoverycheckins {
        string ID PK
        string Added_User
        string Date_Time
        string HOW
    }
    jobs_csv_afsmtreconciliation {
        string ID PK
        float AmountBilled
        string CheckNumber
        string DateDue
        string AFS_Staff_W2_Employees
        float AmountPaid
        string DatePaid
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_afsncbreconciliationopenchecksandcharges {
        string ID PK
        string Added_Time
        int ID1
        bool Split_Bill
        string AFS_Staff_W2_Employees
        float AmountBilled
        float AmountPaid
        string CheckNumber
        string DateDue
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
    jobs_csv_afspandlbills {
        string ID PK
        float AmountPaid
        string DatePaid
        bool RisingPL
        float FinanceCharge
        float Interest_Plus_Fees
        float LateFee
        float Mortgage_Escrow_Payment
        string Principal_Payment1
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int JobNumber FK
    }
    %% Relationships
    jobs_csv_accountreconciliationreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_accountreconciliationreport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_accountreconciliationreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afs2023expensesforpl ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsalltimesheets ||--|| jobs_csv_employees : "Employee"
    jobs_csv_afsapforbalancesheet ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_afsapforbalancesheet ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afsapforbalancesheet ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsexpensesreportforpl ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afsexpensesreportforpl ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsmtreconciliation ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsncbreconciliationopenchecksandcharges ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afspandlbills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afspandlbills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_afspandlbills ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 3 of 12 (schema-mermaid-jobs_csv-part2.md) ---

    jobs_csv_afspaymentstolidzloanbalance {
        string ID PK
        float AmountPaid
        string DatePaid
        string Notes
        int Job_NumID2022 FK
    }
    jobs_csv_afspaymentstorisingreconciliationreport {
        string ID PK
        string CheckNumber
        string Description
        string Job_NumID2022Added_Time
        string Job_NumID2022Property
        float AmountPaid
        string DatePaid
        float Full_payment_amount
        string Notes
        int Expense_Type FK
        int Job_NumID2022 FK
    }
    jobs_csv_afssimplecollectionsreport {
        string ID PK
        int JobID
        string Job_Category
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        int Contact FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_afsstaffimpactdata {
        string ID PK
        bool Are_you_a_Veteran
        string Employment_Status
        string Ethnicity
        bool Felony
        bool History_of_Incarceration
        bool Homeless_or_History_of_Homelessness
        bool Housing_has_been_temporary_at_some_point_in_the_past_year_By_temporary_we_mean_without_a_fixed_reg
        string Name
    }
    jobs_csv_afssubcontractors {
        string ID PK
        int Subcontractor_ID
        string Corporate_Subcontractors
        int Individual_Subcontractors FK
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
    jobs_csv_afsvehicles {
        string ID PK
        string Make
        string Model
        int Model_Year
        string Nickname
    }
    jobs_csv_afswnadafy2025granttrackerreport {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string Job_NumID2022BvA_Tracking_Code
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_allincome {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDJobNumber
        string JobIDJob_Category
    }
    jobs_csv_allrisingpropsallinvoicesduefromafs {
        string ID PK
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Property_Single_Line
        string Status
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
    }
    jobs_csv_alltasks {
        string ID PK
        float AFS_Price_Subtable
        float SubContract_Price_Budget_Cap
        int TaskID
        string Task_Description
        string Date_Task_Completed
        string JobIDBvA_Tracking_Code
        string JobIDProperty
        string JobIDProperty_Single_Line
        int JobID FK
    }
    jobs_csv_apallbills {
        string ID PK
        float AmountPaid
        string DatePaid
        bool RisingPL
        bool duplicate
        string Notes
        string RisingPropertyCostCenterBills
        string Rising_Address_No
        string Spending_Usage_Notes
        int Expense_Type FK
    }
    jobs_csv_apallbills1 {
        string ID PK
        string Added_Time
        float AmountPaid
        string DatePaid
        string Job_NumID2022Property
        float Transaction_Amount
        float AmountBilled
        string DateDue
        string Description
        int Account_Credited1 FK
        int Expense_Type FK
        int Job_NumID2022 FK
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
    }
    jobs_csv_apallopenbills {
        string ID PK
        float AmountBilled
        string DateDue
        string Job_NumID2022Property
        float PlannedPayAmount
        string PlannedPayDate
        string AmountPaid
        string CheckNumber
        string DatePaid
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_appastduebills {
        string ID PK
        float AmountBilled
        bool AutoDeduct
        string DateDue
        float PlannedPayAmount
        string PlannedPayDate
        string AmountPaid
        string CheckNumber
        string DatePaid
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_approjecteddebits06days {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        string AFS_Staff_W2_Employees
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_approjecteddebits1420days {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        string AFS_Staff_W2_Employees
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_approjecteddebits2127days {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        string AFS_Staff_W2_Employees
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_approjecteddebits2834days {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        string AFS_Staff_W2_Employees
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_approjecteddebits713days {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        string AFS_Staff_W2_Employees
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_archivedexpenseform {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string NONAFS_Individual_List
        string W2_Employee_List
        int Job_Number_Test FK
        int Employee_owed_reimbursement_for_this_expense FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_arclientpaymentssubform3report {
        string ID PK
        float Amount_Paid
        string Date_field
        string Job_Category
        string Notes
        string Type_of_Payment
        string Check
        int Deposited_Into FK
        int Payment_Method FK
    }
    jobs_csv_arinvoices1924dayspastdue {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        int JobID
        string Anticipated_Payment_Amount
        int Client1 FK
        int Property FK
    }
    jobs_csv_arinvoices2530dayspastdue {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        int JobID
        string Anticipated_Payment_Amount
        string Anticipated_Payment_Date
        int Client1 FK
        int Property FK
    }
    jobs_csv_arinvoices3160dayspastdue {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        int JobID
        string Anticipated_Payment_Amount
        int Client1 FK
        int Property FK
    }
    %% Relationships
    jobs_csv_afstimeclockapproval ||--|| jobs_csv_employees : "Employee"
    jobs_csv_afspaymentstorisingreconciliationreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afssimplecollectionsreport ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_afswnadafy2025granttrackerreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_apallbills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_apallbills1 ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_apallbills1 ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_apallbills1 ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_apallopenbills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_apallopenbills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_apallopenbills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_appastduebills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_appastduebills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_approjecteddebits06days ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_approjecteddebits1420days ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_approjecteddebits2127days ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_approjecteddebits2834days ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_approjecteddebits713days ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 4 of 12 (schema-mermaid-jobs_csv-part3.md) ---

    jobs_csv_aropeninvoicesandcollections {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Generate_Forms
        int JobID
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Property_Single_Line
        int Client1 FK
        int Property FK
    }
    jobs_csv_arpaymentsreceivedfromrising {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDAdded_Time
        string JobIDClient1
        string JobIDJobIdentifierField
        string JobIDJobNumber
        string JobIDProperty
        string Job_Category
        int Deposited_Into FK
    }
    jobs_csv_arrisingopeninvoices {
        string ID PK
        float AFS_Price
        float Balance_Due
        string JobIdentifierField
        string JobNumber
        string Status
        string Date_Invoiced1
        string Service_Unit
        float Total_Payments_Received
        int Client1 FK
        int Property FK
    }
    jobs_csv_auditexpensecategoriesreport {
        string ID PK
        string Audit_Expense_Categories
    }
    jobs_csv_availableworkorders {
        string ID PK
        string JobIdentifierField
        string JobNumber
        string Job_Category
        bool Post_to_Job_Site
        string Tasks_Subform
        float Total_Budget_Cap
        int Property FK
    }
    jobs_csv_baltimoreproperties {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        bool JobNumberHiddenRising_Renovation_Large_Project_No_Invoice_Work_Order
        bool Job_Number_PropAFS_to_Rising_Invoice_Property_Maintenance_Only
        int Employee FK
        int JobNumberHidden FK
    }
    jobs_csv_baltimorepropertybills {
        string ID PK
        float AmountPaid
        string DatePaid
        string EntryType
        string JobNumber
        int AFS_Staff_W2_Employees FK
        int Individual_1099_Payees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_baltimorepropertybills1 {
        string ID PK
        float AmountPaid
        string DatePaid
        bool RisingPL
        string JobNumberProperty
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_baltpropertiesbillsezreport {
        string ID PK
        float AmountPaid
        string DatePaid
        bool RisingPL
        float Interest_Plus_Fees
        string JobNumberProperty_Single_Line
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_baltpropertiesexpenseezreport {
        string ID PK
        float Amount
        string Date_Incurred
        string Job_Number_TestProperty
        string Month_Year_Paid
        bool RisingPL
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_baltprops231528003504renovationlabor {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        string JobNumberHiddenProperty
        int Employee FK
        int JobNumberHidden FK
    }
    jobs_csv_baltpropspayrollezreport {
        string ID PK
        string JobNumberHiddenProperty_Single_Line
        string JobNumberHiddenService_Unit
        float Pay_for_this_shift
        bool Rising_Hours
        string Time_In
        string Job_Number
        string Job_Number_Prop
        int JobNumberHidden FK
    }
    jobs_csv_baltrenobills {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string SubTask_Number_Project_Plan_BudgetSUBTask_Expense_Super_Category
        string Upload_copy_of_invoice_receipt_or_statement
        int Individual_1099_Payees FK
        int SubTask_Number_Project_Plan_Budget FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_bctopenpaidexpensereconciliationreport {
        string ID PK
        float Amount
        string Date_Incurred
        string NONAFS_Individual_List
        string W2_Employee_List
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_bidbuilderallbidsreport {
        string ID PK
        float SubContract_Price
        string Task_Description
        string Task_SubCategory
        int Task_Category1 FK
        int Property FK
    }
    jobs_csv_billentryallfieldsforexport {
        string ID PK
        float AmountPaid
        bool AutoDeduct
        string DatePaid
        int ID1
        string Payee_Type
        float AmountBilled
        string CheckNumber
        string DateDue
        int Expense_Type FK
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Account_used_to_pay FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_billpayingschedule {
        string ID PK
        string Expense_Type_calfield
        int ID1
        string PlannedPayDate
        string Payee_Single_Line
        string Payee_Single_Linerawdata
        int Expense_Type FK
    }
    jobs_csv_bills2023bvaanalyzer {
        string ID PK
        float AmountPaid
        string DatePaid
        string Job_NumID2022JobNumber
        float Interest_Plus_Fees
        int Expense_Type FK
        int Job_NumID2022 FK
    }
    jobs_csv_billsbvaanalyzer {
        string ID PK
        float AmountPaid
        string DatePaid
        string Job_NumID2022JobNumber
        float Interest_Plus_Fees
        string Job_NumID2022BvA_Tracking_Code
        string Notes
        string SubTask_Number_Project_Plan_BudgetSUBTask_Expense_Super_Category
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int SubTask_Number_Project_Plan_Budget FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_billsemployeeexpensereimbursements {
        string ID PK
        string Added_Time
        float AmountPaid
        string DatePaid
        string Modified_Time
        string Employee_who_covered_this_expense_with_personal_funds
        string ReimburseDate
        int Account_used_to_pay FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_billsthrutomorrow {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        string AFS_Staff_W2_Employees
        string Individual_1099_Payees
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_budgetpeekerreport {
        string ID PK
        string dateFrom
        string dateTo
        string jobNumber
        string ADP_Labor_End
        int ADP_Labor_Records
        string ADP_Labor_Start
        string ADP_Workers
        string All_Workers
    }
    jobs_csv_cashadvancerequests {
        string ID PK
        float Amount_Requested
        string Is_Cash_Advance_Being_Requested_by_a_1099_or_W2
        bool Is_this_advance_requested_as_a_draw_against_a_particular_subcontract_or_job
        string RequestDate
        string What_Job_is_this_Draw_requested_for
        int SubContractor_Name FK
        int Employee_Name FK
    }
    jobs_csv_clients {
        string ID PK
        string Address
        int ClientID
        string Client_Since
        string Company_Name
        string Email
        string Phone_Number
    }
    jobs_csv_closedadvances {
        string ID PK
        float Amount_Approved
        string Issue_Date
        float Remaining_Balance_Owed
        string RequestDate
        float Total_Repayments
        float Amount_Requested
        string CheckNo
        string Notes
        int SubContractor_Name FK
        int Employee_Name FK
    }
    %% Relationships
    jobs_csv_baltimoreproperties ||--|| jobs_csv_employees : "Employee"
    jobs_csv_baltimorepropertybills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_baltimorepropertybills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_baltimorepropertybills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_baltimorepropertybills1 ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_baltpropertiesbillsezreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_baltpropertiesexpenseezreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_baltprops231528003504renovationlabor ||--|| jobs_csv_employees : "Employee"
    jobs_csv_baltrenobills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_baltrenobills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_bctopenpaidexpensereconciliationreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_bills2023bvaanalyzer ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_billsbvaanalyzer ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_billsbvaanalyzer ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_billsbvaanalyzer ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_billsemployeeexpensereimbursements ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_billsthrutomorrow ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_billentryallfieldsforexport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_billentryallfieldsforexport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_billentryallfieldsforexport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_billpayingschedule ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 5 of 12 (schema-mermaid-jobs_csv-part4.md) ---

    jobs_csv_cmsup {
        string ID PK
        float Amount_Paid
        string Date_field
        float JobIDAFS_Price
        string JobIDClient1
        string JobIDDate_Approved
        string JobIDDate_Invoiced1
        string JobIDJobNumber
        string JobIDJob_Category
    }
    jobs_csv_contacts {
        string ID PK
        int ContactID
        string Email
        string Lead_source
        string Name
        string Cell_Phone
        string Office_Phone
        int Company FK
    }
    jobs_csv_copyof20202021baltimorepropertybills {
        string ID PK
        float AmountPaid
        string DatePaid
        bool duplicate
        string Job_NumID2022Property
        string Upload_copy_of_invoice_receipt_or_statement
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_copyof2021afspandlbills {
        string ID PK
        float AmountPaid
        string DatePaid
        int ID1
        int Job_NumID2022JobID
        string Job_NumID2022JobNumber
        string Job_NumID2022Property
        string Job_NumID2022Property_Single_Line
        float LateFee
        int Expense_Type FK
        int Job_NumID2022 FK
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_copyofclientpaymentsreport {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDJob_Category
        string JobIDProperty
        string Job_Category
        string Receipt
        int Deposited_Into FK
        int Payment_Method FK
    }
    jobs_csv_copyofsilopannadailylog {
        string ID PK
        string Daily_Log_Entry
        string Entry_Date_Time
        int Reported_by FK
        int Which_Job1 FK
    }
    jobs_csv_copyofwmsu2020q4invoicing {
        string ID PK
        float Balance_Due
        string Date_Invoiced1
        string JobIdentifierField
        string JobNumber
        string Job_Category
        int Property FK
    }
    jobs_csv_corpgovtpayees {
        string ID PK
        bool Active
        int VendorPayee_ID
        string APR
        string Corporate_or_Govt_Vendor_or_Payee
        string Notes
    }
    jobs_csv_creditaccountavailablebalances {
        string ID PK
        float APR
        float CreditLimit
        string DateDue
        string StatementDate
        string AvailableBalance
        string CurrentBalance
        string Percent_of_Credit_Limit_Used
        string Who_Has_This_Card
        int Payee_Corp_Govt FK
    }
    jobs_csv_creditcarduseanalysis {
        string ID PK
        float AmountBilled
        float FinanceCharge
        string StatementDate
        string BillingPeriodEnd
        string BillingPeriodStart
        float CurrentBalance
        string EntryType
        float LateFee
        int Payee_Corp_Govt FK
    }
    jobs_csv_currentdebtscoring {
        string ID PK
        float APR
        float AmountBilled
        string DateDue
        float LateFee
        float PlannedPayAmount
        string AFS_Staff_W2_Employees
        string CurrentBalance
        string DatePaid
        int Payee_Corp_Govt FK
    }
    jobs_csv_currentdebtscoringstreamlinedreport {
        string ID PK
        float APR
        float CreditLimit
        string StatementDate
        string AvailableBalance
        string CurrentBalance
        float FinanceCharge
        string Percent_of_Credit_Limit_Used
        float StatementBalance
        int Payee_Corp_Govt FK
    }
    jobs_csv_currentortargetedafssubcontractors {
        string ID PK
        string Phone_Number
        string Corporate_or_Govt_Vendor_or_Payee
        string Email
    }
    jobs_csv_currentstaff {
        string ID PK
        string Email
        string Employment_Status
        string Name
        string Salary_Frequency
        string Title
        string ADP_Glide_ID
        string CellPhoneTextNo
        string Department
    }
    jobs_csv_davidsbillsreport {
        string ID PK
        float AmountPaid
        string DatePaid
        string Job_NumID2022Property
        string Job_NumID2022Property_Single_Line
        string Description
        string Job_NumID2022BvA_Tracking_Code
        string Notes
        string RisingAssetID
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_davidssubtaskreconciler {
        string ID PK
        int JobID
        string Tasks_Subform
        int Property FK
    }
    jobs_csv_dayemployeeschedulerequests {
        string ID PK
        string Please_enter_your_request_here
        string I_am_requesting
        string I_would_like_off_from
        string Login_User_Name
        string On_this_date
        string to
    }
    jobs_csv_debtscorearchive {
        string ID PK
        string DateDue
        float LateFee
        string StatementDate
        string AFS_Staff_W2_Employees
        string DatePaid
        float FinanceCharge
        string Individual_1099_Payees
        float StatementBalance
        int Payee_Corp_Govt FK
    }
    jobs_csv_debtserviceanalysis {
        string ID PK
        string DatePaid
        float LateFee
        float FinanceCharge
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_debtserviceanalysisreport {
        string ID PK
        float AmountPaid
        string DatePaid
        float LateFee
        string StatementDate
        float AmountBilled
        string CurrentBalance
        string DateDue
        string EntryType
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_dec312023afsarforyearendbalancesheet {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Status
        float Total_Payments_Received
        int Client1 FK
        int Property FK
    }
    jobs_csv_disbursementsfromlidzloantoafs {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string Notes
        int JobID FK
    }
    jobs_csv_draftemployeeexpensereportingformreport {
        string ID PK
        float Amount
        string Date_Expense_Incurred
        string Description_of_Purchase
        string PaymentMethod
        string Vendor_Store_Name
        string Upload_Receipt_Photo_Here
        int Job_Number FK
    }
    jobs_csv_employeeadvances {
        string ID PK
        float AmountPaid
        string DatePaid
        string Individual_1099_Payees
        string Notes
        int AFS_Staff_W2_Employees FK
        int Account_used_to_pay FK
    }
    jobs_csv_employeedatareport {
        string ID PK
        string BillingPeriodEnd
        string BillingPeriodStart
        float AmountPaid
        string CheckNumber
        string DatePaid
        int AFS_Staff_W2_Employees FK
    }
    %% Relationships
    jobs_csv_copyof20202021baltimorepropertybills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_copyof2021afspandlbills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_copyof2021afspandlbills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_copyof2021afspandlbills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_davidsbillsreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_davidsbillsreport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_davidsbillsreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_debtserviceanalysis ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_debtserviceanalysisreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_employeeadvances ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_employeedatareport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"

    %% --- Part 6 of 12 (schema-mermaid-jobs_csv-part5.md) ---

    jobs_csv_employeedirectory {
        string ID PK
        string CellPhoneTextNo
        string Email
        string HireDate
        string Name
        string Title
        string W2_or_1099
        string ADP_Glide_ID
        string Department
    }
    jobs_csv_employeeraisetrackingreport {
        string ID PK
        string StaffName
        string Confirm_Date
        float New_or_Starting_Wage
        string StaffADP_Glide_ID
    }
    jobs_csv_employeeratings {
        string ID PK
        string EmployeeRating
        string SupervisorComments
        int Staff FK
    }
    jobs_csv_employeereimbursementsarchive {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string Payee_Corp_Govt
        string ReimburseDate
        int Employee_who_covered_this_expense_with_personal_funds FK
    }
    jobs_csv_employeereimbursementsdueforap {
        string ID PK
        float AmountPaid
        string DatePaid
        string Employee_who_covered_this_expense_with_personal_funds
        string Notes
        string ReimburseDate
        int Account_used_to_pay FK
        int Job_NumID2022 FK
    }
    jobs_csv_employees {
        string ID PK
        string Name
        string HireDate
    }
    jobs_csv_employeescurrentlypunchedin {
        string ID PK
        string Time_In
        int Job_Number_Prop FK
        int Employee FK
    }
    jobs_csv_expenseaudit {
        string ID PK
        float AmountPaid
        string DatePaid
        float LateFee
        string Description
        float FinanceCharge
        float Interest_Plus_Fees
        string Notes
        string RisingAssetID
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Audit_Expense_Categories FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_expenseauditreportpre2022expenseform {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string Fees
        string Interest_Payment
        string Interest_Plus_Fees
        string NONAFS_Individual_List
        string NOTES
        int Audit_Expense_Categories FK
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_expensedetail {
        string ID PK
        float AmountPaid
        string DatePaid
        string CheckNumber
        float FinanceCharge
        string JobNumber
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Account_used_to_pay FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_expensereconciliationexpenseform {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string AFS_Account_Used_for_this_Expense
        string Check_Number
        string NONAFS_Individual_List
        string NOTES
        string W2_Employee_List
        int Job_Number_Test FK
        int Expense_Type FK
        int Employee_owed_reimbursement_for_this_expense FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_expenseslist {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string How_was_this_expense_paid_for
        string Job_Number_TestJobNumber
        string Job_Number_TestProperty_Single_Line
        bool RisingPL
        bool duplicate
        int Expense_Type FK
        int Employee_owed_reimbursement_for_this_expense FK
        int Corporate_Govt_Payee_List FK
        int Job_Number_Test FK
    }
    jobs_csv_expensetypes1 {
        string ID PK
        string Expense_Type
        int Expense_Type_ID
    }
    jobs_csv_ezpre2022expensereport {
        string ID PK
        float Amount
        string Date_Incurred
        int Job_Number_TestJobID
        string Job_Number_TestJobNumber
        string Job_Number_TestProperty
        string Job_Number_TestProperty_Single_Line
        bool RisingPL
        string Rising_Property_Cost_Center_Expenses
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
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
    jobs_csv_fieldsupportrequests {
        string ID PK
        string Entry_Date_Time
        string Request_Status
        string Date_and_Time_Support_Needed
        string Request_Support_from_Office
        string Support_Request_Details
        string Total_Amount_Requested_or_Estimated_Cost_of_Materials
        int Which_Job1 FK
        int Reported_by FK
    }
    jobs_csv_formandreportchooserreport {
        string ID PK
        int Auto_Number
        string Form_or_Report
    }
    jobs_csv_gissellesopentodos {
        string ID PK
        string Date_Due
        string ToDoPriority
        string ToDo_Description
        string ToDo_Status
        string ToDoType
        int ToDoAssignedBy FK
        int Assigned_To FK
    }
    jobs_csv_glidetimekeeping2024archivereport {
        string ID PK
        float Hours
        string Job_Number
        float Shift_wage
        string Users
        float Wage
        string Budget_Tracker
        string End_time
        string Start_time
    }
    jobs_csv_grantexpensereconcilingreport {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string Grants_linked_to_this_expense
        string Job_NumID2022BvA_Tracking_Code
        string RisingAssetIDWNADA_2025_Grant_Property
        string Rising_Address_NoWNADA_2025_Grant_Property
        int Individual_1099_Payees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_hdlowesbillsforseedaudit {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        float AmountBilled
        string DateDue
        string Individual_1099_Payees
        int RisingAssetID FK
        int Account_used_to_pay FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_hilldaleavebillsandcarryingcosts {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string Notes
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int Job_NumID2022 FK
    }
    jobs_csv_hilldaledrawxsupercategoryreport {
        string ID PK
        string Cost_Description
        string DrawwNoJobNoPropAddr
        int SUBTask_Number
        float Total_Cost_Budgeted
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_hilldaleprojectkanban {
        string ID PK
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        int Task_Number
        float Total_Budgeted_Task_Cost
    }
    jobs_csv_hilldaleprojectplannerreport {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        string Well
    }
    %% Relationships
    jobs_csv_employeeratings ||--|| jobs_csv_staffs : "Staff"
    jobs_csv_expenseslist ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_employeescurrentlypunchedin ||--|| jobs_csv_employees : "Employee"
    jobs_csv_expenseaudit ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_expenseaudit ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_expenseaudit ||--|| jobs_csv_auditexpensecategoriesreport : "Audit Expense Categories"
    jobs_csv_expenseaudit ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_expenseauditreportpre2022expenseform ||--|| jobs_csv_auditexpensecategoriesreport : "Audit Expense Categories"
    jobs_csv_expenseauditreportpre2022expenseform ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_expensedetail ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_expensedetail ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_expensedetail ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_expensereconciliationexpenseform ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_ezpre2022expensereport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_grantexpensereconcilingreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_grantexpensereconcilingreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_hilldaleavebillsandcarryingcosts ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 7 of 12 (schema-mermaid-jobs_csv-part6.md) ---

    jobs_csv_hilldaleprojectplannerreport1 {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
    }
    jobs_csv_hilldaleprojectplannerreport2 {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
    }
    jobs_csv_historicalbillsrecordfordownloading {
        string ID PK
        float AmountPaid
        string DatePaid
        string Job_NumID2022JobNumber
        string Description
        float Interest_Plus_Fees
        int Expense_Type FK
        int Job_NumID2022 FK
    }
    jobs_csv_historyofbankbalancesreportall {
        string ID PK
        float Current_Balance
        string Date_Updated
        int AFS_Accounts FK
    }
    jobs_csv_incompleterecordsrisingpropafsinvoicesdue {
        string ID PK
        float AFS_Price
        string Date_Invoiced1
        string Date_Job_Completed
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Property_Single_Line
        string Status
    }
    jobs_csv_individual1099payees {
        string ID PK
        string Address
        string Individual_Payee_NOT_AFS_EMPLOYEE
    }
    jobs_csv_inventories {
        string ID PK
        string AFS_Inventory_field
        int Amount_Given
        string Date_field
        string Given_to
        string Time
        string Item_Text
        string users
    }
    jobs_csv_inventoryentries {
        string ID PK
        string Date_field
        string Item1
        int Number_of_Items
        string Time
    }
    jobs_csv_invoices {
        string ID PK
        int JobID
        string Property_Single_Line
        float AFS_Price
        string Date_Invoiced1
        string Date_Job_Completed
        int Client1 FK
    }
    jobs_csv_joblogs {
        string ID PK
        string Daily_Log_Entry
        string Entry_Date_Time
        string Request_Status
        string Type_of_Entry
        int Reported_by FK
        int Which_Job1 FK
    }
    jobs_csv_jobsforjobssite {
        string ID PK
        string Generate_Forms
        string JobIdentifierField
        string JobNumber
    }
    jobs_csv_jobsinvoiced {
        string ID PK
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Status
        float AFS_Price
        string AP_Bill_Entry_Form_IDDatePaid
        float Balance_Due
        string Date_Invoiced1
        int Client1 FK
        int Property FK
    }
    jobs_csv_jobsreport {
        string ID PK
        string Added_Time
        string Client1Modified_Time
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Profit_Share
        string Property_Single_Line
        bool Rising_Renovation_Large_Project_No_Invoice_Work_Order
        int Squadron_Leader FK
        int Work_Order_Administrator FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_jobsrequiringreviewforposting {
        string ID PK
        string Added_Time
        bool EspanolPorFavor
        int JobID
        string JobIdentifierField
        string Job_Category
        bool Work_Order_Drafted_Ready_for_final_review
        int BvA_Tracking_Code FK
        int Property FK
    }
    jobs_csv_jobstaffschedulingreport {
        string ID PK
        string End_Time
        string Start_Time
        string Crew
        string Driver_s
        string Job_Notes_and_Reporting_Instructions
        string Vehicle_s
        int JobNo_PropAddress FK
        int Project_Manager FK
    }
    jobs_csv_jobstemplatesbutton {
        string ID PK
        string JobNumber
        string Status
        string Tasks_Subform
        int Squadron_Leader FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_jobsthatneedtobeinvoiced {
        string ID PK
        string Date_Job_Completed
        string JobIdentifierField
        string JobNumber
        float AFS_Price
        int Contact FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_june22tomay2023revenue {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDJob_Category
        string Job_Category
    }
    jobs_csv_keithsdebitsreport {
        string ID PK
        float AmountPaid
        string StatementDate
        float AmountBilled
        string DateDue
        string Description
        int Individual_1099_Payees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_keithsexpensereimbursementreport {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string NONAFS_Individual_List
        string W2_Employee_List
        int Job_Number_Test FK
        int Employee_owed_reimbursement_for_this_expense FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_l2lcashdrawerappreport {
        string ID PK
        string Date_Time
        string Description
        float NetTotal
        string Payment_Method
        string Sold_by
        string Transaction_Type
        float Amount
        string Credit_Debit
    }
    jobs_csv_l2lshopinventorymachines {
        string ID PK
        float Estimated_Value
        string Item_Description
        string Photo
    }
    jobs_csv_largerenobudgetjobs {
        string ID PK
        string BvA_Tracking_CodeNew_Test_Budget_Tracking_Code
        string Date_Due
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Date_Job_Completed
        float Total_Budget_Cap
        int Squadron_Leader FK
        int Property FK
    }
    jobs_csv_largerenoworkordertemplates {
        string ID PK
        string Added_Time
        string JobIdentifierField
        string JobNumber
        string New_2024_Prerequisite_Field
        string PreRequisites
        int BvA_Tracking_Code FK
    }
    jobs_csv_leesopenfieldsupportrequests {
        string ID PK
        string Entry_Date_Time
        string Request_Status
        string Date_and_Time_Support_Needed
        string Request_Support_from_Office
        string Support_Request_Details
        float Total_Amount_Requested_or_Estimated_Cost_of_Materials
        int Which_Job1 FK
        int Reported_by FK
    }
    %% Relationships
    jobs_csv_jobsreport ||--|| jobs_csv_workorder : "Work Order Administrator"
    jobs_csv_historicalbillsrecordfordownloading ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_historyofbankbalancesreportall ||--|| jobs_csv_afsaccountsreport : "Afs Accounts"
    jobs_csv_jobsthatneedtobeinvoiced ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_keithsdebitsreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_keithsdebitsreport ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 8 of 12 (schema-mermaid-jobs_csv-part7.md) ---

    jobs_csv_leex27sopentodos {
        string ID PK
        string Date_Due
        string ToDoPriority
        string ToDoType
        string ToDo_Description
        string ToDo_Status
        int ToDoAssignedBy FK
        int Assigned_To FK
    }
    jobs_csv_lidzloantoafsdisbursements {
        string ID PK
        float Amount_Paid
        string Date_field
        string Notes
        int JobID FK
    }
    jobs_csv_milestonereport {
        string ID PK
        string Added_Time
        string Anticipated_Electric_Final_Inspection
        string Anticipated_Electric_Rough_in_Inspection
        string Anticipated_Final_BuildingInspection
        string Anticipated_Framing_Inspection
        string Anticipated_HVAC_Final_Inspection
        string Anticipated_HVAC_Rough_in_Inspection
        string Anticipated_Insulation_Inspection
        int PropertiesTable FK
        int Project_Leader FK
    }
    jobs_csv_milestones {
        string ID PK
        int Draw_Phase
        string Milestone
        int Number
        string Date_field
        int Property FK
    }
    jobs_csv_milestonespreadsheet {
        string ID PK
        int Draw_Phase
        string Milestone
        int Number
        string Date_field
        int Property FK
    }
    jobs_csv_mtexpensereconciliationunclearedcharges {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string Date_Payment_Cleared_Our_Bank
        string NONAFS_Individual_List
        string W2_Employee_List
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_newhirereportforaccountants {
        string ID PK
        string Address
        string Name
        string Salary
        string Salary_Pay_Rate
    }
    jobs_csv_newpayperiodreport {
        string ID PK
        float Hourly_Rate
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        string Job_Number
        string Notes
        int Employee FK
        int Job_Number_Prop FK
    }
    jobs_csv_newworkerseligibleforcoop {
        string ID PK
        string Name
        bool WaterBottle_Member
        string Coop_Eligibility_Date
        string HireDate
    }
    jobs_csv_nfultonprojectplannerreport {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
    }
    jobs_csv_nmonroebudget {
        string ID PK
        float Amount_Budgeted
        string Budget_Category
        string retired_Budget_Tracking_Code
        int Property FK
    }
    jobs_csv_oldexpensesformfordownloading {
        string ID PK
        float Amount
        string Date_Incurred
        string Description
        string Job_Number_TestProperty_Single_Line
        int Job_Number_Test FK
        int Expense_Type FK
    }
    jobs_csv_ondeckpaymentscostsreport {
        string ID PK
        float AmountPaid
        string DatePaid
        string EntryType
        float LateFee
        string StatementDate
        bool duplicate
        string BillingPeriodEnd
        string BillingPeriodStart
    }
    jobs_csv_openemployeeexpensereimbursementrequests {
        string ID PK
        float Amount
        string Date_Incurred
        int Job_Number_Test FK
        int Expense_Type FK
        int Employee_owed_reimbursement_for_this_expense FK
    }
    jobs_csv_openemployeereimbursements {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string Upload_copy_of_invoice_receipt_or_statement
        string Notes
        string ReimburseDate
        int Employee_who_covered_this_expense_with_personal_funds FK
        int Account_used_to_pay FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_openfieldsupportrequests {
        string ID PK
        string Entry_Date_Time
        string Request_Status
        string Date_and_Time_Support_Needed
        string Request_Support_from_Office
        string Support_Request_Details
        string Total_Amount_Requested_or_Estimated_Cost_of_Materials
        int Which_Job1 FK
        int Reported_by FK
    }
    jobs_csv_openinvoices {
        string ID PK
        string Date_field
        float JobIDAFS_Price
        float JobIDBalance_Due
        string JobIDClient1
        string JobIDProperty_Single_Line
        float JobIDTotal_Payments_Received
        string JobIDAnticipated_Payment_Amount
        string JobIDAnticipated_Payment_Date
        int JobID FK
    }
    jobs_csv_openjobsreport {
        string ID PK
        string JobIdentifierField
        string JobNumber
        string Property_Single_Line
        string Date_Approved
        string Date_Due
        string Squadron_Leader
        int Property FK
    }
    jobs_csv_openjobsreport1 {
        string ID PK
        string JobIdentifierField
        string JobNumber
        bool Post_to_Job_Site
        string Property_Single_Line
        string Date_Approved
        string Date_Due
        string Total_Budget_Cap
    }
    jobs_csv_opentodos {
        string ID PK
        string Date_Due
        string ToDoPriority
        string ToDo_Description
        string ToDo_Status
        string ProjectAdded_User
        int ToDoAssignedBy FK
        int Assigned_To FK
    }
    jobs_csv_opentodosdiane {
        string ID PK
        string Date_Due
        string ToDoPriority
        string ToDoType
        string ToDo_Description
        string ToDo_Status
        int ToDoAssignedBy FK
        int Assigned_To FK
    }
    jobs_csv_openunpaiddrawsandadvances {
        string ID PK
        float Amount_Approved
        string Issue_Date
        string RequestDate
        int CheckNo
        string SubContractor_Name
        int Employee_Name FK
        int What_Job_is_this_Draw_requested_for FK
    }
    jobs_csv_overduejobs1 {
        string ID PK
        string Date_Approved
        string Date_Due
        bool Dummy_Job_Off_Books
        string JobIdentifierField
        string JobNumber
        string Status
        float AFS_Price
        float Balance_Due
        int Squadron_Leader FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_p1 {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDJob_Category
        string JobIDProperty_Single_Line
        string Check
        string Notes
        int Deposited_Into FK
        int Payment_Method FK
    }
    jobs_csv_p2 {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDJob_Category
        string JobIDProperty_Single_Line
        int Check
        string Notes
        int Deposited_Into FK
        int Payment_Method FK
    }
    %% Relationships
    jobs_csv_milestonereport ||--|| jobs_csv_properties : "Propertiestable"
    jobs_csv_mtexpensereconciliationunclearedcharges ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_newpayperiodreport ||--|| jobs_csv_employees : "Employee"
    jobs_csv_oldexpensesformfordownloading ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_openemployeeexpensereimbursementrequests ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 9 of 12 (schema-mermaid-jobs_csv-part8.md) ---

    jobs_csv_p3 {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDJob_Category
        string JobIDProperty_Single_Line
        int Check
        string Notes
        int Deposited_Into FK
        int Payment_Method FK
    }
    jobs_csv_pandlexpensereport {
        string ID PK
        float Amount
        string Date_Incurred
        bool RisingPL
        string Escrow_Payments
        string Fees
        string Interest_Payment
        string Interest_Plus_Fees
        string NONAFS_Individual_List
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_pandlexpensereportfromsept2018 {
        string ID PK
        float Amount
        string Date_Incurred
        string Month_Year_Paid
        string Escrow_Payments
        string Fees
        string Interest_Payment
        string Interest_Plus_Fees
        string NONAFS_Individual_List
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_pandljobexpensereport {
        string ID PK
        float Amount
        string Date_Incurred
        bool RisingPL
        string Description
        string Escrow_Payments
        string Fees
        string Interest_Payment
        string Interest_Plus_Fees
        int Job_Number_Test FK
        int Expense_Type FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_pandlreportingreport {
        string ID PK
        float AmountPaid
        string DatePaid
        bool RisingPL
        string Description
        float FinanceCharge
        float Interest_Plus_Fees
        float LateFee
        float Mortgage_Escrow_Payment
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
        int JobNumber FK
    }
    jobs_csv_parameterembed {
        string ID PK
        string Single_Line
    }
    jobs_csv_pastanticipatedstillunpaidardates {
        string ID PK
        float AFS_Price
        string Anticipated_Payment_Date
        float Balance_Due
        int JobID
        string Anticipated_Payment_Amount
        string Date_Invoiced1
        int Property FK
    }
    jobs_csv_pastplannedpaymentdates {
        string ID PK
        float AmountBilled
        string DateDue
        string Payee_Type
        float PlannedPayAmount
        string PlannedPayDate
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_pastprojectedpaymentreceiptdates {
        string ID PK
        string Anticipated_Payment_Date
        int JobID
        float AFS_Price
        string Anticipated_Payment_Amount
        float Balance_Due
        string Date_Invoiced1
        int Property FK
    }
    jobs_csv_paymentcategories {
        string ID PK
        string Payment_Type
    }
    jobs_csv_payperiodreport {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        string JobNumberHiddenJobIdentifierField
        string Notes
        int Employee FK
        int Job_Number_Prop FK
        int JobNumberHidden FK
    }
    jobs_csv_pendingjobapplications {
        string ID PK
        string Employment_Status
        string Name
        string Salary_Frequency
        string Title
        string Department
        string HireDate
        float Hourly_Wage
        string Notes
    }
    jobs_csv_pl20 {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string Job_Category
        string JobIDDate_Invoiced1
        int JobID FK
    }
    jobs_csv_profitshareinvoicesarchive {
        string ID PK
        string Date_Completed
        string Date_Due
        float Total_Job_Costs
        float AFS_Price
        float Calculate_Net_Profit_Formula_Field
        string Comments_or_Notes
        string Date_AFS_Employee_Paid_for_this_Work
        string Date_Profit_Share_Payment_Due
        int Squadron_Leader FK
        int Job_Number FK
    }
    jobs_csv_profitshareinvoicesdue {
        string ID PK
        string Date_Completed
        string Date_Due
        float Total_Job_Costs
        float AFS_Price
        float Calculate_Net_Profit_Formula_Field
        string Comments_or_Notes
        string Date_Profit_Share_Payment_Due
        string Out_of_Pocket_Expenses
        int Squadron_Leader FK
        int Job_Number FK
    }
    jobs_csv_projectnamesfortodosreport {
        string ID PK
        string ProjectStatus
        string Project_Name
        string Project_Description
    }
    jobs_csv_projectplannertaskaggregatorbyjob {
        string ID PK
        string Draw
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        int JobNoPropAddr FK
    }
    jobs_csv_projectselectors {
        string ID PK
        int Auto_Number
        string Is_this_project_active
        string Project_Description
        int PropertiesTable FK
    }
    jobs_csv_projmilestonerecordupdatingtrackerreport {
        string ID PK
        string Date_field
        string Notes
        string Property_notes
        string Time
        string Who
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
    jobs_csv_propertiesallfieldsforexport {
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
    jobs_csv_proposal {
        string ID PK
        int JobID
        string Property_Single_Line
        string Tasks_Subform
        float AFS_Price
        int Contact FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_quick28272927reportjune2022 {
        string ID PK
        float AmountPaid
        string DatePaid
        int Job_NumID2022 FK
    }
    jobs_csv_raisesandreviews {
        string ID PK
        string StaffName
        string Confirm_Date
        float New_or_Starting_Wage
        string Position_Job_Title
        string Wage_Salary_Frequency
    }
    jobs_csv_receiptviewer {
        string ID PK
        float AmountPaid
        string DatePaid
        string Description
        string Job_NumID2022BvA_Tracking_Code
        string Notes
        string Upload_copy_of_invoice_receipt_or_statement
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int SubTask_Number_Project_Plan_Budget FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    %% Relationships
    jobs_csv_projectselectors ||--|| jobs_csv_properties : "Propertiestable"
    jobs_csv_pandlreportingreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_pandlreportingreport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_pandlreportingreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_pandlexpensereport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_pandljobexpensereport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_pastplannedpaymentdates ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_pastplannedpaymentdates ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_pastplannedpaymentdates ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_payperiodreport ||--|| jobs_csv_employees : "Employee"
    jobs_csv_proposal ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_pandlexpensereportfromsept2018 ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_receiptviewer ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_receiptviewer ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_receiptviewer ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 10 of 12 (schema-mermaid-jobs_csv-part9.md) ---

    jobs_csv_recoverymeterreport {
        string ID PK
    }
    jobs_csv_redfsurveydata {
        string ID PK
        bool Are_you_a_Veteran
        string Employment_Status
        string Ethnicity
        bool History_of_Incarceration
        bool Homeless_or_History_of_Homelessness
        bool Housing_has_been_temporary_at_some_point_in_the_past_year_By_temporary_we_mean_without_a_fixed_reg
        string Name
        int Number_of_Dependents
    }
    jobs_csv_reimbursableemployeeexpenses {
        string ID PK
        float Amount
        string Date_Incurred
        string Job_Number_TestProperty
        string Vendor_or_Payee_is
        string Date_This_Employee_Expense_Was_Reimbursed
        int Job_Number_Test FK
        int Employee_owed_reimbursement_for_this_expense FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_reisterstowndailylog {
        string ID PK
        string Daily_Log_Entry
        string Entry_Date_Time
        int Reported_by FK
        int Which_Job1 FK
    }
    jobs_csv_reistprojectplannerreport {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        string Well
    }
    jobs_csv_rentrolltenantpayments {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDProperty_Single_Line
    }
    jobs_csv_rfp {
        string ID PK
        string Task_Description
        string AFSSubcontractor
        string JobIDJobNumber
        string JobIDProperty
        string Task_Notes
    }
    jobs_csv_risingap {
        string ID PK
        float AmountBilled
        string DateDue
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_risingbills {
        string ID PK
        float AmountPaid
        string DatePaid
        string AFS_Staff_W2_Employees
        float FinanceCharge
        string Individual_1099_Payees
        float Interest_Plus_Fees
        string JobNumberProperty
        string JobNumberProperty_Single_Line
        int Account_used_to_pay FK
        int Expense_Type FK
        int JobNumber FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_risingbills1 {
        string ID PK
        float AmountPaid
        string DatePaid
        int ID1
        float LateFee
        float Mortgage_Escrow_Payment
        float FinanceCharge
        string JobNumber
        int AFS_Staff_W2_Employees FK
        int Individual_1099_Payees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    jobs_csv_risingexpenses {
        string ID PK
        float Amount
        string Date_Incurred
        string Rising_Property_Cost_Center_Expenses
        string Escrow_Payments
        string Fees
        string Interest_Payment
        string Interest_Plus_Fees
        string NONAFS_Individual_List
        int Job_Number_Test FK
        int Expense_Type FK
        int AFS_Account_Used_for_this_Expense FK
        int Corporate_Govt_Payee_List FK
    }
    jobs_csv_risingjobsreport {
        string ID PK
        string Date_Approved
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Status
        float AFS_Price
        string Date_Job_Completed
        int Client1 FK
        int Property FK
    }
    jobs_csv_risingplincomereport1 {
        string ID PK
        float Amount_Paid
        string Date_field
        bool Duplicate
        string Job_Category
        int JobID FK
    }
    jobs_csv_risingpropertymaintenancejobs {
        string ID PK
        string JobIdentifierField
        string JobNumber
        bool Post_to_Job_Site
        string Status
        bool Work_Order_Drafted_Ready_for_final_review
        string Date_Bid_Requested
        string Date_Due
        string Date_Job_Completed
        int Client1 FK
        int Property FK
    }
    jobs_csv_risingpropsafsmaintinvoicesdue {
        string ID PK
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Property_Single_Line
        string Status
        float AFS_Price
        string Date_Invoiced1
        string Date_Job_Completed
    }
    jobs_csv_risingpropsafsrenoinvoicesdue {
        string ID PK
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Property_Single_Line
        string Status
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
    }
    jobs_csv_risingq4pandl {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJobNumber
        string JobIDJob_Category
        string JobIDProperty
        int Deposited_Into FK
    }
    jobs_csv_risingrenobudgetlines {
        string ID PK
        string Added_Time
        float Amount_Budgeted
        string Budget_Category
        string New_Test_Budget_Tracking_Code
        int Property FK
    }
    jobs_csv_risingrentrollentries {
        string ID PK
        float AFS_Price_Subtable
        string JobIDClient1
        string Task_Description
        string Date_Task_Completed
    }
    jobs_csv_risingtenantpaymentsrentroll {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDJob_Category
    }
    jobs_csv_salarytrackerreport {
        string ID PK
        string Pay_Period_End_Date
        string Pay_Period_Start_Date
        float Salary_Due
        int Employee_Name FK
    }
    jobs_csv_salesbyjobcompletionsept2018 {
        string ID PK
        float AFS_Price
        float Balance_Due
        int JobID
        string Property_Single_Line
        string Status
        float Total_Payments_Received
        int Contact FK
    }
    jobs_csv_salesjobscompletedandbilled {
        string ID PK
        float AFS_Price
        string Date_Due
        string Date_Invoiced1
        int JobID
        string Status
        float Total_Payments_Received
        string Date_Job_Completed
        int Client1 FK
        int Property FK
    }
    jobs_csv_seedcommonsbilling {
        string ID PK
        string DateDue
        float FinanceCharge
        string StatementDate
        float AmountPaid
        string BillingPeriodEnd
        string BillingPeriodStart
        string DatePaid
        string Notes
    }
    jobs_csv_seedloan11635expenseanalysis {
        string ID PK
        float AmountPaid
        string DatePaid
        string DateDue
        string Description
        string Notes
        float PlannedPayAmount
        int Expense_Type FK
        int Job_NumID2022 FK
    }
    %% Relationships
    jobs_csv_risingap ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_risingbills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_risingbills1 ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_risingbills1 ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_risingbills1 ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_risingexpenses ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_salesbyjobcompletionsept2018 ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_seedloan11635expenseanalysis ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 11 of 12 (schema-mermaid-jobs_csv-part10.md) ---

    jobs_csv_seedmillionbundlereport {
        string ID PK
        float AmountPaid
        string DatePaid
        string Expense_TypeExpense_Type
        string Job_NumID2022Property
        string Payee_Type
        string Description
        int Expense_Type FK
        int Job_NumID2022 FK
    }
    jobs_csv_sheet1report {
        string ID PK
        string Contractor_1
        string Contractor_11
        string Contractor_12
        string Contractor_13
        string Contractor_2
        string Contractor_21
        string Contractor_22
        string Contractor_23
    }
    jobs_csv_silopannadailylog {
        string ID PK
        string Daily_Log_Entry
        string Entry_Date_Time
        int Reported_by FK
        int Which_Job1 FK
    }
    jobs_csv_silopannasupportrequests {
        string ID PK
        string Date_and_Time_Support_Needed
        string Entry_Date_Time
        string Request_Support_from_Office
        string Support_Request_Details
        int Reported_by FK
        int Which_Job1 FK
    }
    jobs_csv_silopannaunitstatus1 {
        string ID PK
        int Unit
        string Design
        bool Have_permit
        string Initial_demo_done
        string Initial_framing_done
        string Inspections_done
        string New_Plumbing_done
        string New_appliances_in
    }
    jobs_csv_simplecollectionsreport {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        int JobID
        string Job_Category
        string Modified_Time
        int Contact FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_st15thwageprojector {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        int Employee FK
        int JobNumberHidden FK
    }
    jobs_csv_staffbarriersdata {
        string ID PK
        bool Are_you_a_Veteran
        string Employment_Status
        string Ethnicity
        bool Felony
        bool History_of_Incarceration
        bool Homeless_or_History_of_Homelessness
        bool Housing_has_been_temporary_at_some_point_in_the_past_year_By_temporary_we_mean_without_a_fixed_reg
        string Name
    }
    jobs_csv_staffs {
        string ID PK
        string Email
        string Employment_Status
        string Name
        string Salary_Frequency
        string Title
        string CellPhoneTextNo
        string Date_of_Birth
        string Department
    }
    jobs_csv_statelessformfor2023punchoutexperimentreport {
        string ID PK
        string Single_Line
    }
    jobs_csv_subcontract1 {
        string ID PK
        int JobID
        bool Project_Manager_Assigned
        string Property_Single_Line
        string Status
        int Contact FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_subcontractor16thlastpayprojector {
        string ID PK
        string Date_Due
        string Date_Job_Completed
        string JobNumber
        string Property_Single_Line
        float Total_Subcontract_Fees
        int Project_Manager FK
    }
    jobs_csv_subcontractor1st15th {
        string ID PK
        string Date_Due
        string JobNumber
        string Property_Single_Line
        float Total_Subcontract_Fees
        string Date_Job_Completed
    }
    jobs_csv_subcontractordocumentationsubformreport {
        string ID PK
        string License_Expiration_Date
        string License_Number
        string State_Issuing_License
        string Type_of_License
        string Upload_Copy_of_Current_License
        string County_or_City_Issuing_License_If_Applicable
        int Company_Name FK
    }
    jobs_csv_subcontractordrawsubformreport {
        string ID PK
        int CheckNumber
        string Date_Draw_Issued
        string Date_Draw_Requested
        float Draw_Amount
        int Job_ID FK
        int Paid_from FK
        int SubContractor FK
    }
    jobs_csv_subcontractorinsurancesubformreport {
        string ID PK
        string Liability_Insurance_Carrier
        float Liability_Insurance_Coverage_Limit
        string Liability_Insurance_Expiration_Date
        string Liability_Insurance_Policy_Number
        string Upload_Current_Liability_COI
        string Workers_Comp_Carrier
        float Workers_Comp_Coverage_Limit
        int Company_Name FK
    }
    jobs_csv_subcontractorsandvendors {
        string ID PK
        bool Active
        string Corporate_or_Govt_Vendor_or_Payee
        string Individual_Payee_NOT_AFS_EMPLOYEE
        string W2_Employee_Single_Line
    }
    jobs_csv_subcontractorw9sreport {
        string ID PK
        string Date_on_W9_signature_line
        string Upload_Current_w_9
        string NOTES
        string Subcontractor_Voided_Check
        int Payee_Entry_Form FK
    }
    jobs_csv_subcontractsolicitations {
        string ID PK
        string Contractor_1
        string Contractor_11
        string Contractor_12
        string Contractor_13
        string Contractor_2
        string Contractor_21
        string Contractor_22
        string Contractor_23
    }
    jobs_csv_subtasks1824 {
        string ID PK
        string AFS_Job_Entry_FormProperty
        string AFS_Job_Entry_FormProperty_Single_Line
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoJobNoPropAddr
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        string DrawwNoWell
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_subtasks2816 {
        string ID PK
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        float NumberUnitsHours
        int SUBTask_Number
        float Total_Cost_Budgeted
        string AFS_Job_Entry_FormProperty
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_subtasks2904 {
        string ID PK
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoJobNoPropAddr
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        string DrawwNoWell
        float NumberUnitsHours
        int SUBTask_Number
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_subtasks3732 {
        string ID PK
        string AFS_Job_Entry_FormProperty
        string AFS_Job_Entry_FormProperty_Single_Line
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoJobNoPropAddr
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        string DrawwNoWell
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_subtasksfor2022centralgooglesheet {
        string ID PK
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        float NumberUnitsHours
        int SUBTask_Number
        float Total_Cost_Budgeted
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_supercategorysubformreport {
        string ID PK
        string Tas_Expense_SuperCategory
    }
    %% Relationships
    jobs_csv_seedmillionbundlereport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_simplecollectionsreport ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_st15thwageprojector ||--|| jobs_csv_employees : "Employee"
    jobs_csv_subcontract1 ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_subcontractordrawsubformreport ||--|| jobs_csv_afsjobsglideexportreport : "Job Id"
    jobs_csv_subcontractordrawsubformreport ||--|| jobs_csv_activesubcontractorsandcompliance : "Subcontractor"

    %% --- Part 12 of 12 (schema-mermaid-jobs_csv-part11.md) ---

    jobs_csv_taskcategories {
        string ID PK
        string Task_Name
    }
    jobs_csv_taskgeneratorduplicationtest {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        int Task_Number
        float Total_Budgeted_Task_Cost
        int JobNoPropAddr FK
    }
    jobs_csv_tasks {
        string ID PK
        float AFS_Price_Subtable
        float SubContract_Price_Budget_Cap
        int TaskID
        string Task_Description
        string AFSSubcontractor
        string Date_Task_Completed
        string JobIDJobNumber
        bool JobIDPost_to_Job_Site
        int JobID FK
        int Task_Category1 FK
    }
    jobs_csv_tasksforrentrolls {
        string ID PK
        float AFS_Price_Subtable
        int TaskID
        string Task_Description
        string Date_Task_Completed
        string JobIDClient1
        string JobIDJobNumber
        string JobIDProperty
        int JobID FK
    }
    jobs_csv_tasksubcategories {
        string ID PK
        string Sub_Category
        int Category FK
    }
    jobs_csv_techsupports {
        string ID PK
        string Date_Reported
        string Description_of_Issue
        string Issue_Reported_By
        int Ticket_Number
        string Admin_Response
        string Date_Solved
        string ErrorMessagePic
    }
    jobs_csv_templatebudget {
        string ID PK
        string Added_Time
        float Amount_Budgeted
        string Budget_Category
        string New_Test_Budget_Tracking_Code
        int Property FK
    }
    jobs_csv_templateprojectcostingsubformreport {
        string ID PK
        string Cost_Description
        string DrawwNoJobNoPropAddr
        string DrawwNoWell
        int SUBTask_Number
        float Total_Cost_Budgeted
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_tester {
        string ID PK
        string Name
        string Racial_Category
        string SSN
        bool WaterBottle_Member
        string ADP_Glide_ID
        string Applying_for
        string Date_of_Birth
    }
    jobs_csv_testjobassignmentslist {
        string ID PK
        bool EspanolPorFavor
        bool Post_to_Job_Site
        bool Post_to_Job_Site1
        string Profit_Share
        bool Rising_Renovation_Large_Project_No_Invoice_Work_Order
        bool Training_Job_Hours
        bool Work_Order_Drafted_Ready_for_final_review
    }
    jobs_csv_testmarketingmetricsreport {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDContact
        float JobIDTotal_Budget_Cap
        float JobIDTotal_Payments_Received
        float JobIDTotal_Subcontract_Fees
        float JobIDTotal_Wages
        int JobID FK
    }
    jobs_csv_testprojectplannerreport {
        string ID PK
        string Draw
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        string Well
        string Estimated_Completion_Date
        string Estimated_Start_Date
    }
    jobs_csv_testsubtasks {
        string ID PK
        string AFS_Job_Entry_FormProperty
        string AFS_Job_Entry_FormProperty_Single_Line
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoJobNoPropAddr
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        string DrawwNoWell
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }
    jobs_csv_testsuincomereport {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        float JobIDTotal_Budget_Cap
        float JobIDTotal_Payments_Received
        float JobIDTotal_Subcontract_Fees
        float JobIDTotal_Wages
        string Modified_Time
        int JobID FK
    }
    jobs_csv_textnotifications {
        string ID PK
        string Email_Body
        string Staff
        string Email_Subject
    }
    jobs_csv_thlastdaysalarytracker {
        string ID PK
        string Pay_Period_End_Date
        string Pay_Period_Start_Date
        float Salary_Due
        int Employee_Name FK
    }
    jobs_csv_thlastw2wageprojector {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        int Employee FK
        int Job_Number_Prop FK
        int JobNumberHidden FK
    }
    jobs_csv_timeclockreport {
        string ID PK
        string Time_In
        string Time_Out
        float time_worked
        string Wages_Earned_This_Shift
        int AFS_Job_Entry_Form FK
        int Worker FK
    }
    jobs_csv_todocompletionsubtablereport {
        string ID PK
        string TimeWorked_on_ToDo
        string WorkBegun
        string WorkStopped
        int Who_Worked_on_This_ToDo FK
    }
    jobs_csv_todosarchive {
        string ID PK
        bool Calculation
        string Date_Due
        string ToDoPriority
        string ToDo_Description
        string Total_TimeWorked_on_ToDo
        int ToDoAssignedBy FK
        int Assigned_To FK
    }
    jobs_csv_todosopenkeith {
        string ID PK
        string Date_Due
        string ToDoPriority
        string ToDoType
        string ToDo_Description
        string ToDo_Status
        int ToDoAssignedBy FK
        int Assigned_To FK
    }
    jobs_csv_trynacleanthisshitup {
        string ID PK
        string Draw
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        int JobNoPropAddr FK
    }
    jobs_csv_vehiclecheckoutandlogreport {
        string ID PK
        string Reservation_Start_Date
        string Check_In_Date_Time
        string Check_Out_Date_Time
        string NonEmployeeDriver
        string Reservation_In
        int Staff_Requesting_or_Checking_Out_Vehicle FK
        int AFS_Vehicles FK
    }
    jobs_csv_vendorpayees {
        string ID PK
        bool Active
        string Added_Time
        string Corporate_or_Govt_Vendor_or_Payee
        string Individual_Payee_NOT_AFS_EMPLOYEE
        string Type_of_Payee_or_Vendor
        int VendorPayee_ID
        string Individual_Payee_AFS_W
        string W2_Employee_Single_Line
    }
    jobs_csv_violetbills {
        string ID PK
        float AmountPaid
        bool RisingPL
        string JobNumber
        string JobNumberJobID
        string JobNumberJobNumber
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }
    %% Relationships
    jobs_csv_tasksubcategories ||--|| jobs_csv_supercategorysubformreport : "Category"
    jobs_csv_thlastw2wageprojector ||--|| jobs_csv_employees : "Employee"
    jobs_csv_timeclockreport ||--|| jobs_csv_newworkerseligibleforcoop : "Worker"
    jobs_csv_vehiclecheckoutandlogreport ||--|| jobs_csv_afsvehicles : "Afs Vehicles"
    jobs_csv_violetbills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_violetbills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_violetbills ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 13 of 12 (schema-mermaid-jobs_csv-part12.md) ---

    jobs_csv_w2hourlytimesheetsreport {
        string ID PK
        float Hourly_Rate
        float Pay_for_this_shift
        string Time_In
        float Time_Worked
        int Employee FK
        int JobNumberHidden FK
    }
    jobs_csv_w2profitsharinginvoicingformreport {
        string ID PK
        float Labor_Costs
        float Materials_And_Other_Expenses
        float Total_Job_Costs
        float AFS_Price
        float Calculate_Net_Profit_Formula_Field
        string Out_of_Pocket_Expenses
        string UploadFiles
        int Squadron_Leader FK
        int Job_Number FK
    }
    jobs_csv_wagetrackingsubformreport {
        string ID PK
        string StaffID
        string StaffName
        string Confirm_Date
        float New_or_Starting_Wage
        string Position_Job_Title
        string Wage_Salary_Frequency
    }
    jobs_csv_wbmembers {
        string ID PK
        string Email
        string Employment_Status
        string HireDate
        string Name
        bool WaterBottle_Member
    }
    jobs_csv_wichitadailylog {
        string ID PK
        string Daily_Log_Entry
        string Entry_Date_Time
        int Reported_by FK
        int Which_Job1 FK
    }
    jobs_csv_wmsupl2020 {
        string ID PK
        float Amount_Paid
        string Date_field
        float JobIDAFS_Price
        string JobIDClient1
        string JobIDDate_Approved
        string JobIDDate_Invoiced1
        string JobIDJobNumber
        string JobIDJob_Category
    }
    jobs_csv_workorder {
        string ID PK
        int JobID
        bool Project_Manager_Assigned
        string Property_Single_Line
        string Status
        string Bid_assigned_to
        int Contact FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_workorderbudgets {
        string ID PK
        string JobNumber
        float Total_Budget_Cap
        float Total_Subcontract_Fees
        float AFS_Price
        string BvA_Tracking_Code
    }
    jobs_csv_workorderbuilders {
        string ID PK
        float Labor_Budget
        string Proposed_Due_Date
        string Proposed_Start_Date
        string This_amazing_work_oder_idea_is_brought_to_you_by
        string Prerequisite
        int Property_Address FK
    }
    jobs_csv_wotasksreadyforassignment {
        string ID PK
        float SubContract_Price_Budget_Cap
        int TaskID
        string Task_Description
        string Date_Task_Completed
        string JobIDBvA_Tracking_Code
        string JobIDDate_Job_Completed
        string JobIDDate_Work_Order_Issued
        string JobIDJobIdentifierField
        int JobID FK
    }
    jobs_csv_yessysjobreport {
        string ID PK
        string Added_Time
        int JobID
        string JobIdentifierField
        string JobNumber
        string Job_Category
        string Status
        float Total_Budget_Cap
        float AFS_Price
        int Squadron_Leader FK
        int Client1 FK
        int Property FK
    }
    jobs_csv_ytdw2paychecksnetpayreport {
        string ID PK
        float AmountPaid
        string BillingPeriodEnd
        string BillingPeriodStart
        string DatePaid
        int AFS_Staff_W2_Employees FK
    }
    %% Relationships
    jobs_csv_w2hourlytimesheetsreport ||--|| jobs_csv_employees : "Employee"
    jobs_csv_workorder ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_ytdw2paychecksnetpayreport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"


    %% ========================================
    %% Application: punch-in-out
    %% ========================================

    %% --- schema-mermaid-punch_in_out.md ---

    punch_in_out_laborcostsbyjobnumber {
        string ID PK
        string Added_Time
        string Added_User
        string End_Time
        string Modified_Time
        string Modified_User
        string Start_Time
        string Task_Done
        float Total_Pay
        int Job FK
        int Users FK
    }
    punch_in_out_risinglaborreport {
        string ID PK
        string End_Time
        string Start_Time
        string Task_Done
        float Total_Pay
        float Working_Hours
        string BVA_Code
        string UserName
        int Job FK
        int Users FK
    }
    punch_in_out_totalactivejobs {
        string ID PK
        string Job_ID
        string Job_Identifier
        string UsersName
        string BAV_Code
    }
    punch_in_out_userclocktime {
        string ID PK
        date Added_Date
        string Stage
        string Start_Time
        string End_Time
        string JobUsers
        string Per_Hours
        string Task_Done
        string Total_Pay
        int Job FK
    }
    punch_in_out_users {
        string ID PK
        bool Assigned
        string Email
        float Salary
        string Wage_Salary_Frequency
        int User FK
    }
    punch_in_out_wnadareportlaborrecords {
        string ID PK
        string End_Time
        string Start_Time
        string Task_Done
        float Total_Pay
        float Working_Hours
        string BVA_Code
        int Job FK
        int Users FK
    }
    punch_in_out_zohotimeclockbugreporterreport {
        string ID PK
        string Added_Time
        string Added_User
        string Modified_Time
        string Modified_User
        string Bug_Improvement_Description
        string Developer_Comments
        string Issue_status
        string Screen_shoot
    }
    %% Relationships
    punch_in_out_users ||--|| punch_in_out_users : "User"
    punch_in_out_userclocktime ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_laborcostsbyjobnumber ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_laborcostsbyjobnumber ||--|| punch_in_out_users : "Users"
    punch_in_out_risinglaborreport ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_risinglaborreport ||--|| punch_in_out_users : "Users"
    punch_in_out_wnadareportlaborrecords ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_wnadareportlaborrecords ||--|| punch_in_out_users : "Users"


    %% ========================================
    %% Application: rising-beta
    %% ========================================

    %% --- Part 2 of 3 (schema-mermaid-rising_beta-part1.md) ---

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

    %% --- Part 3 of 3 (schema-mermaid-rising_beta-part2.md) ---

    rising_beta_neighborhoods {
        string ID PK
        string Baltimore_Neighborhood
    }
    rising_beta_newplwtenantinvoice {
        string ID PK
        float Amount_Due
        float Amount_Paid
        string Description
        string Income_Type
        datetime PropertyAdded_Time
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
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
    rising_beta_pastdueinvoices {
        string ID PK
        float Amount_Due
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        int Tenant_Or_Other_Payor FK
        int Property FK
    }
    rising_beta_pastduerisingbillsdue {
        string ID PK
        float Amount_Due
        string Description
        date Due_Date
        float Amount_Paid
        float Balance_Due
        float Bundled_Payment_Amount
        string Date_Paid
        string Entity_Accounts_TEST_MULTI_FIELD
        int Payee FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
        int Property FK
    }
    rising_beta_payeesvendorscontractorsemployeesreport {
        string ID PK
        string Individual_Name
        string Company_Name
    }
    rising_beta_proformabuilders {
        string ID PK
        int Asset_Number
        date Date_Purchased
        date Date_Rented
        string Address
    }
    rising_beta_properties {
        string ID PK
        datetime Added_Time
        string Address
        string Current_Status_for_RE_Models
        string RisingAssetID
        string Current_Lease_Date
        string Current_Tenant_2nd_Unit_Lease_Start_Date
        string Current_or_Anticipated_1st_or_Only_Unit_Monthly_Rent_for_models
        string Current_or_Anticipated_2nd_Unit_Rent
    }
    rising_beta_propertymaintenancerequests {
        string ID PK
        string Address
        string Ticket_field
        string users
    }
    rising_beta_propertymaintenancerequests1 {
        string ID PK
        string Maintenance_Category
        string Name
        string Short_description_of_the_problem
        bool emergencycheckbox
        string Please_upload_photos_or_videos_of_the_problem_here
        int Property FK
    }
    rising_beta_risingarforbalancesheet {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        date Due_Date
        string Income_Type
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }
    rising_beta_risingassetrenocostsdepreciationreport {
        string ID PK
        string AFS_Invoice
        float Amount_Paid
        string Cost_Center
        date Date_Paid
        date PropertyPurchase_Date
        float PropertyPurchase_Price_incl_closing_costs
        int Payee FK
        int Expense_Type FK
        int Property FK
    }
    rising_beta_risingassetrenovationcarryingcostsreport {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        string Cost_Center
        string Description
        int Payee FK
        int Expense_Type FK
        int Property FK
    }
    rising_beta_risingbillsduetoday {
        string ID PK
        float Amount_Due
        string Description
        date Due_Date
        string Amount_Paid
        string Date_Paid
        string Property
        int Payee FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
    }
    rising_beta_risingcarryingcostsreport {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Description
        string Upload_Receipt
        string Cost_Center
        int Expense_Type FK
        int Property FK
    }
    rising_beta_risingchartofaccountsreport {
        string ID PK
        string Account_Category
        string Account_Description
        int Account_Number
    }
    rising_beta_risingdebits {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        date Date_Paid
        float Transaction_Amount
        date Transaction_Date
        string Upload_Receipt
        int Payee FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Account_Debited FK
        int Property FK
    }
    rising_beta_risingdoubleentrybookkeepingreport {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        float Transaction_Amount
        date Transaction_Date
        string Upload_Receipt
        string Billing_Period_End_Date
        int Payee FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Account_Debited FK
        int Property FK
    }
    rising_beta_risingemployees {
        string ID PK
        string Email
        string Gender
        float Hourly_Wage
        string Name
        string Racial_Category
    }
    rising_beta_risingexpensecoadoubleentryreport {
        string ID PK
        date Date_Paid
        float Transaction_Amount
        date Date_Payment_Cleared
        string Description
        int Payee FK
        int Account_Debited FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Property FK
    }
    rising_beta_risingexpensedataforanalyses {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        string Cost_Center
        string Description
        string Unit_Suite_AptNo
        int Payee FK
        int Expense_Type FK
        int Property FK
    }
    rising_beta_risingincomecoadoubleentryreport {
        string ID PK
        string Description
        string Income_Type
        date Statement_Transaction_Date
        float Transaction_Amount
        date Date_Posted
        int Tenant_Or_Other_Payor FK
        int Account_Credited FK
        int Account_Debited FK
        int Property FK
    }
    rising_beta_risingincomecreditsreport {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        string PropertyAddress
        int Rising_Account_Credited FK
        int Account_Credited FK
        int Tenant_Or_Other_Payor FK
        int Account_Debited FK
        int Property FK
    }
    rising_beta_risingpropertyrecordsaudits {
        string ID PK
        datetime Added_Time
        string Address
        string Property_Record_Audits_Updates
        string RisingAssetID
        string AFS_Renovation_Contract
        string Deed
        string Impermeable_Area_Sq_Footage
        string Number_Existing_Trees
    }
    rising_beta_risingpropertyrentalregistrationsreport {
        string ID PK
        int License
        date License_Expiration_Date
        date License_Issue_Date
        string Upload_License
        string Apartment
        date Inspection_Date
        string Upload_Registration_Inspection
        int Property FK
    }
    %% Relationships
    rising_beta_risingdebits ||--|| streetwell_payees : "Payee"
    rising_beta_risingdebits ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingexpensedataforanalyses ||--|| streetwell_payees : "Payee"
    rising_beta_risingexpensedataforanalyses ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_pastduerisingbillsdue ||--|| streetwell_payees : "Payee"
    rising_beta_pastduerisingbillsdue ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingassetrenovationcarryingcostsreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingassetrenovationcarryingcostsreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingassetrenocostsdepreciationreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingassetrenocostsdepreciationreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingbillsduetoday ||--|| streetwell_payees : "Payee"
    rising_beta_risingbillsduetoday ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingcarryingcostsreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingdoubleentrybookkeepingreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingdoubleentrybookkeepingreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingexpensecoadoubleentryreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingexpensecoadoubleentryreport ||--|| rising_beta_expensetypes : "Expense Type"

    %% --- Part 4 of 3 (schema-mermaid-rising_beta-part3.md) ---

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
    %% Relationships
    rising_beta_risingrenovationbvaprojectcosts ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_unreconciledrisingbillspaidbutnotcleared ||--|| streetwell_payees : "Payee"
    rising_beta_unreconciledrisingbillspaidbutnotcleared ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_wnada2025propertyexpenses ||--|| streetwell_payees : "Payee"
    rising_beta_wnada2025propertyexpenses ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_wnadafy2025grantrisingexpensetracker ||--|| streetwell_payees : "Payee"
    rising_beta_wnadafy2025grantrisingexpensetracker ||--|| rising_beta_expensetypes : "Expense Type"


    %% ========================================
    %% Application: streetwell
    %% ========================================

    %% --- Part 2 of 2 (schema-mermaid-streetwell-part1.md) ---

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
    %% Relationships
    streetwell_affectedentitiessubformreport ||--|| streetwell_streetwellecosystemorgsreport : "Streetwell Ecosystem Orgs"
    streetwell_actionitemsprogressreports ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_actionitemsprogressreports1 ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_contactlogs ||--|| rising_beta_organizations : "Organization"
    streetwell_goalsreport ||--|| jobs_csv_clients : "Beneficiary Or Client"
    streetwell_goalsandtacticskanban ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_goalprogresssubformreport ||--|| hash_tag_task_manager_goalsstrategiesreport : "Goal"
    streetwell_leedsgeneralledgerreport ||--|| streetwell_clientscostcenters : "Clients Cost Centers"

    %% --- Part 3 of 2 (schema-mermaid-streetwell-part2.md) ---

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
