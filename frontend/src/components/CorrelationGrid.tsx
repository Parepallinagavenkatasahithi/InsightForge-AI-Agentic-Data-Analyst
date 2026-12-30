import React from 'react';

interface CorrelationGridProps {
  matrix: Record<string, Record<string, number>> | undefined;
}

export const CorrelationGrid: React.FC<CorrelationGridProps> = ({ matrix }) => {
  if (!matrix) return <div className="text-xs text-slate-400">Need at least two numeric columns.</div>;
  const cols = Object.keys(matrix);

  return (
    <div className="overflow-x-auto border border-dark-border rounded-xl">
      <table className="w-full text-center text-[11px] border-collapse">
        <thead>
          <tr className="bg-dark-bg text-slate-400">
            <th className="p-2 text-left">Column</th>
            {cols.map((c) => <th key={c} className="p-2">{c}</th>)}
          </tr>
        </thead>
        <tbody>
          {cols.map((r) => (
            <tr key={r} className="border-t border-dark-border/40">
              <td className="p-2 text-left font-medium text-slate-200">{r}</td>
              {cols.map((c) => {
                const v = matrix[r][c] ?? 0;
                const tone = Math.abs(v) > 0.7 ? 'text-emerald-300 font-bold' : 'text-slate-300';
                return <td key={c} className={`p-2 font-mono ${tone}`}>{v.toFixed(2)}</td>;
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};
