/**
 * Script to copy diagram files from zoho-creator-csv-export to Next.js app
 * Run this after generating new diagrams: node scripts/copy-diagrams.js
 */

const fs = require('fs');
const path = require('path');

const sourceDir = path.resolve(__dirname, '..', '..', 'zoho-creator-csv-export', 'output', 'mermaid-diagrams-chunked');
const destDir = path.resolve(__dirname, '..', 'public', 'diagrams');

// Ensure destination directory exists
if (!fs.existsSync(destDir)) {
  fs.mkdirSync(destDir, { recursive: true });
  console.log('Created public/diagrams directory');
}

// Read all .md files from source (excluding index)
const files = fs.readdirSync(sourceDir).filter(file => 
  file.endsWith('.md') && file !== 'schema-mermaid-INDEX.md'
);

// Copy each file
let copied = 0;
files.forEach(file => {
  const sourcePath = path.join(sourceDir, file);
  const destPath = path.join(destDir, file);
  fs.copyFileSync(sourcePath, destPath);
  copied++;
  console.log(`Copied: ${file}`);
});

console.log(`\n✅ Copied ${copied} diagram files to public/diagrams/`);
