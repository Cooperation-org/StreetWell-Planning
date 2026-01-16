# Punch-In-Out - Mermaid ERD

**Application**: punch-in-out
**Entities**: 7 (showing 1-7 of 7) + 1 related entities from other applications
**Total Entities Shown**: 8
**Relationships**: 8

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    %% Related entities from jobs-csv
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

    punch_in_out_laborcostsbyjobnumber {
        string ID PK
        string Added_Time
        string Added_User
        string End_Time
        string Modified_Time
        string Modified_User
        string Start_Time
        string Task_Done
        float Total_Pay
        int Job FK
        int Users FK
    }

    punch_in_out_risinglaborreport {
        string ID PK
        string End_Time
        string Start_Time
        string Task_Done
        float Total_Pay
        float Working_Hours
        string BVA_Code
        string UserName
        int Job FK
        int Users FK
    }

    punch_in_out_totalactivejobs {
        string ID PK
        string Job_ID
        string Job_Identifier
        string UsersName
        string BAV_Code
    }

    punch_in_out_userclocktime {
        string ID PK
        date Added_Date
        string Stage
        string Start_Time
        string End_Time
        string JobUsers
        string Per_Hours
        string Task_Done
        string Total_Pay
        int Job FK
    }

    punch_in_out_users {
        string ID PK
        bool Assigned
        string Email
        float Salary
        string Wage_Salary_Frequency
        int User FK
    }

    punch_in_out_wnadareportlaborrecords {
        string ID PK
        string End_Time
        string Start_Time
        string Task_Done
        float Total_Pay
        float Working_Hours
        string BVA_Code
        int Job FK
        int Users FK
    }

    punch_in_out_zohotimeclockbugreporterreport {
        string ID PK
        string Added_Time
        string Added_User
        string Modified_Time
        string Modified_User
        string Bug_Improvement_Description
        string Developer_Comments
        string Issue_status
        string Screen_shoot
    }

    %% Relationships
    punch_in_out_users ||--|| punch_in_out_users : "User"
    punch_in_out_userclocktime ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_laborcostsbyjobnumber ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_laborcostsbyjobnumber ||--|| punch_in_out_users : "Users"
    punch_in_out_risinglaborreport ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_risinglaborreport ||--|| punch_in_out_users : "Users"
    punch_in_out_wnadareportlaborrecords ||--|| jobs_csv_afsjobsglideexportreport : "Job"
    punch_in_out_wnadareportlaborrecords ||--|| punch_in_out_users : "Users"
```
