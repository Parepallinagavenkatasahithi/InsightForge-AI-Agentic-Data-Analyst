import React from 'react';
import { Sparkles } from 'lucide-react';

interface SuggestedQuestionsProps {
  onSelect: (query: string) => void;
}

const QUESTIONS = [
  "Which region generated the highest revenue?",
  "Show monthly sales trends.",
  "What are the top five products?",
  "Detect anomalies in revenue.",
  "Forecast revenue for the next 6 months.",
  "Generate SQL for this analysis.",
  "What are the top 5 customers?",
  "Check data quality score."
];

export const SuggestedQuestions: React.FC<SuggestedQuestionsProps> = ({ onSelect }) => {
  return (
    <div className="mb-6">
      <div className="flex items-center gap-2 text-xs font-semibold text-slate-400 uppercase tracking-wider mb-3">
        <Sparkles className="w-3.5 h-3.5 text-sky-400" />
        <span>Suggested AI Analyst Questions</span>
      </div>
      <div className="flex flex-wrap gap-2">
        {QUESTIONS.map((q, idx) => (
          <button
            key={idx}
            onClick={() => onSelect(q)}
            className="py-1.5 px-3 rounded-lg bg-dark-card border border-dark-border hover:border-indigo-500/50 hover:bg-indigo-950/30 text-xs text-slate-300 hover:text-indigo-200 transition-all font-medium active:scale-95"
          >
            {q}
          </button>
        ))}
      </div>
    </div>
  );
};
