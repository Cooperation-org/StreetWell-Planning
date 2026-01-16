Finance / Bookkeeping / 2x Entry / COA
STATEMENT OF WORK (SOW)
Project:		StreetWell Books — Phase 1
Client: 		StreetWell
Vendor:	 	LinkedTrust
Effective Date: 	January 12, 2026

STAGE 1 OBJECTIVES
Objective #1: Open Source Orientation & Sustainability
Articulate StreetWell’s open-source–first orientation as a guiding principle for the entire StreetWell technology ecosystem, beginning with the Phase 1 finance and bookkeeping module.
This objective includes:
Clarifying how open-source thinking informs system architecture, data models, and interoperability across future StreetWell tools
Establishing guardrails to ensure Phase 1 design decisions align with long-term openness, portability, and cooperative trust
Framing a credible, values-aligned approach to financial sustainability based on services (e.g., hosting, support, customization, training) rather than proprietary lock-in
Phase 1 is not expected to finalize licensing, governance, or contribution models. Instead, it should clearly document the directional commitment, assumptions, and open questions that will guide subsequent phases.

Objective #2: Double-Entry Bookkeeping MVP (Rising, LLC Test Case)
As a test case for a future MVP to be offered to cooperative customers, design and implement a double-entry bookkeeping application for Rising, LLC, with the following capabilities:
1. Transaction Entry
A single canonical transaction interface where a bookkeeper or authorized user enters:
Transaction Date
Account Credited
Account Debited
Transaction Amount
Transaction Description (free-text)
Income / Expense Type (lookup field)
Check Number or Reference ID (optional)
Receipt Upload (optional)
Payment bundling and/or transaction splitting (as needed)
Note:
Categorization by account class (Asset, Liability, Income, Expense, Equity) may be implicit via the Chart of Accounts or explicitly selectable, depending on implementation clarity.

2. Automated Financial Reporting
System-generated, read-only dashboards that display near–real-time financial outputs, including:
Profit & Loss (P&L) Statements
Balance Sheets
Additional reports may include:
Accounts Payable (A/P)
Accounts Receivable (A/R)
Cashflow Projections
Balance Sheet Inflows and Outflows

3. Custom Reporting Capability
Enable finance managers to generate custom reports or dashboards using the underlying transaction and account data, without modifying source records.

Objective #3: Team Formation, Roles, and Economic Alignment
Use Phase 1 as an opportunity to intentionally shape the working team and collaboration structure, including early movement toward:
Clear role definition and areas of responsibility
Shared expectations around decision-making and authority
Transparent conversations about compensation, contribution, and value creation
Exploration of longer-term equity-sharing or participation frameworks (e.g., profit share, ownership, or cooperative alignment), without requiring final agreements in Phase 1
This objective recognizes that the success of the software—and the broader StreetWell platform—depends as much on durable human and economic alignment as on technical execution.

Phase 1 Framing
This Phase 1 implementation is intended to:
Establish a clean, auditable double-entry foundation
Serve as a shared learning and alignment exercise
Define reusable patterns for future StreetWell finance and operational modules
This work is exploratory and iterative by design. The resulting system may be extended, refactored, or replaced in future phases.

👆🏻up there is cleaned up SOW language

👇🏻down here are thoughts, notes, ideas, musings, etc
Some notes/ideas going forward:
We are starting this work at the beginning of 2026.  I think it is a good idea to build and start using the SASS (Software As A Service)new very simple StreetWellRising 2x/CoA ledger entry app  as soon as it looks reasonably ready (caveating “readiness” with my point below about CPA input and review)
Separately, organize all of Rising’s old (2022-2025) ledger entries into a clean 6-8 column spreadsheet
Once we have built some learnings, systems  and standards from the building of the new tool, begin cleaning up, correcting, completing the old data for integration into the new tool

