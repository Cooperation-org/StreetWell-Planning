# All Rising Debits Report

## Overview

This document describes the table structure and form fields for the **All Rising Debits Report** in the Rising Beta system. This report tracks all expenses, payments, and debits for the organization.

## Table Fields

The report table contains the following fields:

- **Added Time** - Timestamp when the record was created
- **Property** - Property reference (dropdown)
- **Payee** - Payee reference (dropdown)
- **Date Paid** - Date when payment was made
- **Amount Paid** - Amount paid
- **Amount Due** - Amount due for the expense
- **Balance Due** - Remaining balance due (auto-calculated)
- **Transaction Date** - Date of the transaction
- **Transaction Amount** - Total transaction amount
- **Account Credited** - Account that was credited (dropdown)
- **Account Debited** - Account that was debited (dropdown)
- **Date Seed Draw Issued to Cover This Expense** - Date when seed draw was issued
- **Notes** - Additional notes
- **Description** - Expense description
- **Check #** - Check number
- **AFS Invoice #** - AFS invoice number
- **Upload Receipt** - File upload field for receipts
- **Expense Type** - Type of expense (dropdown)
- **Bundled Payment Amount** - Amount if part of bundled payment
- **Cost Center** - Cost center classification
- **Due Date** - Date when payment is due
- **Date Payment Cleared** - Date when payment was cleared
- **Payee Account (TEST MULTI FIELD)** - Payee account multi-field
- **(Retiring) Rising Account Debited** - Retiring/legacy field for Rising account debited
- **Employee Owed Reimbursement** - Employee reimbursement flag
- **Date Rising Reimbursed Employee** - Date when employee was reimbursed
- **Turnover?** - Turnover indicator (Yes/No)

## Form Fields

### Cost Center

Cost Center options:

- **Administration, Overhead & Debt Service**
- **Property Management & Maintenance**
- **Capital Investment: Property Acquisition & Renovation**

### Property Information

- **Property** - Dropdown with all properties
- **Unit/Suite/Apt#** - Unit, suite, or apartment number
- **Turnover?** - Yes/No indicator

### Billing Period

- **Billing Period Start Date** - Calendar date picker (dd-MMM-yyyy format)
- **Billing Period End Date** - Calendar date picker (dd-MMM-yyyy format)

### Payee Information

- **Payee** - Dropdown with all payees (required field)
- **Payee Account (Account Credited)** - Payee account that was credited
- **Payee Account (TEST MULTI FIELD)** - Payee account multi-field

### Expense Details

- **Expense Type*** - Dropdown with expense types (required field)
- **Description** - Text field for expense description
- **Notes** - Text field for additional notes

### Payment Information

- **Amount Due** - Number input (formatted as #,###,###.##)
- **Due Date** - Calendar date picker (dd-MMM-yyyy format)
- **Date Paid** - Calendar date picker (dd-MMM-yyyy format)
- **Amount Paid** - Number input (formatted as #,###,###.##)
- **Balance Due** - Auto-calculated field (read-only)
- **Date Payment Cleared** - Calendar date picker (dd-MMM-yyyy format)

### Bundled Payment

- **Part of Bundled Payment?** - Checkbox
- **Bundled Payment Amount** - Amount if part of bundled payment

### Account Information

- **(Retiring) Rising Account Debited** - Dropdown with accounts (retiring/legacy field)
- **Account Credited** - Dropdown with all accounts (Double Entry Bookkeeping)
- **Account Debited** - Dropdown with all accounts (Double Entry Bookkeeping)
- **Transaction Date** - Calendar date picker (dd-MMM-yyyy format)
- **Transaction Amount** - Number input (formatted as #,###,###.##) (Double Entry Bookkeeping)

### Payment Details

- **Check #** - Check number field
- **Upload Receipt** - Drag and drop or file input
  - Select File: DND or file input

### Project Tracking

- **Renovation Project SubTask #** - Number field (####### format)
- **AFS Invoice #** - AFS invoice number
- **Date Seed Draw Issued to Cover This Expense** - Calendar date picker (dd-MMM-yyyy format)

### Employee Reimbursement

- **Employee Owed Reimbursement** - Employee reimbursement indicator
- **Date Rising Reimbursed Employee** - Date when employee was reimbursed

### Bulk Edit Functions

- **Execute Bulk Edit** - Bulk edit action button
  - Currently, in combination with "Trigger Bulk Edit", this is scripted only to populate the "Transaction Amount" field with the value entered in the "Amount Paid" field
- **Trigger Bulk Edit** - Bulk edit trigger button
  - Currently, in combination with "Execute Bulk Edit", this is scripted only to populate the "Transaction Amount" field with the value entered in the "Amount Paid" field

## Field Notes

### Dropdown Data Sources

- **Property**: Dropdown contains all properties in the system
- **Payee**: Dropdown contains all payees (vendors, contractors, employees)
- **Expense Type**: Dropdown contains predefined expense type options
- **Account Credited**: Dropdown contains all accounts
- **Account Debited**: Dropdown contains all accounts
- **(Retiring) Rising Account Debited**: Dropdown contains all accounts (retiring/legacy field)

### Cost Center Classifications

The Cost Center field categorizes expenses into three main categories:

1. **Administration, Overhead & Debt Service** - Administrative and overhead expenses, debt service
2. **Property Management & Maintenance** - Property management and maintenance expenses
3. **Capital Investment: Property Acquisition & Renovation** - Capital expenses for property acquisition and renovation

### Bulk Edit Functionality

The bulk edit feature is currently configured to automatically populate the "Transaction Amount" field with the value from the "Amount Paid" field when both "Trigger Bulk Edit" and "Execute Bulk Edit" are used together.

## Related Files

- CSV Export: `actual Planning/All_Rising_Debits.csv`
