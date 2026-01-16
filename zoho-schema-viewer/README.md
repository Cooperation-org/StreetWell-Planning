# Zoho Schema Viewer

A Next.js application to view Zoho Creator schema diagrams and understand the migration strategy to the new ERP system.

## Overview

This application provides:
- **Landing Page**: Explains the LinkedTrust Team migration strategy (read-only CSV + double-entry booking system)
- **Diagram Viewer**: Browse and view all Entity Relationship Diagrams (ERD) from Zoho Creator
- **Navigation**: Easy access to all 19 chunked diagrams across 5 applications

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

```bash
npm install
```

### Development

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

### Build

```bash
npm run build
npm start
```

## Project Structure

```
zoho-schema-viewer/
├── app/
│   ├── api/
│   │   └── diagrams/
│   │       └── [slug]/
│   │           └── route.ts          # API route to serve markdown files
│   ├── diagrams/
│   │   ├── [slug]/
│   │   │   └── page.tsx              # Individual diagram viewer page
│   │   └── page.tsx                   # Diagrams index page
│   ├── globals.css                    # Global styles
│   ├── layout.tsx                     # Root layout with navigation
│   └── page.tsx                      # Landing page
├── package.json
├── next.config.js
├── tailwind.config.js
└── tsconfig.json
```

## Features

- **Responsive Design**: Works on desktop and mobile
- **Mermaid.js Integration**: Renders ERD diagrams interactively
- **Navigation**: Easy browsing of all diagrams
- **Migration Documentation**: Clear explanation of the migration strategy

## Migration Strategy

The application documents the LinkedTrust Team's approach:

1. **Read-Only CSV Integration**: All Zoho CSV exports imported as read-only reference data
2. **Double-Entry Booking System**: New ERP uses manual double-entry accounting for new transactions

This ensures data preservation, audit compliance, and financial integrity.

## Diagram Files

Diagrams are stored in `public/diagrams/` directory. 

### Copying Diagrams

After generating new diagrams in `zoho-creator-csv-export`, copy them to the Next.js app:

```bash
npm run copy-diagrams
```

Or manually copy from:
```
../zoho-creator-csv-export/output/mermaid-diagrams-chunked/*.md
```

To:
```
public/diagrams/
```

The API route serves these markdown files from `public/diagrams/` to the frontend for rendering.