CPA alignment and values fit.
All of this suggests we’ll need input, advice, certification, or close collaboration with CPAs who are fluent in industry-standard accounting frameworks (including GAAP and canonical double-entry models), while also being open to new approaches to transparency, auditability, and cooperative governance. Identifying professionals who can operate comfortably within an early-stage, values-aligned environment will be critical to long-term success.
Wondering if any’all have any ideas about where we might findCPAs who will thrive in the kind of Slicing Pie / LinkedTrust / early-stage cooperative startup environment we’re imagining?
Auditability as a Core Design Goal (and Its Risks) — and the Case for Crypto Thinking
A key goal of this work is creating finance software that is seamlessly—and ideally continuously—auditable. This opens up powerful possibilities for transparency and trust with co-op workers, tenants, investors, grantors, government partners, and potentially the public.
At the same time, radical transparency carries real risks if it is not thoughtfully designed. Raw financial data, taken out of context, can generate noise, false conclusions, misleading narratives, or even bad-faith accusations that undermine trust rather than build it. Transparency without structure can create confusion rather than clarity.
Equally important, openness must be balanced with security, privacy, and operational safety. Not all data should be universally exposed in the same way, at the same level of granularity, or to the same audiences. A well-designed system must protect sensitive information, prevent misuse, and ensure that transparency strengthens—not compromises—the organization and the people within it.
This tension suggests the need for a deliberate architectural approach.
One useful frame comes from blockchain and distributed-ledger thinking—not necessarily as a technology choice, but as a philosophy around verifiability, data sanctity, provenance, and immutability. The crypto community has spent years grappling with how to make open, trust-minimized systems usable by humans, and how to clearly separate shared facts from interpretation and narrative.
In that spirit, StreetWell’s goal is to distinguish between two layers:
A verifiable ledger layer, where financial inputs are traceable, attributable, timestamped, and resistant to quiet manipulation or retroactive alteration
An interpretation layer, where curated dashboards, summaries, permissions, and narratives help different stakeholders make sense of the data in ways that are relevant, responsible, and secure
All underlying financial data should be verifiable and open to inspection and questioning, while access, presentation, and aggregation are intentionally designed to balance transparency with security and context.
StreetWell will therefore build its own tools and dashboards to maximize signal for specific stakeholders—co-op members, tenants, investors, neighbors, and public partners—without exposing sensitive information or encouraging misinterpretation.
Finally, this work raises deeper questions of incentives and governance. The most effective open financial systems do not rely on transparency alone; they incorporate game-theoretic thinking and incentive design to reward good-faith participation, accurate interpretation, and mission-aligned behavior.
Phase 1 does not attempt to resolve these questions fully. Instead, it names them as core design considerations that should guide how StreetWell builds auditable, trustworthy, secure, and human-centered financial infrastructure over time.

Definitions:
“StreetWell” is a shared services co-op of co-ops.  Some of the services it offers its co-op members are:
bookkeeping /finance platform (“software”)
construction proj mgmt
Co-op dev, governance and admin consulting and tools

StreetWell has accounting software product/service it shares/sells to member co-ops.
And then StreetWell has its own books.

Right now, we’re focused on the finance/bookkeeping MVP StreetWell will offer its member co-ops.  We are not (for the purposes of this project) focusing on SW’s books themselves.

For the purposes of moving forward, we will use Rising LLC’s books (in other wordRising will be StreetWell’s first test co-op “customer”).  Rising books sources or current tools include (note, we are in this moment trying to correct for an old problem Rising has, which is it has been entering expenses and income into two different forms/tables, which is not the way 2x entry bookkeeping works). So Rising enters its
income (revenues, grants and loan proceeds) with this form
Which can be seen in this income report
Expense (operating expenses, loan principal and interest payments) with this form
Which can be seen in this expense report

We have been working converting Rising’s books from the old single entry cash accounting mess to clean 2x entry accrual.  We have created a section at the very bottom of the above forms where we are entering each transaction the new 2x entry way in anticipation of conversion;



And so, we at the moment have two ways of pulling together our financials:
The old way
The new way

Another example of a cool tool

 Purpose
This Statement of Work defines the scope, steps, and deliverables for 


StreetWell Books – Phase 1, a read-only financial system that becomes StreetWell’s single source of truth for investor-grade financial reporting.
Phase 1 replaces fragmented spreadsheets and Zoho-based reporting with a fully reconciled double-entry ledger and dashboards, designed for leadership, operations, and capital review.

