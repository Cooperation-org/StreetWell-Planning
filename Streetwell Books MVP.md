# Streetwell Books **Open Source Financial Software for Construction & Property Management**

## Project Overview

Streetwell Books is an open-source financial platform inspired by QuickBooks, tailored specifically for companies that build and manage housing. Its mission is to simplify and streamline financial operations for construction teams, with tools built around real-world workflows and budgets.

This project has two tracks:

* **MVP**: A focused, high-level QuickBooks clone customized for the construction and property space.  
* **Vision**: A credible long-term platform for Streetwell's internal operations and external ecosystem adoption.

## MVP Scope

The MVP replicates the core structure of QuickBooks but simplifies and adapts it for construction-first businesses.

### 1\. Transactions

* Double-entry accounting system  
* Chart of accounts  
* General ledger \+ manual journal entries  
* Bank statement import (CSV to start)

### 2\. Sales

* Invoicing system (basic line-item editor)  
* Payment status tracking (partial/paid/unpaid)

### 3\. Expenses

* Bill entry and vendor tracking  
* Attachment support for receipts  
* Budget category tagging (e.g., flooring, framing, HVAC)

### 4\. Customers

* Basic CRM for customers, vendors, and partners  
* Customer-level history of sales and communications  
* Support for grouping by construction project

### 5\. Reports

* Core financials: P\&L, Balance Sheet, Cash Flow  
* Construction-specific views: budget vs. actuals by project  
* Exportable in CSV, JSON

### 6\. AI Teaser Feature

* **"Smart Budget Forecast" Prototype**: Based on prior Streetwell projects, the system suggests adjustments (e.g., “Your flooring costs for this unit type in 2025Q2 should be 6% higher than baseline”).

### 7\. Bonus: QuickBooks-Compatible Export

* Ability to export core data (chart of accounts, transactions, customers, invoices) into **QuickBooks standard import formats** (IIF or CSV)  
* Enables easy migration into or out of Streetwell Books

## Open Source & Hosting Strategy

* Licensed under MIT or Apache 2.0  
* **Self-Host Option**: For builders and devs who want control (free, open source)  
* **Hosted SaaS Option**: For companies who prefer not to manage infrastructure, includes:  
  * Secure backups  
  * Integrated payment features  
  * Enhanced AI tools (future)

## Marketing Website

A high-quality SaaS-style landing page will communicate trust and vision:

* **Headline**: *“Accounting built for builders.” or similar*  
* Feature blocks: Fast invoicing, budget tracking, export options, open source  
* Credibility: “Used by Streetwell for real-world development projects”  
* Call-to-Action: “Run it yourself or let us host it for you.”

## Phase 1: MVP Build

### Goals

* Ship a usable version for internal Streetwell testing  
* Match the key concepts of QuickBooks  
* Deliver marketing and positioning assets to make it feel real

### Milestones

1. **Scaffold Core Models**  
   * Transactions, accounts, customers, invoices, expenses

   

2. **Build First UI Pass**  
   * Dashboard, list views, data entry flows

   

3. **Reporting Engine**  
   * Build basic P\&L and project-level reports

   

4. **AI Budget Suggestion (POC)**  
   * Small local model or heuristic-based rule

   

5. **QuickBooks Export**  
   * IIF or CSV export compatibility

   

6. **Launch Marketing Page**  
   * Final design, deploy (copy \+ design happens throughout platform build phases)

### Timeline

* Estimated build: 8–12 weeks

### Budget

* Estimated total cost for a 12-week build, including the 1-page marketing site: **$100,000**

