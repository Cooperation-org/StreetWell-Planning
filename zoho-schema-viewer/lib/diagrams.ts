import { readdir } from 'fs/promises';
import { join, resolve } from 'path';

export interface DiagramInfo {
  name: string;
  file: string;
  entities: number;
}

export interface DiagramCategory {
  category: string;
  items: DiagramInfo[];
}

/**
 * Get the path to the diagrams directory
 */
function getDiagramsPath(): string {
  return resolve(
    process.cwd(),
    '..',
    'zoho-creator-csv-export',
    'output',
    'mermaid-diagrams-chunked'
  );
}

/**
 * Parse diagram filename to extract metadata
 */
function parseDiagramFilename(filename: string): { name: string; category: string; part?: number } | null {
  // Remove .md extension
  const base = filename.replace(/\.md$/, '');
  
  // Remove schema-mermaid- prefix
  const withoutPrefix = base.replace(/^schema-mermaid-/, '');
  
  // Check if it's a part file (e.g., jobs_csv-part1)
  const partMatch = withoutPrefix.match(/^(.+)-part(\d+)$/);
  
  if (partMatch) {
    const [, category, partNum] = partMatch;
    return {
      name: `${category.replace(/_/g, '-')} - Part ${partNum}`,
      category: category.replace(/_/g, '-'),
      part: parseInt(partNum, 10),
    };
  }
  
  // Single file (no parts)
  return {
    name: withoutPrefix.replace(/_/g, '-'),
    category: withoutPrefix.replace(/_/g, '-'),
  };
}

/**
 * Get all available diagrams
 */
export async function getDiagrams(): Promise<DiagramCategory[]> {
  try {
    const diagramsPath = getDiagramsPath();
    const files = await readdir(diagramsPath);
    
    // Filter to only .md files and exclude index
    const diagramFiles = files.filter(
      (f) => f.endsWith('.md') && f !== 'schema-mermaid-INDEX.md'
    );
    
    // Group by category
    const categories = new Map<string, DiagramInfo[]>();
    
    for (const file of diagramFiles) {
      const parsed = parseDiagramFilename(file);
      if (!parsed) continue;
      
      const fileBase = file.replace(/\.md$/, '');
      
      if (!categories.has(parsed.category)) {
        categories.set(parsed.category, []);
      }
      
      // Try to extract entity count from the file (would need to read it)
      // For now, use placeholder
      categories.get(parsed.category)!.push({
        name: parsed.name,
        file: fileBase,
        entities: 0, // Would need to parse from file content
      });
    }
    
    // Convert to array and sort
    const result: DiagramCategory[] = Array.from(categories.entries())
      .map(([category, items]) => ({
        category: category.charAt(0).toUpperCase() + category.slice(1),
        items: items.sort((a, b) => {
          // Sort by part number if available
          const aPart = a.name.match(/Part (\d+)/)?.[1];
          const bPart = b.name.match(/Part (\d+)/)?.[1];
          if (aPart && bPart) {
            return parseInt(aPart, 10) - parseInt(bPart, 10);
          }
          return a.name.localeCompare(b.name);
        }),
      }))
      .sort((a, b) => a.category.localeCompare(b.category));
    
    return result;
  } catch (error) {
    console.error('Error loading diagrams:', error);
    return [];
  }
}
