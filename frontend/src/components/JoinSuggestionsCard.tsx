import React from 'react';

interface JoinSuggestionItem {
  left_dataset: string;
  right_dataset: string;
  left_column: string;
  confidence: number;
  reasoning: string;
}

export const JoinSuggestionsCard: React.FC<{ suggestions: JoinSuggestionItem[] }> = ({ suggestions }) => (
  <div className="bg-dark-card border border-dark-border rounded-2xl p-4 space-y-2">
    <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Detected Join Relationships</h3>
    {suggestions.length === 0 ? (
      <p className="text-xs text-slate-500">No shared foreign keys detected yet.</p>
    ) : (
      suggestions.map((s, idx) => (
        <div key={idx} className="p-2.5 rounded-lg bg-dark-bg/70 border border-dark-border text-xs text-slate-200">
          <div className="font-semibold">{s.left_dataset} ↔ {s.right_dataset}</div>
          <div className="text-[11px] text-sky-400">Key: {s.left_column} ({Math.round(s.confidence * 100)}%)</div>
        </div>
      ))
    )}
  </div>
);
