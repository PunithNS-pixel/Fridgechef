import { useEffect, useState } from 'react';

/**
 * Hook to track visualViewport height for mobile virtual keyboard compatibility.
 * Prevents virtual keyboard from occluding submit buttons and inputs per PRD Section 12.4 & NFR-052.
 */
export function useVisualViewportHeight(): number {
  const [height, setHeight] = useState<number>(() => {
    return typeof window !== 'undefined' && window.visualViewport
      ? window.visualViewport.height
      : typeof window !== 'undefined'
      ? window.innerHeight
      : 800;
  });

  useEffect(() => {
    if (typeof window === 'undefined' || !window.visualViewport) {
      return;
    }

    const handler = () => {
      if (window.visualViewport) {
        setHeight(window.visualViewport.height);
      }
    };

    window.visualViewport.addEventListener('resize', handler);
    window.visualViewport.addEventListener('scroll', handler);

    return () => {
      window.visualViewport?.removeEventListener('resize', handler);
      window.visualViewport?.removeEventListener('scroll', handler);
    };
  }, []);

  return height;
}

