import React from 'react';

interface QueryHistoryItem {
  query: string;
  tool_used: string;
  execution_time_ms: number;
}

interface QueryHistoryPanelProps {
  items: QueryHistoryItem[];
  onRerun: (query: string) => void;
}

export const QueryHistoryPanel: React.FC<QueryHistoryPanelProps> = ({ items, onRerun }) => (
  <div className="bg-dark-card border border-dark-border rounded-2xl p-4 space-y-2">
    <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Recent Queries</h3>
    {items.length === 0 ? (
      <p className="text-xs text-slate-500">No queries executed yet.</p>
    ) : (
      <div className="space-y-1.5">
        {items.map((item, idx) => (
          <button
            key={idx}
            type="button"
            onClick={() => onRerun(item.query)}
            className="w-full text-left p-2.5 rounded-lg bg-dark-bg/70 hover:bg-indigo-950/30 border border-dark-border text-xs"
          >
            <div className="text-slate-200 truncate">{item.query}</div>
            <div className="text-[10px] text-slate-400 mt-0.5">{item.tool_used} • {item.execution_time_ms} ms</div>
          </button>
        ))}
      </div>
    )}
  </div>
);
