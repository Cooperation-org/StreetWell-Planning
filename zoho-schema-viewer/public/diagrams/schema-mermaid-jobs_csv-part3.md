# Jobs-Csv - Part 3 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 51-75 of 287) + 3 related entities from other applications
**Total Entities Shown**: 28
**Part**: 3 of 12
**Relationships**: 21

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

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
```
