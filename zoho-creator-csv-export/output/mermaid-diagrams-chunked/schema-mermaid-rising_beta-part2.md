# Rising-Beta - Part 2 - Mermaid ERD

**Application**: rising-beta
**Entities**: 25 (showing 26-50 of 60) + 2 related entities from other applications
**Total Entities Shown**: 27
**Part**: 2 of 3
**Relationships**: 17

> **Note**: This diagram includes related entities from other applications to show cross-application relationships.

## Diagram

```mermaid
erDiagram

    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    rising_beta_neighborhoods {
        string ID PK
        string Baltimore_Neighborhood
    }

    rising_beta_newplwtenantinvoice {
        string ID PK
        float Amount_Due
        float Amount_Paid
        string Description
        string Income_Type
        datetime PropertyAdded_Time
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_organizations {
        string ID PK
        string Address
        string Entity_IDID
        string OrganizationRoles
        string Organization_Name
        string Email
        string Phone_Number
        int Entity_ID FK
    }

    rising_beta_pastdueinvoices {
        string ID PK
        float Amount_Due
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_pastduerisingbillsdue {
        string ID PK
        float Amount_Due
        string Description
        date Due_Date
        float Amount_Paid
        float Balance_Due
        float Bundled_Payment_Amount
        string Date_Paid
        string Entity_Accounts_TEST_MULTI_FIELD
        int Payee FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
        int Property FK
    }

    rising_beta_payeesvendorscontractorsemployeesreport {
        string ID PK
        string Individual_Name
        string Company_Name
    }

    rising_beta_proformabuilders {
        string ID PK
        int Asset_Number
        date Date_Purchased
        date Date_Rented
        string Address
    }

    rising_beta_properties {
        string ID PK
        datetime Added_Time
        string Address
        string Current_Status_for_RE_Models
        string RisingAssetID
        string Current_Lease_Date
        string Current_Tenant_2nd_Unit_Lease_Start_Date
        string Current_or_Anticipated_1st_or_Only_Unit_Monthly_Rent_for_models
        string Current_or_Anticipated_2nd_Unit_Rent
    }

    rising_beta_propertymaintenancerequests {
        string ID PK
        string Address
        string Ticket_field
        string users
    }

    rising_beta_propertymaintenancerequests1 {
        string ID PK
        string Maintenance_Category
        string Name
        string Short_description_of_the_problem
        bool emergencycheckbox
        string Please_upload_photos_or_videos_of_the_problem_here
        int Property FK
    }

    rising_beta_risingarforbalancesheet {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        date Due_Date
        string Income_Type
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_risingassetrenocostsdepreciationreport {
        string ID PK
        string AFS_Invoice
        float Amount_Paid
        string Cost_Center
        date Date_Paid
        date PropertyPurchase_Date
        float PropertyPurchase_Price_incl_closing_costs
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_risingassetrenovationcarryingcostsreport {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        string Cost_Center
        string Description
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_risingbillsduetoday {
        string ID PK
        float Amount_Due
        string Description
        date Due_Date
        string Amount_Paid
        string Date_Paid
        string Property
        int Payee FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
    }

    rising_beta_risingcarryingcostsreport {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Description
        string Upload_Receipt
        string Cost_Center
        int Expense_Type FK
        int Property FK
    }

    rising_beta_risingchartofaccountsreport {
        string ID PK
        string Account_Category
        string Account_Description
        int Account_Number
    }

    rising_beta_risingdebits {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        date Date_Paid
        float Transaction_Amount
        date Transaction_Date
        string Upload_Receipt
        int Payee FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Account_Debited FK
        int Property FK
    }

    rising_beta_risingdoubleentrybookkeepingreport {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        float Transaction_Amount
        date Transaction_Date
        string Upload_Receipt
        string Billing_Period_End_Date
        int Payee FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Account_Debited FK
        int Property FK
    }

    rising_beta_risingemployees {
        string ID PK
        string Email
        string Gender
        float Hourly_Wage
        string Name
        string Racial_Category
    }

    rising_beta_risingexpensecoadoubleentryreport {
        string ID PK
        date Date_Paid
        float Transaction_Amount
        date Date_Payment_Cleared
        string Description
        int Payee FK
        int Account_Debited FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_risingexpensedataforanalyses {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        string Cost_Center
        string Description
        string Unit_Suite_AptNo
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_risingincomecoadoubleentryreport {
        string ID PK
        string Description
        string Income_Type
        date Statement_Transaction_Date
        float Transaction_Amount
        date Date_Posted
        int Tenant_Or_Other_Payor FK
        int Account_Credited FK
        int Account_Debited FK
        int Property FK
    }

    rising_beta_risingincomecreditsreport {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        string PropertyAddress
        int Rising_Account_Credited FK
        int Account_Credited FK
        int Tenant_Or_Other_Payor FK
        int Account_Debited FK
        int Property FK
    }

    rising_beta_risingpropertyrecordsaudits {
        string ID PK
        datetime Added_Time
        string Address
        string Property_Record_Audits_Updates
        string RisingAssetID
        string AFS_Renovation_Contract
        string Deed
        string Impermeable_Area_Sq_Footage
        string Number_Existing_Trees
    }

    rising_beta_risingpropertyrentalregistrationsreport {
        string ID PK
        int License
        date License_Expiration_Date
        date License_Issue_Date
        string Upload_License
        string Apartment
        date Inspection_Date
        string Upload_Registration_Inspection
        int Property FK
    }

    %% Related entities from streetwell
    streetwell_payees {
        string ID PK
        string Payee_Vendor
    }

    %% Relationships
    rising_beta_risingdebits ||--|| streetwell_payees : "Payee"
    rising_beta_risingdebits ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingexpensedataforanalyses ||--|| streetwell_payees : "Payee"
    rising_beta_risingexpensedataforanalyses ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_pastduerisingbillsdue ||--|| streetwell_payees : "Payee"
    rising_beta_pastduerisingbillsdue ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingassetrenovationcarryingcostsreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingassetrenovationcarryingcostsreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingassetrenocostsdepreciationreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingassetrenocostsdepreciationreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingbillsduetoday ||--|| streetwell_payees : "Payee"
    rising_beta_risingbillsduetoday ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingcarryingcostsreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingdoubleentrybookkeepingreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingdoubleentrybookkeepingreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingexpensecoadoubleentryreport ||--|| streetwell_payees : "Payee"
    rising_beta_risingexpensecoadoubleentryreport ||--|| rising_beta_expensetypes : "Expense Type"
```
