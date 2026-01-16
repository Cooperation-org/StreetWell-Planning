import { NextRequest, NextResponse } from 'next/server';
import { readFile } from 'fs/promises';
import { join, resolve } from 'path';

export async function GET(
  request: NextRequest,
  { params }: { params: { slug: string } }
) {
  try {
    let slug = params.slug;
    
    // Remove .md extension if present (handles both cases)
    if (slug.endsWith('.md')) {
      slug = slug.slice(0, -3);
    }
    
    // First try to read from public/diagrams (included in the app)
    // Fallback to relative path for development flexibility
    let filePath = resolve(process.cwd(), 'public', 'diagrams', `${slug}.md`);
    
    try {
      const fileContent = await readFile(filePath, 'utf-8');
      return new NextResponse(fileContent, {
        headers: {
          'Content-Type': 'text/markdown; charset=utf-8',
        },
      });
    } catch (publicError) {
      // Fallback: try relative path (for development)
      filePath = resolve(
        process.cwd(),
        '..',
        'zoho-creator-csv-export',
        'output',
        'mermaid-diagrams-chunked',
        `${slug}.md`
      );
      
      const fileContent = await readFile(filePath, 'utf-8');
      return new NextResponse(fileContent, {
        headers: {
          'Content-Type': 'text/markdown; charset=utf-8',
        },
      });
    }
  } catch (error) {
    console.error('Error reading diagram file:', error);
    return NextResponse.json(
      { error: 'Diagram file not found', details: error instanceof Error ? error.message : 'Unknown error' },
      { status: 404 }
    );
  }
}
