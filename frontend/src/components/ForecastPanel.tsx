import React, { useState } from 'react';
import { TrendingUp } from 'lucide-react';

interface ForecastPanelProps {
  numericColumns: string[];
  dateColumns: string[];
  onRun: (targetCol: string, dateCol: string, periods: number) => void;
}

export const ForecastPanel: React.FC<ForecastPanelProps> = ({ numericColumns, dateColumns, onRun }) => {
  const [target, setTarget] = useState(numericColumns[0] || '');
  const [dateCol, setDateCol] = useState(dateColumns[0] || '');
  const [periods, setPeriods] = useState(6);

  return (
    <div className="bg-dark-card border border-dark-border rounded-2xl p-5 space-y-3">
      <div className="flex items-center gap-2 text-sm font-bold text-slate-100">
        <TrendingUp className="w-4 h-4 text-sky-400" />
        <span>Time-Series Forecast Builder</span>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
        <select value={target} onChange={(e) => setTarget(e.target.value)} aria-label="Target column" className="bg-dark-bg border border-dark-border rounded-lg p-2 text-slate-100">
          {numericColumns.map((c) => <option key={c} value={c}>{c}</option>)}
        </select>
        <select value={dateCol} onChange={(e) => setDateCol(e.target.value)} aria-label="Date column" className="bg-dark-bg border border-dark-border rounded-lg p-2 text-slate-100">
          {dateColumns.map((c) => <option key={c} value={c}>{c}</option>)}
        </select>
        <input type="number" min={1} max={24} value={periods} onChange={(e) => setPeriods(Number(e.target.value))} aria-label="Forecast months" className="bg-dark-bg border border-dark-border rounded-lg p-2 text-slate-100" />
      </div>
      <button type="button" disabled={!target || !dateCol} onClick={() => onRun(target, dateCol, periods)} className="px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 disabled:bg-slate-800 text-xs font-semibold text-white">
        Generate Forecast
      </button>
    </div>
  );
};
