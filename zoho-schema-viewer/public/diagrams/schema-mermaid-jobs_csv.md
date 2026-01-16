# Jobs-Csv - Mermaid ERD

**Application**: jobs-csv
**Entities**: 1 (showing 1-1 of 1)
**Total Entities Shown**: 1
**Relationships**: 0

## Diagram

```mermaid
erDiagram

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

    %% Relationships
    %% No relationships shown
```
