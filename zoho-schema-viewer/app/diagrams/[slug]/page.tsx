'use client';

import { useEffect, useState } from 'react';
import { useParams } from 'next/navigation';
import Link from 'next/link';
import MermaidDiagram from '@/app/components/MermaidDiagram';

export default function DiagramViewer() {
  const params = useParams();
  const slug = params?.slug as string;
  const [diagramContent, setDiagramContent] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadDiagram() {
      if (!slug) return;

      try {
        setLoading(true);
        setError(null);

        // Load the markdown file from the output directory
        // Note: slug already includes the filename, API route adds .md
        const response = await fetch(`/api/diagrams/${slug}`);
        
        if (!response.ok) {
          throw new Error(`Failed to load diagram: ${response.statusText}`);
        }

        const text = await response.text();
        
        console.log('[DiagramViewer] Raw file content length:', text.length);
        console.log('[DiagramViewer] First 200 chars:', text.substring(0, 200));
        
        // Extract mermaid code block from markdown
        // Try multiple patterns to handle different markdown formats
        let mermaidMatch = text.match(/```mermaid\s*\n([\s\S]*?)```/);
        
        if (!mermaidMatch) {
          // Try with different spacing
          mermaidMatch = text.match(/```\s*mermaid\s*\n([\s\S]*?)```/);
        }
        
        if (!mermaidMatch) {
          // Try with Windows line endings
          mermaidMatch = text.match(/```mermaid\r?\n([\s\S]*?)```/);
        }
        
        if (!mermaidMatch) {
          // More flexible pattern
          mermaidMatch = text.match(/```\s*mermaid\s*([\s\S]*?)```/);
        }
        
        if (!mermaidMatch) {
          console.error('[DiagramViewer] File content preview:', text.substring(0, 1000));
          console.error('[DiagramViewer] Looking for mermaid code block...');
          console.error('[DiagramViewer] Full text length:', text.length);
          throw new Error('No Mermaid diagram found in file. Check console for file content preview.');
        }

        const mermaidCode = mermaidMatch[1].trim();
        
        console.log('[DiagramViewer] Extracted mermaid code length:', mermaidCode.length);
        console.log('[DiagramViewer] First 100 chars of mermaid code:', mermaidCode.substring(0, 100));
        console.log('[DiagramViewer] Setting diagram content...');
        
        if (!mermaidCode) {
          throw new Error('Mermaid diagram code is empty');
        }
        
        setDiagramContent(mermaidCode);
        console.log('[DiagramViewer] Diagram content set successfully');
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load diagram');
        console.error('Error loading diagram:', err);
      } finally {
        setLoading(false);
      }
    }

    loadDiagram();
  }, [slug]);


  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="flex items-center justify-center h-64">
          <div className="text-center">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
            <p className="text-gray-600">Loading diagram...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="bg-red-50 border border-red-200 rounded-lg p-6">
          <h2 className="text-xl font-semibold text-red-800 mb-2">Error Loading Diagram</h2>
          <p className="text-red-600 mb-4">{error}</p>
          <Link
            href="/diagrams"
            className="text-primary-600 hover:text-primary-700 underline"
          >
            ← Back to Diagrams
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="mb-6">
        <Link
          href="/diagrams"
          className="text-primary-600 hover:text-primary-700 inline-flex items-center mb-4"
        >
          ← Back to Diagrams
        </Link>
        <h1 className="text-3xl font-bold text-gray-900">
          {slug.replace(/-/g, ' ').replace(/\b\w/g, (l) => l.toUpperCase())}
        </h1>
      </div>

      <div className="bg-white rounded-lg shadow-lg p-6">
        {diagramContent ? (
          <MermaidDiagram content={diagramContent} id={slug} />
        ) : (
          <div className="text-gray-500 p-4">No diagram content available</div>
        )}
      </div>

      <div className="mt-6 bg-gray-50 rounded-lg p-4">
        <h2 className="text-lg font-semibold text-gray-800 mb-2">Diagram Information</h2>
        <p className="text-sm text-gray-600">
          This diagram shows the entity relationships for the selected application. 
          Use the zoom controls in your browser to adjust the view.
        </p>
      </div>
    </div>
  );
}
