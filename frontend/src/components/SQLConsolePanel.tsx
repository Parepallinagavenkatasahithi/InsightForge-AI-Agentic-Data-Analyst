import React, { useState } from 'react';
import { Terminal } from 'lucide-react';

interface SQLConsolePanelProps {
  onExecute: (sql: string) => void;
  loading?: boolean;
}

export const SQLConsolePanel: React.FC<SQLConsolePanelProps> = ({ onExecute, loading = false }) => {
  const [sql, setSql] = useState('SELECT * FROM sales LIMIT 10');

  return (
    <div className="bg-dark-card border border-dark-border rounded-2xl p-5 space-y-3">
      <div className="flex items-center gap-2 text-sm font-bold text-slate-100">
        <Terminal className="w-4 h-4 text-emerald-400" />
        <span>Safe Read-Only SQL Console</span>
      </div>
      <textarea
        value={sql}
        onChange={(e) => setSql(e.target.value)}
        rows={4}
        aria-label="SQL query editor"
        className="w-full bg-dark-bg border border-dark-border rounded-xl p-3 font-mono text-xs text-emerald-300 focus:outline-none focus:border-indigo-500"
      />
      <button
        type="button"
        disabled={loading || !sql.trim()}
        onClick={() => onExecute(sql.trim())}
        className="px-4 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 disabled:bg-slate-800 text-xs font-semibold text-white"
      >
        {loading ? 'Running...' : 'Run SELECT Query'}
      </button>
    </div>
  );
};
