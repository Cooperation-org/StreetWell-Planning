# Jobs-Csv - Part 6 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 126-150 of 287) + 4 related entities from other applications
**Total Entities Shown**: 29
**Part**: 6 of 12
**Relationships**: 6

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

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

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    %% Relationships
    jobs_csv_jobsreport ||--|| jobs_csv_workorder : "Work Order Administrator"
    jobs_csv_historicalbillsrecordfordownloading ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_historyofbankbalancesreportall ||--|| jobs_csv_afsaccountsreport : "Afs Accounts"
    jobs_csv_jobsthatneedtobeinvoiced ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_keithsdebitsreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_keithsdebitsreport ||--|| rising_beta_expensetypes : "Expense Type"
```
