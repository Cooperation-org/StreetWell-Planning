# Jobs-Csv - Part 12 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 12 (showing 276-287 of 287) + 2 related entities from other applications
**Total Entities Shown**: 14
**Part**: 12 of 12
**Relationships**: 3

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
```
