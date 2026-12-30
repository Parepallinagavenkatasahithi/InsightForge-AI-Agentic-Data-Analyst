import React from 'react';

interface DataPreviewTableProps {
  columns: string[];
  rows: Record<string, unknown>[];
}

export const DataPreviewTable: React.FC<DataPreviewTableProps> = ({ columns, rows }) => {
  if (!columns.length) return <div className="text-xs text-slate-400 p-4">No preview rows available.</div>;

  return (
    <div className="overflow-x-auto border border-dark-border rounded-xl">
      <table className="w-full text-left text-xs border-collapse">
        <thead>
          <tr className="bg-dark-bg border-b border-dark-border text-slate-400">
            {columns.map((col) => (
              <th key={col} scope="col" className="p-2.5 font-semibold whitespace-nowrap">{col}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, idx) => (
            <tr key={idx} className="border-b border-dark-border/40 hover:bg-dark-bg/50 text-slate-200">
              {columns.map((col) => (
                <td key={col} className="p-2.5 whitespace-nowrap">{String(row[col] ?? '')}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};
