import React from 'react';
import { Plus, CheckSquare, Square, ShieldCheck, AlertTriangle, FileSpreadsheet, Sparkles } from 'lucide-react';
import type { DatasetMeta, DatasetProfile } from '../types';

interface SidebarProps {
  datasets: DatasetMeta[];
  selectedDatasetIds: string[];
  activeProfile: DatasetProfile | null;
  onToggleDataset: (id: string) => void;
  onOpenUpload: () => void;
  onOpenQualityModal: () => void;
  onOpenAnomalyModal: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({
  datasets,
  selectedDatasetIds,
  activeProfile,
  onToggleDataset,
  onOpenUpload,
  onOpenQualityModal,
  onOpenAnomalyModal,
}) => {
  return (
    <aside className="w-80 bg-dark-card border-r border-dark-border flex flex-col h-screen shrink-0">
      {/* Brand Header */}
      <div className="p-5 border-b border-dark-border flex items-center gap-3">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-indigo-600 via-sky-500 to-emerald-400 flex items-center justify-center shadow-lg shadow-indigo-500/20">
          <Sparkles className="w-5 h-5 text-white" />
        </div>
        <div>
          <h1 className="font-bold text-slate-100 text-lg leading-tight tracking-tight">InsightForge AI</h1>
          <p className="text-xs text-sky-400 font-medium">Agentic Data Analyst</p>
        </div>
      </div>

      {/* Upload Action */}
      <div className="p-4">
        <button
          onClick={onOpenUpload}
          className="w-full flex items-center justify-center gap-2 py-3 px-4 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-semibold text-sm transition-all shadow-lg shadow-indigo-600/25 active:scale-[0.98]"
        >
          <Plus className="w-4 h-4" /> Upload Dataset
        </button>
      </div>

      {/* Datasets List */}
      <div className="flex-1 overflow-y-auto px-4 py-2 space-y-2">
        <div className="flex items-center justify-between text-xs font-semibold text-slate-400 uppercase tracking-wider px-2 mb-2">
          <span>Active Datasets ({datasets.length})</span>
        </div>

        {datasets.length === 0 ? (
          <div className="text-center py-8 text-slate-500 text-xs px-4 border border-dashed border-dark-border rounded-xl">
            No datasets uploaded yet. Click upload to get started.
          </div>
        ) : (
          datasets.map((d) => {
            const isSelected = selectedDatasetIds.includes(d.dataset_id);
            return (
              <div
                key={d.dataset_id}
                onClick={() => onToggleDataset(d.dataset_id)}
                className={`group p-3 rounded-xl border transition-all cursor-pointer ${
                  isSelected
                    ? 'bg-indigo-950/40 border-indigo-500/50 shadow-md shadow-indigo-500/10'
                    : 'bg-dark-bg/60 border-dark-border hover:border-slate-700'
                }`}
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2 truncate">
                    {isSelected ? (
                      <CheckSquare className="w-4 h-4 text-indigo-400 shrink-0" />
                    ) : (
                      <Square className="w-4 h-4 text-slate-500 shrink-0" />
                    )}
                    <FileSpreadsheet className="w-4 h-4 text-sky-400 shrink-0" />
                    <span className="text-sm font-medium text-slate-200 truncate">{d.filename}</span>
                  </div>
                </div>
                <div className="mt-2 flex items-center gap-3 text-[11px] text-slate-400 pl-6">
                  <span>{d.rows.toLocaleString()} rows</span>
                  <span>•</span>
                  <span>{d.columns} cols</span>
                  <span>•</span>
                  <span>{d.memory_kb} KB</span>
                </div>
              </div>
            );
          })
        )}
      </div>

      {/* Dataset Health Shortcuts */}
      {activeProfile && (
        <div className="p-4 border-t border-dark-border space-y-2 bg-dark-bg/40">
          <div className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">
            Dataset Health & Integrity
          </div>
          <button
            onClick={onOpenQualityModal}
            className="w-full flex items-center justify-between p-2.5 rounded-lg bg-emerald-950/30 border border-emerald-500/30 hover:bg-emerald-900/40 text-emerald-300 text-xs font-medium transition-all"
          >
            <div className="flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-emerald-400" />
              <span>Quality Score</span>
            </div>
            <span className="font-bold text-emerald-400">{activeProfile.data_quality_score}/100</span>
          </button>

          <button
            onClick={onOpenAnomalyModal}
            className="w-full flex items-center justify-between p-2.5 rounded-lg bg-amber-950/30 border border-amber-500/30 hover:bg-amber-900/40 text-amber-300 text-xs font-medium transition-all"
          >
            <div className="flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-amber-400" />
              <span>Anomaly Scanner</span>
            </div>
            <span className="font-bold text-amber-400">Inspect</span>
          </button>
        </div>
      )}
    </aside>
  );
};