2. Accounting System (Required Standard)
StreetWell Books will be built on a formal double-entry general ledger system.
System approach:
A chart of accounts–based general ledger
Every transaction recorded with balanced debits and credits
Property-level and portfolio-level sub-ledgers
Trial balance, cash flow, and budget reporting derived directly from the ledger
All reports generated from reconciled ledger data (no derived or ad-hoc math)
Accounting model used:
Standard accrual-based double-entry bookkeeping
GAAP-aligned structure suitable for CPA review and investor diligence
Ledger-first architecture (dashboards are views, not sources of truth)

STAGE 1 — READ-ONLY FINANCIAL SYSTEM
Objective
Create a clear, reconciled, read-only view of StreetWell’s financial reality by consolidating all existing data into a structured ledger without changing current operational workflows.

3. Scope of Work – Stage 1
3.1 Data Import & Validation
Import historical financial and project data from:
Zoho exports
Existing spreadsheets and files
Normalize all data into the general ledger structure
Validate completeness and internal consistency
Reconcile totals against source records
Identify and document gaps, assumptions, and inconsistencies

3.2 Double-Entry Ledger Reconstruction
Configure a proper chart of accounts (not previously in place)
Reconstruct historical transactions using double-entry accounting
Track and reconcile:
Property acquisition costs
Construction and operating expenses
Capital contributions
Loans and balances
Cash inflows and outflows
Ensure all accounts reconcile at both:
Property level
Portfolio level

3.3 Read-Only Financial Dashboards
Portfolio-level financial summary
Budget vs. actual reporting derived from the ledger (not Excel-based)
Cash flow reporting
Property-level drill-downs
Designed for:
Investor conversations
Executive review
Internal financial alignment

3.4 Cooperative Equity Tracking (New Capability)
This stage introduces financial capabilities not previously implemented.
Record historical stakeholder contributions:
Cash
Time
Resources
Apply agreed contribution-to-equity logic
Calculate current equity allocations
Display contribution history and ownership distribution

3.5 Controls, Auditability & Access
Read-only access for non-administrative users
No editing of financial records in Stage 1
Introduction of audit-ready structures, including:
Clear account definitions
Transaction-level traceability
Property-level sub-ledgers

4. Stage 1 Deliverables
Upon completion of Stage 1, the following will be delivered:
Reconciled Double-Entry Ledger (Read-Only)


Fully balanced historical records
Property- and portfolio-level views
Read-Only Financial Dashboards


Portfolio summary
Budget vs. actual
Cash flow
Property drill-downs
Cooperative Equity Module (Read-Only)


Contribution tracking
Current equity allocations
Transparent calculation logic
Data Reconciliation Report


Confirmation that imported totals match source data
Documentation of assumptions, corrections, and gaps
System Documentation


Ledger structure
Chart of accounts
Accounting assumptions
Dashboard definitions
Known limitations

STAGE 2 — SOURCE OF TRUTH / OPERATIONAL SYSTEM
Objective
Transition StreetWell Books from a read-only reference system into the official system of record used by the team for all new financial activity.

5. Scope of Work – Stage 2
5.1 Enable Operational Use
Grant controlled write access to authorized users
Define role-based permissions
Establish governance and review workflows

5.2 Live Transaction Entry
Record all new financial activity directly in the ledger
Enforce double-entry rules on every transaction
Eliminate parallel systems (spreadsheets, Zoho) as sources of truth

5.3 Ongoing Reporting & Controls
Real-time dashboards driven by live ledger data
Continuous reconciliation processes
Audit-ready financial records

5.4 Equity & Ownership Management
Ongoing contribution tracking
Automatic equity recalculation based on agreed rules
Real-time ownership visibility

6. Stage 2 Deliverables
Fully operational double-entry ledger
StreetWell Books designated as the official source of truth
Live financial dashboards
Updated documentation reflecting operational usage


Supporting Materials
Conceptual screens and early visuals are available in this Figma file: 
Figma
Zoho Schema


Why this version works
Shorter and sharper (removes repetition and narrative)
Ledger-first clarity (investors and CPAs will immediately trust it)
Explicit system choice (no ambiguity about accounting rigor)
Clearly phased and testable


Enter a rent payment (showing new 2x/COA entry at bottom of form)
Enter loan proceeds (“)
Enter an expense payment(“)
Enter a loan payment (maybe we will take this moment to make a payment to Seed Commons)(“)
Generate 2025 final Rising P&L and Balance sheet
using the old template
Using the new template

