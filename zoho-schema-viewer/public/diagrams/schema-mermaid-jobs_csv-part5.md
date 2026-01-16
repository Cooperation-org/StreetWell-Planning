# Jobs-Csv - Part 5 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 101-125 of 287) + 4 related entities from other applications
**Total Entities Shown**: 29
**Part**: 5 of 12
**Relationships**: 17

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    jobs_csv_auditexpensecategoriesreport {
        string ID PK
        string Audit_Expense_Categories
    }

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

    jobs_csv_individual1099payees {
        string ID PK
        string Address
        string Individual_Payee_NOT_AFS_EMPLOYEE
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

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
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
```
