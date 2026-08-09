import React, { useState } from 'react';
import { Send, Bot, Download, CheckCircle2, Clock, Cpu, Sparkles, Terminal } from 'lucide-react';
import type { AnalysisResponse } from '../types';
import { ChartViewer } from './ChartViewer';

interface AIAnalystPanelProps {
  onAnalyze: (query: string) => void;
  analysisResponse: AnalysisResponse | null;
  loading: boolean;
  onDownloadReport: () => void;
}

export const AIAnalystPanel: React.FC<AIAnalystPanelProps> = ({
  onAnalyze,
  analysisResponse,
  loading,
  onDownloadReport,
}) => {
  const [inputQuery, setInputQuery] = useState('');
  const [codeTab, setCodeTab] = useState<'pandas' | 'sql'>('pandas');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputQuery.trim() || loading) return;
    onAnalyze(inputQuery.trim());
  };

  return (
    <div className="bg-dark-card border border-dark-border rounded-2xl p-6 shadow-xl mb-8">
      {/* Input Header */}
      <form onSubmit={handleSubmit} className="mb-6">
        <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">
          Ask InsightForge AI Analyst
        </label>
        <div className="relative flex items-center">
          <input
            type="text"
            value={inputQuery}
            onChange={(e) => setInputQuery(e.target.value)}
            placeholder="Ask anything about your uploaded dataset... (e.g. 'Which region generated the highest revenue?')"
            className="w-full bg-dark-bg border border-dark-border focus:border-indigo-500 rounded-xl py-3.5 pl-4 pr-28 text-slate-100 placeholder-slate-500 text-sm focus:outline-none focus:ring-1 focus:ring-indigo-500 transition-all"
          />
          <button
            type="submit"
            disabled={loading || !inputQuery.trim()}
            className="absolute right-2 py-2 px-4 rounded-lg bg-indigo-600 hover:bg-indigo-500 disabled:bg-slate-800 disabled:text-slate-600 text-white font-semibold text-xs transition-all flex items-center gap-1.5 shadow-md shadow-indigo-600/20 active:scale-95"
          >
            {loading ? (
              <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
            ) : (
              <>
                <span>Ask AI</span>
                <Send className="w-3.5 h-3.5" />
              </>
            )}
          </button>
        </div>
      </form>

      {/* Loading & Status Steps */}
      {loading && (
        <div className="p-6 bg-dark-bg/60 border border-dark-border rounded-xl mb-6">
          <div className="flex items-center gap-3 mb-4">
            <div className="w-6 h-6 rounded-full bg-indigo-500/20 text-indigo-400 flex items-center justify-center animate-pulse">
              <Bot className="w-4 h-4" />
            </div>
            <span className="text-sm font-medium text-slate-200">InsightForge Agent Executing Pipeline...</span>
          </div>
          <div className="space-y-2 text-xs text-slate-400 font-mono">
            <div className="flex items-center gap-2 text-indigo-400">
              <CheckCircle2 className="w-3.5 h-3.5" />
              <span>Analyzing schema & intent...</span>
            </div>
            <div className="flex items-center gap-2 text-sky-400">
              <Cpu className="w-3.5 h-3.5 animate-spin" />
              <span>Running deterministic computation via tool engine...</span>
            </div>
          </div>
        </div>
      )}

      {/* Analysis Result Output */}
      {analysisResponse && !loading && (
        <div className="space-y-6">
          {/* Answer Card */}
          <div className="p-5 bg-gradient-to-r from-indigo-950/40 via-dark-bg to-dark-bg border border-indigo-500/30 rounded-xl">
            <div className="flex items-center justify-between mb-3">
              <div className="flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-indigo-400" />
                <h3 className="font-semibold text-slate-200 text-base">Executive Answer</h3>
              </div>
              <div className="flex items-center gap-2">
                <span className="text-[11px] font-medium bg-dark-card border border-dark-border px-2.5 py-1 rounded-full text-slate-400 flex items-center gap-1">
                  <Cpu className="w-3 h-3 text-sky-400" />
                  {analysisResponse.tool_used}
                </span>
                <span className="text-[11px] font-medium bg-dark-card border border-dark-border px-2.5 py-1 rounded-full text-slate-400 flex items-center gap-1">
                  <Clock className="w-3 h-3 text-emerald-400" />
                  {analysisResponse.execution_time_ms} ms
                </span>
                <button
                  onClick={onDownloadReport}
                  className="py-1 px-3 rounded-full bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-semibold flex items-center gap-1 transition-all shadow-md shadow-emerald-600/20 active:scale-95"
                >
                  <Download className="w-3 h-3" /> Report
                </button>
              </div>
            </div>
            <p className="text-slate-200 text-sm leading-relaxed font-medium">{analysisResponse.answer}</p>
          </div>

          {/* Key Insights */}
          {analysisResponse.insights && analysisResponse.insights.length > 0 && (
            <div className="p-4 bg-dark-bg/60 border border-dark-border rounded-xl">
              <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">Key Business Insights</h4>
              <ul className="space-y-1.5">
                {analysisResponse.insights.map((ins, i) => (
                  <li key={i} className="text-xs text-slate-300 flex items-start gap-2">
                    <span className="text-indigo-400 font-bold">•</span>
                    <span>{ins}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Visualization */}
          {analysisResponse.visualization && (
            <div>
              <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">Computed Visualization</h4>
              <ChartViewer figure={analysisResponse.visualization} height={380} />
            </div>
          )}

          {/* Data Evidence Table Preview */}
          {analysisResponse.data_evidence?.result_table && (
            <div className="p-4 bg-dark-bg/60 border border-dark-border rounded-xl">
              <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">
                Computed Data Evidence ({analysisResponse.data_evidence.result_table.length} rows)
              </h4>
              <div className="overflow-x-auto max-h-60">
                <table className="w-full text-left text-xs border-collapse">
                  <thead>
                    <tr className="border-b border-dark-border text-slate-400">
                      {analysisResponse.data_evidence.columns.map((col: string) => (
                        <th key={col} className="p-2 font-semibold">{col}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {analysisResponse.data_evidence.result_table.slice(0, 10).map((row: any, rIdx: number) => (
                      <tr key={rIdx} className="border-b border-dark-border/40 hover:bg-dark-card/50 text-slate-300">
                        {analysisResponse.data_evidence.columns.map((col: string) => (
                          <td key={col} className="p-2">{String(row[col] ?? '')}</td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {/* Code Inspector Tabs (Pandas vs SQL) */}
          {(analysisResponse.generated_code || analysisResponse.sql_query) && (
            <div className="p-4 bg-dark-bg border border-dark-border rounded-xl">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-2">
                  <Terminal className="w-4 h-4 text-emerald-400" />
                  <span className="text-xs font-semibold text-slate-300">Generated Code Inspector</span>
                </div>
                <div className="flex gap-1 bg-dark-card p-1 rounded-lg border border-dark-border">
                  <button
                    onClick={() => setCodeTab('pandas')}
                    className={`px-2.5 py-1 rounded-md text-[11px] font-semibold transition-all ${
                      codeTab === 'pandas' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    Pandas Python
                  </button>
                  <button
                    onClick={() => setCodeTab('sql')}
                    className={`px-2.5 py-1 rounded-md text-[11px] font-semibold transition-all ${
                      codeTab === 'sql' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    DuckDB SQL
                  </button>
                </div>
              </div>
              <pre className="p-3 bg-dark-bg/90 rounded-lg text-emerald-300 text-xs overflow-x-auto border border-dark-border/50">
                <code>
                  {codeTab === 'pandas'
                    ? analysisResponse.generated_code || '# No Pandas code generated for this query'
                    : analysisResponse.sql_query || '# No SQL query executed for this request'}
                </code>
              </pre>
            </div>
          )}
        </div>
      )}
    </div>
  );
};
