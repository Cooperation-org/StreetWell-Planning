# Jobs-Csv - Part 11 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 251-275 of 287) + 6 related entities from other applications
**Total Entities Shown**: 31
**Part**: 11 of 12
**Relationships**: 7

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    jobs_csv_afsvehicles {
        string ID PK
        string Make
        string Model
        int Model_Year
        string Nickname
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

    jobs_csv_newworkerseligibleforcoop {
        string ID PK
        string Name
        bool WaterBottle_Member
        string Coop_Eligibility_Date
        string HireDate
    }

    jobs_csv_supercategorysubformreport {
        string ID PK
        string Tas_Expense_SuperCategory
    }

    jobs_csv_taskcategories {
        string ID PK
        string Task_Name
    }

    jobs_csv_taskgeneratorduplicationtest {
        string ID PK
        string Draw
        string Estimated_Completion_Date
        string Estimated_Start_Date
        string Project_Task_Description
        int Task_Number
        float Total_Budgeted_Task_Cost
        int JobNoPropAddr FK
    }

    jobs_csv_tasks {
        string ID PK
        float AFS_Price_Subtable
        float SubContract_Price_Budget_Cap
        int TaskID
        string Task_Description
        string AFSSubcontractor
        string Date_Task_Completed
        string JobIDJobNumber
        bool JobIDPost_to_Job_Site
        int JobID FK
        int Task_Category1 FK
    }

    jobs_csv_tasksforrentrolls {
        string ID PK
        float AFS_Price_Subtable
        int TaskID
        string Task_Description
        string Date_Task_Completed
        string JobIDClient1
        string JobIDJobNumber
        string JobIDProperty
        int JobID FK
    }

    jobs_csv_tasksubcategories {
        string ID PK
        string Sub_Category
        int Category FK
    }

    jobs_csv_techsupports {
        string ID PK
        string Date_Reported
        string Description_of_Issue
        string Issue_Reported_By
        int Ticket_Number
        string Admin_Response
        string Date_Solved
        string ErrorMessagePic
    }

    jobs_csv_templatebudget {
        string ID PK
        string Added_Time
        float Amount_Budgeted
        string Budget_Category
        string New_Test_Budget_Tracking_Code
        int Property FK
    }

    jobs_csv_templateprojectcostingsubformreport {
        string ID PK
        string Cost_Description
        string DrawwNoJobNoPropAddr
        string DrawwNoWell
        int SUBTask_Number
        float Total_Cost_Budgeted
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }

    jobs_csv_tester {
        string ID PK
        string Name
        string Racial_Category
        string SSN
        bool WaterBottle_Member
        string ADP_Glide_ID
        string Applying_for
        string Date_of_Birth
    }

    jobs_csv_testjobassignmentslist {
        string ID PK
        bool EspanolPorFavor
        bool Post_to_Job_Site
        bool Post_to_Job_Site1
        string Profit_Share
        bool Rising_Renovation_Large_Project_No_Invoice_Work_Order
        bool Training_Job_Hours
        bool Work_Order_Drafted_Ready_for_final_review
    }

    jobs_csv_testmarketingmetricsreport {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        string JobIDContact
        float JobIDTotal_Budget_Cap
        float JobIDTotal_Payments_Received
        float JobIDTotal_Subcontract_Fees
        float JobIDTotal_Wages
        int JobID FK
    }

    jobs_csv_testprojectplannerreport {
        string ID PK
        string Draw
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        string Well
        string Estimated_Completion_Date
        string Estimated_Start_Date
    }

    jobs_csv_testsubtasks {
        string ID PK
        string AFS_Job_Entry_FormProperty
        string AFS_Job_Entry_FormProperty_Single_Line
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoJobNoPropAddr
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        string DrawwNoWell
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }

    jobs_csv_testsuincomereport {
        string ID PK
        float Amount_Paid
        string Date_field
        string JobIDClient1
        float JobIDTotal_Budget_Cap
        float JobIDTotal_Payments_Received
        float JobIDTotal_Subcontract_Fees
        float JobIDTotal_Wages
        string Modified_Time
        int JobID FK
    }

    jobs_csv_textnotifications {
        string ID PK
        string Email_Body
        string Staff
        string Email_Subject
    }

    jobs_csv_thlastdaysalarytracker {
        string ID PK
        string Pay_Period_End_Date
        string Pay_Period_Start_Date
        float Salary_Due
        int Employee_Name FK
    }

    jobs_csv_thlastw2wageprojector {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        int Employee FK
        int Job_Number_Prop FK
        int JobNumberHidden FK
    }

    jobs_csv_timeclockreport {
        string ID PK
        string Time_In
        string Time_Out
        float time_worked
        string Wages_Earned_This_Shift
        int AFS_Job_Entry_Form FK
        int Worker FK
    }

    jobs_csv_todocompletionsubtablereport {
        string ID PK
        string TimeWorked_on_ToDo
        string WorkBegun
        string WorkStopped
        int Who_Worked_on_This_ToDo FK
    }

    jobs_csv_todosarchive {
        string ID PK
        bool Calculation
        string Date_Due
        string ToDoPriority
        string ToDo_Description
        string Total_TimeWorked_on_ToDo
        int ToDoAssignedBy FK
        int Assigned_To FK
    }

    jobs_csv_todosopenkeith {
        string ID PK
        string Date_Due
        string ToDoPriority
        string ToDoType
        string ToDo_Description
        string ToDo_Status
        int ToDoAssignedBy FK
        int Assigned_To FK
    }

    jobs_csv_trynacleanthisshitup {
        string ID PK
        string Draw
        string Project_Task_Description
        string Task_Costs
        int Task_Number
        float Total_Budgeted_Task_Cost
        int JobNoPropAddr FK
    }

    jobs_csv_vehiclecheckoutandlogreport {
        string ID PK
        string Reservation_Start_Date
        string Check_In_Date_Time
        string Check_Out_Date_Time
        string NonEmployeeDriver
        string Reservation_In
        int Staff_Requesting_or_Checking_Out_Vehicle FK
        int AFS_Vehicles FK
    }

    jobs_csv_vendorpayees {
        string ID PK
        bool Active
        string Added_Time
        string Corporate_or_Govt_Vendor_or_Payee
        string Individual_Payee_NOT_AFS_EMPLOYEE
        string Type_of_Payee_or_Vendor
        int VendorPayee_ID
        string Individual_Payee_AFS_W
        string W2_Employee_Single_Line
    }

    jobs_csv_violetbills {
        string ID PK
        float AmountPaid
        bool RisingPL
        string JobNumber
        string JobNumberJobID
        string JobNumberJobNumber
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    %% Relationships
    jobs_csv_tasksubcategories ||--|| jobs_csv_supercategorysubformreport : "Category"
    jobs_csv_thlastw2wageprojector ||--|| jobs_csv_employees : "Employee"
    jobs_csv_timeclockreport ||--|| jobs_csv_newworkerseligibleforcoop : "Worker"
    jobs_csv_vehiclecheckoutandlogreport ||--|| jobs_csv_afsvehicles : "Afs Vehicles"
    jobs_csv_violetbills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_violetbills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_violetbills ||--|| rising_beta_expensetypes : "Expense Type"
```
