import React from 'react';

interface LoadingSkeletonProps {
  lines?: number;
}

export const LoadingSkeleton: React.FC<LoadingSkeletonProps> = ({ lines = 3 }) => (
  <div role="status" aria-label="Loading content" className="space-y-2 animate-pulse">
    {Array.from({ length: lines }).map((_, idx) => (
      <div key={idx} className="h-4 bg-slate-800 rounded w-full" />
    ))}
  </div>
);
