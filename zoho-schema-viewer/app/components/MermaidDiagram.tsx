'use client';

import { useEffect, useRef, useState } from 'react';
import mermaid from 'mermaid';

let mermaidInitialized = false;

function initializeMermaid() {
  if (!mermaidInitialized && typeof window !== 'undefined') {
    try {
      mermaid.initialize({
        startOnLoad: false,
        theme: 'default',
        securityLevel: 'loose',
        er: {
          layoutDirection: 'TB',
          minEntityWidth: 100,
          minEntityHeight: 75,
          entityPadding: 15,
        },
      });
      mermaidInitialized = true;
      console.log('Mermaid initialized successfully');
    } catch (err) {
      console.error('Failed to initialize Mermaid:', err);
    }
  }
}

interface MermaidDiagramProps {
  content: string;
  id: string;
}

export default function MermaidDiagram({ content, id }: MermaidDiagramProps) {
  const mermaidRef = useRef<HTMLDivElement>(null);
  const containerRef = useRef<HTMLDivElement>(null);
  const [rendering, setRendering] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [zoom, setZoom] = useState(100);

  useEffect(() => {
    if (!content) {
      console.warn('MermaidDiagram: No content provided');
      setRendering(false);
      return;
    }

    // Wait for ref to be available - use a small timeout to ensure DOM is ready
    const checkRef = () => {
      if (!mermaidRef.current) {
        console.warn('MermaidDiagram: Ref not available yet, retrying...');
        setTimeout(checkRef, 50);
        return;
      }

      console.log('MermaidDiagram: Starting render', { contentLength: content.length, id, refAvailable: !!mermaidRef.current });

      // Initialize Mermaid
      initializeMermaid();

      // Clear previous content
      mermaidRef.current.innerHTML = '';
      setRendering(true);
      setError(null);

      // Create unique ID
      const diagramId = `mermaid-${id}-${Date.now()}`;

      // Render diagram
      mermaid
        .render(diagramId, content)
        .then((result) => {
          console.log('MermaidDiagram: Render successful', { svgLength: result.svg.length });
          if (mermaidRef.current) {
            mermaidRef.current.innerHTML = result.svg;
            
            // Ensure SVG is properly sized and can be zoomed
            const svg = mermaidRef.current.querySelector('svg');
            if (svg) {
              // Remove any constraints and let SVG use its natural size
              svg.removeAttribute('style');
              svg.style.display = 'block';
              svg.style.maxWidth = 'none';
              svg.style.width = 'auto';
              svg.style.height = 'auto';
              
              // If SVG has viewBox, use it; otherwise use width/height attributes
              if (svg.viewBox && svg.viewBox.baseVal) {
                const vb = svg.viewBox.baseVal;
                svg.style.width = `${vb.width}px`;
                svg.style.height = `${vb.height}px`;
              } else {
                const widthAttr = svg.getAttribute('width');
                const heightAttr = svg.getAttribute('height');
                const width = widthAttr || String(svg.getBBox().width);
                const height = heightAttr || String(svg.getBBox().height);
                if (width) svg.style.width = width.includes('px') ? width : `${width}px`;
                if (height) svg.style.height = height.includes('px') ? height : `${height}px`;
              }
            }
            
            setRendering(false);
            console.log('MermaidDiagram: SVG inserted into DOM');
          } else {
            console.error('MermaidDiagram: Ref became null after render');
            setError('DOM reference lost');
            setRendering(false);
          }
        })
        .catch((err) => {
          console.error('MermaidDiagram: Render error', err);
          const errorMessage = err instanceof Error ? err.message : 'Unknown error';
          setError(errorMessage);
          setRendering(false);
          if (mermaidRef.current) {
            mermaidRef.current.innerHTML = `<div class="text-red-600 p-4 border border-red-300 rounded">Error rendering diagram: ${errorMessage}<br/><small>Check browser console for details</small></div>`;
          }
        });
    };

    // Start checking for ref availability
    checkRef();
  }, [content, id]);

  const handleZoomIn = () => {
    setZoom((prev) => Math.min(prev + 25, 1000)); // Max 1000%
  };

  const handleZoomOut = () => {
    setZoom((prev) => Math.max(prev - 25, 25)); // Min 25%
  };

  const handleZoomReset = () => {
    setZoom(100);
  };

  // Debug: Log zoom changes
  useEffect(() => {
    if (!rendering && !error) {
      console.log('[MermaidDiagram] Zoom changed to:', zoom);
      if (mermaidRef.current) {
        const wrapper = mermaidRef.current.parentElement;
        if (wrapper) {
          console.log('[MermaidDiagram] Wrapper transform:', window.getComputedStyle(wrapper).transform);
          console.log('[MermaidDiagram] Wrapper width:', window.getComputedStyle(wrapper).width);
        }
      }
    }
  }, [zoom, rendering, error]);

  return (
    <div className="w-full relative" style={{ minHeight: '400px' }}>
      {rendering && !error && (
        <div className="flex items-center justify-center min-h-[400px]">
          <div className="text-center">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600 mx-auto mb-2"></div>
            <p className="text-sm text-gray-500">Rendering diagram...</p>
          </div>
        </div>
      )}
      {error && (
        <div className="text-red-600 p-4 border border-red-300 rounded">
          Error: {error}
        </div>
      )}
      
      {/* Zoom Controls */}
      {!rendering && !error && (
        <div className="absolute top-4 right-4 z-10 bg-white border border-gray-300 rounded-lg shadow-lg p-2 flex gap-2 items-center">
          <button
            onClick={handleZoomOut}
            className="px-3 py-1.5 text-lg font-bold bg-gray-100 hover:bg-gray-200 rounded border border-gray-300 transition-colors"
            title="Zoom Out (25% increments)"
            disabled={zoom <= 25}
          >
            −
          </button>
          <button
            onClick={handleZoomReset}
            className="px-3 py-1.5 text-sm bg-gray-100 hover:bg-gray-200 rounded border border-gray-300 transition-colors min-w-[60px]"
            title="Reset to 100%"
          >
            {zoom}%
          </button>
          <button
            onClick={handleZoomIn}
            className="px-3 py-1.5 text-lg font-bold bg-gray-100 hover:bg-gray-200 rounded border border-gray-300 transition-colors"
            title="Zoom In (25% increments)"
            disabled={zoom >= 1000}
          >
            +
          </button>
        </div>
      )}

      {/* Diagram Container with Zoom */}
      <div
        ref={containerRef}
        className="w-full overflow-auto border border-gray-200 rounded bg-gray-50"
        style={{
          minHeight: '400px',
          maxHeight: '80vh',
          position: 'relative',
        }}
      >
        <div
          style={{
            display: rendering ? 'none' : 'block',
            transform: `scale(${zoom / 100})`,
            transformOrigin: '0 0',
            width: `${zoom}%`,
            minHeight: zoom > 100 ? `${(400 * zoom) / 100}px` : 'auto',
          }}
        >
          <div
            ref={mermaidRef}
            style={{
              width: '100%',
              display: 'block',
            }}
          />
        </div>
      </div>
    </div>
  );
}
