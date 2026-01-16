import Link from 'next/link';

export default function Home() {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="prose prose-lg max-w-none">
        <h1 className="text-4xl font-bold text-gray-900 mb-8">
          Zoho Creator Schema Migration
        </h1>
        
        <div className="bg-blue-50 border-l-4 border-blue-400 p-6 mb-8">
          <h2 className="text-2xl font-semibold text-blue-900 mb-4">
            LinkedTrust Team Migration Strategy
          </h2>
          <p className="text-blue-800 mb-4">
            This application provides a comprehensive view of the Zoho Creator database schema 
            as we migrate to our new ERP system.
          </p>
        </div>

        <section className="mb-12">
          <h2 className="text-3xl font-bold text-gray-900 mb-6">
            Migration Approach: Read-Only CSV + Double-Entry Booking System
          </h2>
          
          <div className="bg-white rounded-lg shadow-md p-8 mb-8">
            <h3 className="text-2xl font-semibold text-gray-800 mb-4">
              Phase 1: Read-Only CSV Integration
            </h3>
            <p className="text-gray-700 mb-4">
              All CSV exports from Zoho Creator will be imported into the new ERP system as 
              <strong className="font-semibold"> read-only reference data</strong>. This approach ensures:
            </p>
            <ul className="list-disc list-inside space-y-2 text-gray-700 mb-6">
              <li><strong>Data Preservation:</strong> Complete historical records from Zoho are maintained without modification</li>
              <li><strong>Audit Trail:</strong> Original Zoho data remains intact for compliance and verification</li>
              <li><strong>Reference Access:</strong> Users can view historical transactions, invoices, and records exactly as they existed in Zoho</li>
              <li><strong>Zero Data Loss:</strong> No risk of losing or corrupting historical data during migration</li>
            </ul>
          </div>

          <div className="bg-white rounded-lg shadow-md p-8 mb-8">
            <h3 className="text-2xl font-semibold text-gray-800 mb-4">
              Phase 2: User Double-Entry Booking System
            </h3>
            <p className="text-gray-700 mb-4">
              The new ERP system implements a <strong className="font-semibold">double-entry accounting system</strong> 
              where users manually enter new transactions. This provides:
            </p>
            <ul className="list-disc list-inside space-y-2 text-gray-700 mb-6">
              <li><strong>Accurate Financial Records:</strong> Every transaction has balanced debits and credits</li>
              <li><strong>User Control:</strong> Team members enter transactions with full understanding of the accounting impact</li>
              <li><strong>Data Quality:</strong> Manual entry ensures data accuracy and proper categorization</li>
              <li><strong>Audit Compliance:</strong> Complete audit trail for all new transactions</li>
              <li><strong>Financial Integrity:</strong> Built-in validation ensures books always balance</li>
            </ul>
          </div>

          <div className="bg-green-50 border-l-4 border-green-400 p-6 mb-8">
            <h3 className="text-xl font-semibold text-green-900 mb-3">
              Why This Approach?
            </h3>
            <p className="text-green-800 mb-3">
              By keeping Zoho data as read-only reference and implementing a fresh double-entry system, we:
            </p>
            <ul className="list-disc list-inside space-y-2 text-green-800">
              <li>Maintain complete historical records without risk</li>
              <li>Start with clean, properly structured financial data</li>
              <li>Enable proper accounting practices from day one</li>
              <li>Provide users with both historical context and modern tools</li>
            </ul>
          </div>
        </section>

        <section className="mb-12">
          <h2 className="text-3xl font-bold text-gray-900 mb-6">
            Schema Overview
          </h2>
          <div className="bg-white rounded-lg shadow-md p-8">
            <p className="text-gray-700 mb-4">
              The Zoho Creator database contains <strong className="font-semibold">418 entities</strong> across 
              <strong className="font-semibold"> 5 applications</strong> with <strong className="font-semibold">640 relationships</strong>.
            </p>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-6">
              <div className="bg-gray-50 p-4 rounded-lg">
                <h4 className="font-semibold text-gray-800 mb-2">Hash-Tag-Task-Manager</h4>
                <p className="text-gray-600 text-sm">15 entities</p>
              </div>
              <div className="bg-gray-50 p-4 rounded-lg">
                <h4 className="font-semibold text-gray-800 mb-2">Jobs-CSV</h4>
                <p className="text-gray-600 text-sm">287 entities</p>
              </div>
              <div className="bg-gray-50 p-4 rounded-lg">
                <h4 className="font-semibold text-gray-800 mb-2">Punch-In-Out</h4>
                <p className="text-gray-600 text-sm">7 entities</p>
              </div>
              <div className="bg-gray-50 p-4 rounded-lg">
                <h4 className="font-semibold text-gray-800 mb-2">Rising-Beta</h4>
                <p className="text-gray-600 text-sm">60 entities</p>
              </div>
              <div className="bg-gray-50 p-4 rounded-lg">
                <h4 className="font-semibold text-gray-800 mb-2">Streetwell</h4>
                <p className="text-gray-600 text-sm">49 entities</p>
              </div>
            </div>
          </div>
        </section>

        <section className="mb-12">
          <h2 className="text-3xl font-bold text-gray-900 mb-6">
            Explore the Schema
          </h2>
          <div className="bg-white rounded-lg shadow-md p-8">
            <p className="text-gray-700 mb-6">
              Browse the Entity Relationship Diagrams (ERD) to understand the data structure:
            </p>
            <Link
              href="/diagrams"
              className="inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-primary-500"
            >
              View All Diagrams
            </Link>
          </div>
        </section>
      </div>
    </div>
  );
}
