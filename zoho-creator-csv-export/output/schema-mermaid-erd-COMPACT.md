# Zoho Creator Schema - Mermaid ERD (Compact)

**Note**: This is a compact version with minimal fields (ID + FK only) for narrow viewing.

Generated from: `output\schema-complete.json`

## Options

- **Max Entities**: 50

## Diagram

```mermaid
erDiagram

    hash_tag_task_manager_actionitems {
        string ID PK
        int Updated_by FK
    }

    hash_tag_task_manager_aug2025actionitemformreport {
        string ID PK
    }

    hash_tag_task_manager_briannasopenactionitems {
        string ID PK
    }

    hash_tag_task_manager_davidsactionitems {
        string ID PK
        int Updated_by FK
    }

    hash_tag_task_manager_davidsopenactionitems {
        string ID PK
    }

    hash_tag_task_manager_goalsstrategiesreport {
        string ID PK
    }

    hash_tag_task_manager_hashtagssearchtermsorcategoriesreport {
        string ID PK
    }

    hash_tag_task_manager_miguelsactionitems {
        string ID PK
        int Updated_by FK
        int ParentTask FK
    }

    hash_tag_task_manager_miguelsopenactionitems {
        string ID PK
    }

    hash_tag_task_manager_openactionitemsformreport {
        string ID PK
    }

    hash_tag_task_manager_opengoalsstrategiesreport {
        string ID PK
    }

    hash_tag_task_manager_people {
        string ID PK
    }

    hash_tag_task_manager_taskupdatingsubformreport {
        string ID PK
        int Updated_by FK
    }

    hash_tag_task_manager_tysopenactionitems {
        string ID PK
    }

    hash_tag_task_manager_yessysopenactionitems {
        string ID PK
    }

    jobs_csv_aaronsopentodos {
        string ID PK
        int ToDoAssignedBy FK
        int Assigned_To FK
    }

    jobs_csv_accountreconciliationreport {
        string ID PK
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
    }

    jobs_csv_accountsreconcilopenchecks {
        string ID PK
        int Account_used_to_pay FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_achpredictor {
        string ID PK
        int JobID FK
        int Deposited_Into FK
    }

    jobs_csv_activeemployees {
        string ID PK
    }

    jobs_csv_activesubcontractorsandcompliance {
        string ID PK
    }

    jobs_csv_adptimekeepingreport {
        string ID PK
    }

    jobs_csv_advanceapprovalform1report {
        string ID PK
        int JobID FK
    }

    jobs_csv_advancerepayments22nd {
        string ID PK
        int SubContractor_Name FK
        int Employee_Name FK
    }

    jobs_csv_afs2023balancesheets {
        string ID PK
    }

    jobs_csv_afs2023expensesforpl {
        string ID PK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_afsaccountsreport {
        string ID PK
    }

    jobs_csv_afsalltimesheets {
        string ID PK
        int JobNumberHidden FK
        int Employee FK
    }

    jobs_csv_afsapforbalancesheet {
        string ID PK
        int AFS_Staff_W2_Employees FK
        int Individual_1099_Payees FK
    }

    jobs_csv_afsaropeninvoicesreport {
        string ID PK
        int Client1 FK
        int Property FK
    }

    jobs_csv_afsbctreconciliation {
        string ID PK
        int Payee_Corp_Govt FK
    }

    jobs_csv_afschartofaccountsreport {
        string ID PK
    }

    jobs_csv_afsexpensesreportforpl {
        string ID PK
        int Individual_1099_Payees FK
        int Expense_Type FK
    }

    jobs_csv_afsincomereportforpl {
        string ID PK
        int JobID FK
    }

    jobs_csv_afsjobsglideexportreport {
        string ID PK
        int Squadron_Leader FK
        int Client1 FK
    }

    jobs_csv_afsl2lrecoverycheckins {
        string ID PK
    }

    jobs_csv_afsmtreconciliation {
        string ID PK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_afsncbreconciliationopenchecksandcharges {
        string ID PK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_afsninjacheckindownload {
        string ID PK
    }

    jobs_csv_afspandlbills {
        string ID PK
        int Individual_1099_Payees FK
        int AFS_Staff_W2_Employees FK
    }

    jobs_csv_afspaymentstolidzloanbalance {
        string ID PK
        int Job_NumID2022 FK
    }

    jobs_csv_afspaymentstorisingreconciliationreport {
        string ID PK
        int Expense_Type FK
        int Job_NumID2022 FK
    }

    jobs_csv_afssimplecollectionsreport {
        string ID PK
        int Contact FK
        int Client1 FK
    }

    jobs_csv_afsstaffimpactdata {
        string ID PK
    }

    jobs_csv_afssubcontractors {
        string ID PK
        int Individual_Subcontractors FK
    }

    jobs_csv_afstimeclockapproval {
        string ID PK
        int Employee FK
        int Job_Number_Prop FK
    }

    jobs_csv_afswnadafy2025granttrackerreport {
        string ID PK
        int Expense_Type FK
        int Payee_Corp_Govt FK
    }

    jobs_csv_allincome {
        string ID PK
    }

    jobs_csv_allrisingpropsallinvoicesduefromafs {
        string ID PK
    }

    jobs_csv_alltasks {
        string ID PK
        int JobID FK
    }

    %% Relationships
    hash_tag_task_manager_miguelsactionitems ||--|| jobs_csv_tasks : "Parenttask"
    jobs_csv_accountreconciliationreport ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_accountreconciliationreport ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_accountreconciliationreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afstimeclockapproval ||--|| jobs_csv_employees : "Employee"
    jobs_csv_afs2023expensesforpl ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsalltimesheets ||--|| jobs_csv_employees : "Employee"
    jobs_csv_afsapforbalancesheet ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_afsapforbalancesheet ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afsapforbalancesheet ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsexpensesreportforpl ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afsexpensesreportforpl ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsmtreconciliation ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afsncbreconciliationopenchecksandcharges ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afspandlbills ||--|| jobs_csv_individual1099payees : "Individual 1099 Payees"
    jobs_csv_afspandlbills ||--|| jobs_csv_employees : "Afs Staff W2 Employees"
    jobs_csv_afspandlbills ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afspaymentstorisingreconciliationreport ||--|| rising_beta_expensetypes : "Expense Type"
    jobs_csv_afssimplecollectionsreport ||--|| jobs_csv_contacts : "Contact"
    jobs_csv_afswnadafy2025granttrackerreport ||--|| rising_beta_expensetypes : "Expense Type"
```
