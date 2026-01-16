import Link from 'next/link';
import { getDiagrams } from '@/lib/diagrams';

// Static diagram metadata with entity counts (from the index file)
const diagrams = [
  {
    category: 'Hash-Tag-Task-Manager',
    items: [
      { name: 'Hash-Tag-Task-Manager', file: 'schema-mermaid-hash_tag_task_manager', entities: 15 },
    ],
  },
  {
    category: 'Jobs-CSV',
    items: [
      { name: 'Jobs-CSV - Part 1', file: 'schema-mermaid-jobs_csv-part1', entities: 25 },
      { name: 'Jobs-CSV - Part 2', file: 'schema-mermaid-jobs_csv-part2', entities: 25 },
      { name: 'Jobs-CSV - Part 3', file: 'schema-mermaid-jobs_csv-part3', entities: 25 },
      { name: 'Jobs-CSV - Part 4', file: 'schema-mermaid-jobs_csv-part4', entities: 25 },
      { name: 'Jobs-CSV - Part 5', file: 'schema-mermaid-jobs_csv-part5', entities: 25 },
      { name: 'Jobs-CSV - Part 6', file: 'schema-mermaid-jobs_csv-part6', entities: 25 },
      { name: 'Jobs-CSV - Part 7', file: 'schema-mermaid-jobs_csv-part7', entities: 25 },
      { name: 'Jobs-CSV - Part 8', file: 'schema-mermaid-jobs_csv-part8', entities: 25 },
      { name: 'Jobs-CSV - Part 9', file: 'schema-mermaid-jobs_csv-part9', entities: 25 },
      { name: 'Jobs-CSV - Part 10', file: 'schema-mermaid-jobs_csv-part10', entities: 25 },
      { name: 'Jobs-CSV - Part 11', file: 'schema-mermaid-jobs_csv-part11', entities: 25 },
      { name: 'Jobs-CSV - Part 12', file: 'schema-mermaid-jobs_csv-part12', entities: 12 },
    ],
  },
  {
    category: 'Punch-In-Out',
    items: [
      { name: 'Punch-In-Out', file: 'schema-mermaid-punch_in_out', entities: 7 },
    ],
  },
  {
    category: 'Rising-Beta',
    items: [
      { name: 'Rising-Beta - Part 1', file: 'schema-mermaid-rising_beta-part1', entities: 25 },
      { name: 'Rising-Beta - Part 2', file: 'schema-mermaid-rising_beta-part2', entities: 25 },
      { name: 'Rising-Beta - Part 3', file: 'schema-mermaid-rising_beta-part3', entities: 10 },
    ],
  },
  {
    category: 'Streetwell',
    items: [
      { name: 'Streetwell - Part 1', file: 'schema-mermaid-streetwell-part1', entities: 25 },
      { name: 'Streetwell - Part 2', file: 'schema-mermaid-streetwell-part2', entities: 24 },
    ],
  },
];

export default function DiagramsPage() {
  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <h1 className="text-4xl font-bold text-gray-900 mb-8">Schema Diagrams</h1>
      
      <p className="text-gray-600 mb-8">
        Browse Entity Relationship Diagrams (ERD) for each application. Diagrams are split into 
        manageable chunks for better viewing.
      </p>

      <div className="space-y-8">
        {diagrams.map((category) => (
          <div key={category.category} className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-semibold text-gray-800 mb-4">
              {category.category}
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {category.items.map((item) => (
                <Link
                  key={item.file}
                  href={`/diagrams/${item.file}`}
                  className="block p-4 border border-gray-200 rounded-lg hover:border-primary-500 hover:shadow-md transition-all"
                >
                  <h3 className="font-medium text-gray-900 mb-2">{item.name}</h3>
                  <p className="text-sm text-gray-500">{item.entities} entities</p>
                </Link>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
