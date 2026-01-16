# Jobs-Csv - Part 9 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 201-225 of 287) + 4 related entities from other applications
**Total Entities Shown**: 29
**Part**: 9 of 12
**Relationships**: 8

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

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

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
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
```
