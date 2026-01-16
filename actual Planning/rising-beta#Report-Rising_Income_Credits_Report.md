# Rising Income Credits Report

## Overview

This document describes the table structure and form fields for the **Rising Income Credits Report** in the Rising Beta system.

## Table Fields

The report table contains the following fields:

- **Added Time** - Timestamp when the record was created
- **Statement/Transaction Date** - Date of the statement or transaction
- **Address** - Property address
- **Property** - Property reference (dropdown)
- **Unit/Suite/APT #** - Unit, suite, or apartment number
- **Tenant (Or Other Payor)** - Tenant or other payor reference (dropdown)
- **Entity Account Name/Number/Identifier** - Entity account identifier
- **Income Type** - Type of income (dropdown)
- **Description** - Transaction description
- **Amount Due** - Amount due for the transaction
- **Amount Paid** - Amount paid
- **Due Date** - Date when payment is due
- **Date Paid** - Date when payment was made
- **Transaction Amount** - Total transaction amount
- **Account Debited (Or Loan Number)** - Account debited or loan number (retired field)
- **Date Payment Posted** - Date when payment was posted
- **Bundled Invoice Amount** - Amount if part of bundled invoice
- **Rising Account Credited** - Rising account that was credited (dropdown)
- **Balance Due** - Remaining balance due (auto-calculated)
- **Upload Receipt/Statement Here** - File upload field for receipts/statements
- **Account Debited** - Account that was debited (dropdown)
- **Account Credited** - Account that was credited (dropdown)

## Form Fields

### Property Information

- **Property** - Dropdown with all properties
- **Unit/Suite/Apt #** - Radio buttons with options:
  - A
  - B
  - C
  - Common Area
  - Other

### Payor Information

- **Tenant (Or Other Payor)*** - Dropdown with all tenants (required field)

### Transaction Details

- **Statement/Transaction Date** - Calendar date picker
- **Billing Period Start Date** - Calendar date picker
- **Billing Period End Date** - Calendar date picker
- **Income Type** - Dropdown with predefined options
- **Description** - Text field
- **Notes** - Text field

### Payment Information

- **Amount Due** - Number input
- **Due Date** - Calendar date picker
- **Amount Paid** - Number input
- **Date Paid** - Calendar date picker
- **Balance Due** - Auto-calculated field (read-only)
- **Date Payment Posted** - Calendar date picker

### Account Information

- **Rising Account Credited** - Dropdown with all accounts
- **Account Credited** - Dropdown with all accounts (Double Entry Books)
- **Account Debited** - Dropdown with all accounts (Double Entry Books)
- **Transaction Amount** - Number input (Double Entry Books)

### File Upload

- **Upload Receipt/Statement Here** - Drag and drop or file input
  - Select File: DND or file input

### Bundled Invoice

- **Part of Bundled Invoice/Payment?** - Checkbox
  - Check this box if tenant or customer paid this payment along with other invoices - for example, if the tenant paid the rent and the water bill together, or the rent and a late charge together.

### Retired Fields

- **Account Debited (Or Loan Number)** - Dropdown with accounts (retired/legacy field)

## Field Notes

### Dropdown Data Sources

- **Property**: Dropdown contains all properties in the system
- **Tenant (Or Other Payor)***: Dropdown contains all tenants
- **Income Type**: Dropdown contains predefined income type options
- **Rising Account Credited**: Dropdown contains all Rising accounts
- **Account Credited**: Dropdown contains all accounts
- **Account Debited**: Dropdown contains all accounts
- **Account Debited (Or Loan Number)**: Dropdown contains all accounts (retired field)

## Related Files

- CSV Export: `actual Planning/Rising_Income_Credits_Report.csv`
