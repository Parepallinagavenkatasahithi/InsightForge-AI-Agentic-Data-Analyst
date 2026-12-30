import React from 'react';

interface ExecutionTraceProps {
  steps: string[];
}

export const ExecutionTrace: React.FC<ExecutionTraceProps> = ({ steps }) => {
  if (!steps.length) return null;
  return (
    <ol className="space-y-1 text-[11px] font-mono text-slate-400 bg-dark-bg/60 border border-dark-border rounded-xl p-3">
      {steps.map((step, i) => (
        <li key={i} className="flex gap-2">
          <span className="text-indigo-400">{i + 1}.</span>
          <span>{step}</span>
        </li>
      ))}
    </ol>
  );
};
