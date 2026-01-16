# Jobs-Csv - Part 7 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 151-175 of 287) + 3 related entities from other applications
**Total Entities Shown**: 28
**Part**: 7 of 12
**Relationships**: 5

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    jobs_csv_employees {
        string ID PK
        string Name
        string HireDate
    }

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

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    %% Relationships
    jobs_csv_milestonereport ||--|| jobs_csv_properties : "Propertiestable"
    jobs_csv_mtexpensereconciliationunclearedcharges ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_newpayperiodreport ||--|| jobs_csv_employees : "Employee"
    jobs_csv_oldexpensesformfordownloading ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_openemployeeexpensereimbursementrequests ||--|| rising_beta_expensetypes : "Expense Type"
```
