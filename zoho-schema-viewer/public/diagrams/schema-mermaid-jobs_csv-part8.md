# Jobs-Csv - Part 8 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 176-200 of 287) + 4 related entities from other applications
**Total Entities Shown**: 29
**Part**: 8 of 12
**Relationships**: 15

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

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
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
```
