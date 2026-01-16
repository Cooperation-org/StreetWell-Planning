# Jobs-Csv - Part 2 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 26-50 of 287) + 4 related entities from other applications
**Total Entities Shown**: 29
**Part**: 2 of 12
**Relationships**: 18

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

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

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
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
```
