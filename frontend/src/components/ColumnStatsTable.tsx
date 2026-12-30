import React from 'react';
import type { ColumnInfo } from '../types';

interface ColumnStatsTableProps {
  columns: ColumnInfo[];
}

export const ColumnStatsTable: React.FC<ColumnStatsTableProps> = ({ columns }) => (
  <div className="overflow-x-auto border border-dark-border rounded-xl">
    <table className="w-full text-left text-xs border-collapse">
      <thead>
        <tr className="bg-dark-bg border-b border-dark-border text-slate-400">
          <th scope="col" className="p-2.5">Column</th>
          <th scope="col" className="p-2.5">Type</th>
          <th scope="col" className="p-2.5">Null %</th>
          <th scope="col" className="p-2.5">Unique</th>
        </tr>
      </thead>
      <tbody>
        {columns.map((c) => (
          <tr key={c.name} className="border-b border-dark-border/40 text-slate-200">
            <td className="p-2.5 font-medium">{c.name}</td>
            <td className="p-2.5 font-mono text-sky-400">{c.dtype}</td>
            <td className="p-2.5">{c.null_percentage}%</td>
            <td className="p-2.5">{c.unique_count}</td>
          </tr>
        ))}
      </tbody>
    </table>
  </div>
);
