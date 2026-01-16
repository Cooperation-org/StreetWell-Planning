# Jobs-Csv - Part 10 - Mermaid ERD

**Application**: jobs-csv
**Entities**: 25 (showing 226-250 of 287) + 5 related entities from other applications
**Total Entities Shown**: 30
**Part**: 10 of 12
**Relationships**: 6

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    jobs_csv_activesubcontractorsandcompliance {
        string ID PK
        bool Active
        string Corporate_or_Govt_Vendor_or_Payee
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

    jobs_csv_seedmillionbundlereport {
        string ID PK
        float AmountPaid
        string DatePaid
        string Expense_TypeExpense_Type
        string Job_NumID2022Property
        string Payee_Type
        string Description
        int Expense_Type FK
        int Job_NumID2022 FK
    }

    jobs_csv_sheet1report {
        string ID PK
        string Contractor_1
        string Contractor_11
        string Contractor_12
        string Contractor_13
        string Contractor_2
        string Contractor_21
        string Contractor_22
        string Contractor_23
    }

    jobs_csv_silopannadailylog {
        string ID PK
        string Daily_Log_Entry
        string Entry_Date_Time
        int Reported_by FK
        int Which_Job1 FK
    }

    jobs_csv_silopannasupportrequests {
        string ID PK
        string Date_and_Time_Support_Needed
        string Entry_Date_Time
        string Request_Support_from_Office
        string Support_Request_Details
        int Reported_by FK
        int Which_Job1 FK
    }

    jobs_csv_silopannaunitstatus1 {
        string ID PK
        int Unit
        string Design
        bool Have_permit
        string Initial_demo_done
        string Initial_framing_done
        string Inspections_done
        string New_Plumbing_done
        string New_appliances_in
    }

    jobs_csv_simplecollectionsreport {
        string ID PK
        float AFS_Price
        float Balance_Due
        string Date_Invoiced1
        int JobID
        string Job_Category
        string Modified_Time
        int Contact FK
        int Client1 FK
        int Property FK
    }

    jobs_csv_st15thwageprojector {
        string ID PK
        float Pay_for_this_shift
        string Time_In
        string Time_Out
        float Time_Worked
        int Employee FK
        int JobNumberHidden FK
    }

    jobs_csv_staffbarriersdata {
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

    jobs_csv_staffs {
        string ID PK
        string Email
        string Employment_Status
        string Name
        string Salary_Frequency
        string Title
        string CellPhoneTextNo
        string Date_of_Birth
        string Department
    }

    jobs_csv_statelessformfor2023punchoutexperimentreport {
        string ID PK
        string Single_Line
    }

    jobs_csv_subcontract1 {
        string ID PK
        int JobID
        bool Project_Manager_Assigned
        string Property_Single_Line
        string Status
        int Contact FK
        int Client1 FK
        int Property FK
    }

    jobs_csv_subcontractor16thlastpayprojector {
        string ID PK
        string Date_Due
        string Date_Job_Completed
        string JobNumber
        string Property_Single_Line
        float Total_Subcontract_Fees
        int Project_Manager FK
    }

    jobs_csv_subcontractor1st15th {
        string ID PK
        string Date_Due
        string JobNumber
        string Property_Single_Line
        float Total_Subcontract_Fees
        string Date_Job_Completed
    }

    jobs_csv_subcontractordocumentationsubformreport {
        string ID PK
        string License_Expiration_Date
        string License_Number
        string State_Issuing_License
        string Type_of_License
        string Upload_Copy_of_Current_License
        string County_or_City_Issuing_License_If_Applicable
        int Company_Name FK
    }

    jobs_csv_subcontractordrawsubformreport {
        string ID PK
        int CheckNumber
        string Date_Draw_Issued
        string Date_Draw_Requested
        float Draw_Amount
        int Job_ID FK
        int Paid_from FK
        int SubContractor FK
    }

    jobs_csv_subcontractorinsurancesubformreport {
        string ID PK
        string Liability_Insurance_Carrier
        float Liability_Insurance_Coverage_Limit
        string Liability_Insurance_Expiration_Date
        string Liability_Insurance_Policy_Number
        string Upload_Current_Liability_COI
        string Workers_Comp_Carrier
        float Workers_Comp_Coverage_Limit
        int Company_Name FK
    }

    jobs_csv_subcontractorsandvendors {
        string ID PK
        bool Active
        string Corporate_or_Govt_Vendor_or_Payee
        string Individual_Payee_NOT_AFS_EMPLOYEE
        string W2_Employee_Single_Line
    }

    jobs_csv_subcontractorw9sreport {
        string ID PK
        string Date_on_W9_signature_line
        string Upload_Current_w_9
        string NOTES
        string Subcontractor_Voided_Check
        int Payee_Entry_Form FK
    }

    jobs_csv_subcontractsolicitations {
        string ID PK
        string Contractor_1
        string Contractor_11
        string Contractor_12
        string Contractor_13
        string Contractor_2
        string Contractor_21
        string Contractor_22
        string Contractor_23
    }

    jobs_csv_subtasks1824 {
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

    jobs_csv_subtasks2816 {
        string ID PK
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        float NumberUnitsHours
        int SUBTask_Number
        float Total_Cost_Budgeted
        string AFS_Job_Entry_FormProperty
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }

    jobs_csv_subtasks2904 {
        string ID PK
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoJobNoPropAddr
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        string DrawwNoWell
        float NumberUnitsHours
        int SUBTask_Number
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }

    jobs_csv_subtasks3732 {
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

    jobs_csv_subtasksfor2022centralgooglesheet {
        string ID PK
        string Cost_Description
        float Cost_Unit_Or_Hourly_Wage
        string DrawwNoProject_Task_Description
        int DrawwNoTask_Number
        float NumberUnitsHours
        int SUBTask_Number
        float Total_Cost_Budgeted
        int SUBTask_Expense_Super_Category FK
        int AFS_Job_Entry_Form FK
        int DrawwNo FK
    }

    jobs_csv_supercategorysubformreport {
        string ID PK
        string Tas_Expense_SuperCategory
    }

    %% Related entities from rising-beta
    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    %% Relationships
    jobs_csv_seedmillionbundlereport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_simplecollectionsreport ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_st15thwageprojector ||--|| jobs_csv_employees : "Employee"
    jobs_csv_subcontract1 ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_subcontractordrawsubformreport ||--|| jobs_csv_afsjobsglideexportreport : "Job Id"
    jobs_csv_subcontractordrawsubformreport ||--|| jobs_csv_activesubcontractorsandcompliance : "Subcontractor"
```
