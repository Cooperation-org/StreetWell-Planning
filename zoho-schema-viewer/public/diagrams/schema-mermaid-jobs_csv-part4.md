# Jobs-Csv - Part 4 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 76-100 of 287) + 3 related entities from other applications
**Total Entities Shown**: 28
**Part**: 4 of 12
**Relationships**: 11

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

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
```
