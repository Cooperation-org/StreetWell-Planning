# Rising-Beta - Mermaid ERD

**Application**: rising-beta
**Entities**: 60

## Diagram

```mermaid
erDiagram

    rising_beta_afsinvoicefixerreport {
        string ID PK
        float Balance_Due
        date Date_Paid
        string AFS_Invoice
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        date Date_Payment_Cleared
        date Due_Date
        int Payee FK
        int Property FK
    }

    rising_beta_afspaymentstorisingreconciliationreport {
        string ID PK
        float Amount_Paid
        string Income_Type
        datetime PropertyAdded_Time
        string Account_Debited_Or_Loan_Number
        string Account_Debited_Or_Loan_NumberEntity_Name
        date Date_Paid
        string Notes
        string Upload_Receipt_Statement_Here
        int Rising_Account_Credited FK
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_allentitynumbers {
        string ID PK
        string Entity_Identifier
        string Human_Beings_MultiSelect
        string OrganizationEntity_ID
        string OrganizationID
        int Organization FK
    }

    rising_beta_apafsinvoices {
        string ID PK
        string AFS_Invoice
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Cost_Center
        date Date_Paid
        string Description
        date Due_Date
        int Expense_Type FK
        int Property FK
    }

    rising_beta_appaymentsmadetoafs {
        string ID PK
        float Amount_Paid
        string Cost_Center
        date Date_Paid
        string Description
        string Retiring_Rising_Account_Debited
        int Payee FK
        int Account_Credited FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_apreportforbalancesheet {
        string ID PK
        float Amount_Due
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_archiveemployeeexpensereimbursementsd {
        string ID PK
        string Description
        float Amount_Paid
        date Date_Paid
        string Notes
        int Payee FK
        int Employee_Owed_Reimbursement FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_assetbaselinereportforperformanceanalysis {
        string ID PK
        string Address
        string Current_Status_for_RE_Models
        string RisingAssetID
        string Asset_Type_Simple
        string Current_or_Anticipated_1st_or_Only_Unit_Monthly_Rent_for_models
        string Current_or_Anticipated_2nd_Unit_Rent
        string Current_or_Anticipated_3rd_Unit_Rent
        date Purchase_Date
        int neighborhood FK
    }

    rising_beta_assetperformancedebitsreport {
        string ID PK
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        string Cost_Center
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_assetperformanceincomereport {
        string ID PK
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        date Billing_Period_End_Date
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_billsduenext30days {
        string ID PK
        datetime Added_Time
        float Amount_Due
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_bvaassetbaselinereport {
        string ID PK
        string Address
        bool MAHT_2024_Grant_Property
        string RisingAssetID
        bool Seed_Commons_GGRF_Grant_Property
        bool WNADA_2025_Grant_Property
        bool WNADA_Catchment_Property
        string Asset_Type_Simple
        date Purchase_Date
    }

    rising_beta_dec312023apreport {
        string ID PK
        string AFS_Invoice
        datetime Added_Time
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Cost_Center
        string Description
        date Due_Date
        int Payee FK
        int Entity_Accounts_TEST_MULTI_FIELD FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
        int Account_Credited FK
    }

    rising_beta_employeeexpensereimbursementsdue {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Description
        float Balance_Due
        string Date_Rising_Reimbursed_Employee
        int Payee FK
        int Employee_Owed_Reimbursement FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_entityaccountsreport {
        string ID PK
        string Entity_Indentifier_Test_MULTI
        string Entity_NameID
        string EntityAccountIdentifier
        int Entity_Name FK
    }

    rising_beta_expensereportforpls {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Upload_Receipt
        string Cost_Center
        string Description
        string Notes
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_expensetypes {
        string ID PK
        string Expense_Types
    }

    rising_beta_historicalincomedatafor20242035proforma {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        date Due_Date
        string Income_Type
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_historicdatafor20242033proforma {
        string ID PK
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        string Cost_Center
        string Description
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_humanbeings {
        string ID PK
        string Address
        string EntityNumberEntryLinkingForm
        string Name
        string Roles
        string Email
        string Phone_Number
    }

    rising_beta_incomedataforanalyses {
        string ID PK
        float Amount_Paid
        string Description
        string Income_Type
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        float Bundled_Invoice_Amount
        date Date_Paid
        date Date_Posted
        int Property FK
    }

    rising_beta_incomereportforpls {
        string ID PK
        float Amount_Due
        float Amount_Paid
        string Description
        string Income_Type
        date Statement_Transaction_Date
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Account_Credited FK
        int Account_Debited FK
        int Property FK
    }

    rising_beta_leasedetailsubformreport {
        string ID PK
        date Lease_End_Date
        date Lease_Start_Date
        float Monthly_Rent
        string Tenant_Move_out_Date
        string Upload_Lease
        int Properties FK
        int Tenant FK
    }

    rising_beta_mahtexpensereport {
        string ID PK
        float Amount_Due
        float Amount_Paid
        string Cost_Center
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        date Due_Date
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_miguelsrisingdoubleentrybookkeepingreport {
        string ID PK
        datetime Added_Time
        float Amount_Paid
        float Balance_Due
        date Date_Paid
        float Transaction_Amount
        string Billing_Period_End_Date
        string Billing_Period_Starttart
        string Cost_Center
        int Payee FK
        int Account_Debited FK
        int Account_Credited1 FK
        int Expense_Type FK
        int Property FK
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

    rising_beta_risingrenovationbvaprojectcosts {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Description
        string Renovation_Project_SubTask
        int Expense_Type FK
        int Property FK
    }

    rising_beta_securitydepositreportforbalancesheet {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        string Income_Type
        date Date_Paid
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_seedloandisbursementtrackers {
        string ID PK
        date Date_Disbursed
        date Date_Requested
        float Disbursement_amount
        string Notes
        string Property
        string Purpose
        int Loan_Number FK
    }

    rising_beta_staffs {
        string ID PK
    }

    rising_beta_tenantinvoicingreport {
        string ID PK
        float Amount_Due
        float Amount_Paid
        float Balance_Due
        string Description
        date Due_Date
        string Income_Type
        string PropertyRisingAssetID
        date Statement_Transaction_Date
        int Tenant_Or_Other_Payor FK
    }

    rising_beta_todaysncbbalancereport {
        string ID PK
        float Current_Available_Balance
        datetime Date_Time
    }

    rising_beta_transactiondatestraighteningoutreport {
        string ID PK
        date Due_Date
        string Income_Type
        datetime Modified_Time
        date Billing_Period_End_Date
        date Billing_Period_Starttart
        date Date_Paid
        date Date_Posted
        string Unit_Suite
        int Tenant_Or_Other_Payor FK
        int Property FK
    }

    rising_beta_unreconciledrisingbillspaidbutnotcleared {
        string ID PK
        float Amount_Due
        float Amount_Paid
        date Date_Paid
        string Description
        date Due_Date
        string Bundled_Payment_Amount
        string Date_Payment_Cleared
        string Property
        int Payee FK
        int Expense_Type FK
        int Retiring_Rising_Account_Debited FK
    }

    rising_beta_wnada2025propertyexpenses {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Upload_Receipt
        string Description
        string PropertyAddress
        bool PropertyWNADA_2025_Grant_Property
        bool PropertyWNADA_Catchment_Property
        string Unit_Suite_AptNo
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    rising_beta_wnadafy2025grantrisingexpensetracker {
        string ID PK
        float Amount_Paid
        date Date_Paid
        string Upload_Receipt
        string Description
        string PropertyRisingAssetID
        bool PropertyWNADA_2025_Grant_Property
        bool PropertyWNADA_Catchment_Property
        int Payee FK
        int Expense_Type FK
        int Property FK
    }

    %% Relationships
    rising_beta_afsinvoicefixerreport ||--|| streetwell_payees : "Payee"
    rising_beta_allentitynumbers ||--|| rising_beta_organizations : "Organization"
    rising_beta_archiveemployeeexpensereimbursementsd ||--|| streetwell_payees : "Payee"
    rising_beta_archiveemployeeexpensereimbursementsd ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingdebits ||--|| streetwell_payees : "Payee"
    rising_beta_risingdebits ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_risingexpensedataforanalyses ||--|| streetwell_payees : "Payee"
    rising_beta_risingexpensedataforanalyses ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_apafsinvoices ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_appaymentsmadetoafs ||--|| streetwell_payees : "Payee"
    rising_beta_appaymentsmadetoafs ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_apreportforbalancesheet ||--|| streetwell_payees : "Payee"
    rising_beta_apreportforbalancesheet ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_assetbaselinereportforperformanceanalysis ||--|| rising_beta_neighborhoods : "Neighborhood"
    rising_beta_assetperformancedebitsreport ||--|| streetwell_payees : "Payee"
    rising_beta_assetperformancedebitsreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_billsduenext30days ||--|| streetwell_payees : "Payee"
    rising_beta_billsduenext30days ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_dec312023apreport ||--|| streetwell_payees : "Payee"
    rising_beta_dec312023apreport ||--|| jobs_csv_fields : "Entity Accounts Test Multi Field"
    rising_beta_dec312023apreport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_employeeexpensereimbursementsdue ||--|| streetwell_payees : "Payee"
    rising_beta_employeeexpensereimbursementsdue ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_expensereportforpls ||--|| streetwell_payees : "Payee"
    rising_beta_expensereportforpls ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_historicdatafor20242033proforma ||--|| streetwell_payees : "Payee"
    rising_beta_historicdatafor20242033proforma ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_leasedetailsubformreport ||--|| jobs_csv_properties : "Properties"
    rising_beta_mahtexpensereport ||--|| streetwell_payees : "Payee"
    rising_beta_mahtexpensereport ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_miguelsrisingdoubleentrybookkeepingreport ||--|| streetwell_payees : "Payee"
    rising_beta_miguelsrisingdoubleentrybookkeepingreport ||--|| rising_beta_expensetypes : "Expense Type"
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
    rising_beta_risingrenovationbvaprojectcosts ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_unreconciledrisingbillspaidbutnotcleared ||--|| streetwell_payees : "Payee"
    rising_beta_unreconciledrisingbillspaidbutnotcleared ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_wnada2025propertyexpenses ||--|| streetwell_payees : "Payee"
    rising_beta_wnada2025propertyexpenses ||--|| rising_beta_expensetypes : "Expense Type"
    rising_beta_wnadafy2025grantrisingexpensetracker ||--|| streetwell_payees : "Payee"
    rising_beta_wnadafy2025grantrisingexpensetracker ||--|| rising_beta_expensetypes : "Expense Type"
```
