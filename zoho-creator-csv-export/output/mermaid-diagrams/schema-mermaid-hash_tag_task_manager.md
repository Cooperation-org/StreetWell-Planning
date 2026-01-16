# Hash-Tag-Task-Manager - Mermaid ERD

**Application**: hash-tag-task-manager
**Entities**: 15

## Diagram

```mermaid
erDiagram

    hash_tag_task_manager_actionitems {
        string ID PK
        string ActionUpdate
        datetime Date_Time_Updated
        string Date_Completed
        date Due_Date
        int Updated_by FK
    }

    hash_tag_task_manager_aug2025actionitemformreport {
        string ID PK
        string Action_Item
        string Assigned_To
        date Date_Assigned
        date Date_Due
        date Date_Completed
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string NOTES
    }

    hash_tag_task_manager_briannasopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string For_which_organization_s
        string HashTags_search_terms_or_categories
    }

    hash_tag_task_manager_davidsactionitems {
        string ID PK
        string ActionUpdate
        datetime Date_Time_Updated
        date Due_Date
        string Date_Completed
        int Updated_by FK
    }

    hash_tag_task_manager_davidsopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string File_upload
        string Task_Updates
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string Links
    }

    hash_tag_task_manager_goalsstrategiesreport {
        string ID PK
        string Goal_or_Strategy
        string HashTags_search_terms_or_categories
        date Date_Assigned
        string Date_Completed
        date Date_Due
        string File_upload
        string Notes
        string People
    }

    hash_tag_task_manager_hashtagssearchtermsorcategoriesreport {
        string ID PK
        string HashTag_or_Category
    }

    hash_tag_task_manager_miguelsactionitems {
        string ID PK
        string ActionUpdate
        string Assigned_To
        datetime Date_Time_Updated
        string Update_and_or_action_item
        date Due_Date
        string File_upload
        int Updated_by FK
        int ParentTask FK
    }

    hash_tag_task_manager_miguelsopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string For_which_organization_s
        string HashTags_search_terms_or_categories
    }

    hash_tag_task_manager_openactionitemsformreport {
        string ID PK
        string Action_Item
        string Assigned_To
        date Date_Assigned
        date Date_Due
        string Date_Completed
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string NOTES
    }

    hash_tag_task_manager_opengoalsstrategiesreport {
        string ID PK
        string Goal_or_Strategy
        string HashTags_search_terms_or_categories
        date Date_Assigned
        string Date_Completed
        date Date_Due
        string File_upload
        string Notes
        string People
    }

    hash_tag_task_manager_people {
        string ID PK
        string Name
    }

    hash_tag_task_manager_taskupdatingsubformreport {
        string ID PK
        string ActionUpdate
        string Assigned_To
        datetime Date_Time_Updated
        string Update_and_or_action_item
        date Due_Date
        string File_upload
        int Updated_by FK
    }

    hash_tag_task_manager_tysopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string File_upload
        string Task_Updates
        string For_which_organization_s
        string HashTags_search_terms_or_categories
        string Links
    }

    hash_tag_task_manager_yessysopenactionitems {
        string ID PK
        string Action_Item
        date Date_Assigned
        date Date_Due
        string For_which_organization_s
        string HashTags_search_terms_or_categories
    }

    %% Relationships
    hash_tag_task_manager_miguelsactionitems ||--|| jobs_csv_tasks : "Parenttask"
```
