# Jobs-Csv - Part 1 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 1-25 of 287) + 3 related entities from other applications
**Total Entities Shown**: 28
**Part**: 1 of 12
**Relationships**: 15

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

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

    jobs_csv_employees {
        string ID PK
        string Name
        string HireDate
    }

    jobs_csv_individual1099payees {
        string ID PK
        string Address
        string Individual_Payee_NOT_AFS_EMPLOYEE
    }

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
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
```
