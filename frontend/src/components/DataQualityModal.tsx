import React from 'react';
import { X, ShieldCheck, AlertCircle, AlertTriangle, CheckCircle2 } from 'lucide-react';
import type { DatasetProfile } from '../types';

interface DataQualityModalProps {
  isOpen: boolean;
  onClose: () => void;
  profile: DatasetProfile | null;
}

export const DataQualityModal: React.FC<DataQualityModalProps> = ({ isOpen, onClose, profile }) => {
  if (!isOpen || !profile) return null;

  return (
    <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-dark-card border border-dark-border w-full max-w-2xl rounded-2xl p-6 shadow-2xl relative max-h-[85vh] flex flex-col">
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-slate-400 hover:text-white p-1 rounded-lg hover:bg-dark-border/50"
        >
          <X className="w-5 h-5" />
        </button>

        <div className="flex items-center gap-3 mb-4">
          <div className="p-3 bg-emerald-950/60 border border-emerald-500/30 rounded-xl text-emerald-400">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <div>
            <h3 className="text-lg font-bold text-slate-100">Data Quality & Integrity Audit</h3>
            <p className="text-xs text-slate-400">Dataset: {profile.filename}</p>
          </div>
        </div>

        {/* Quality Score Indicator */}
        <div className="p-4 bg-dark-bg/60 border border-dark-border rounded-xl mb-5 flex items-center justify-between">
          <div>
            <div className="text-xs text-slate-400 font-medium">Calculated Health Score</div>
            <div className="text-3xl font-extrabold text-emerald-400 mt-1">{profile.data_quality_score} / 100</div>
          </div>
          <div className="text-right text-xs text-slate-400">
            <div>Missing cells: <span className="text-slate-200 font-semibold">{profile.missing_value_count}</span></div>
            <div>Duplicate rows: <span className="text-slate-200 font-semibold">{profile.duplicate_rows}</span></div>
          </div>
        </div>

        {/* Issue Scanner List */}
        <div className="flex-1 overflow-y-auto pr-2 space-y-3">
          <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Scanned Quality Issues ({profile.quality_issues.length})</h4>
          {profile.quality_issues.length === 0 ? (
            <div className="p-4 bg-emerald-950/20 border border-emerald-500/20 rounded-xl text-xs text-emerald-300 flex items-center gap-2">
              <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              <span>No major quality issues detected in this dataset. Excellent integrity!</span>
            </div>
          ) : (
            profile.quality_issues.map((iss, i) => (
              <div
                key={i}
                className="p-3.5 bg-dark-bg/80 border border-dark-border rounded-xl flex items-start gap-3"
              >
                {iss.severity === 'High' ? (
                  <AlertCircle className="w-5 h-5 text-red-400 shrink-0 mt-0.5" />
                ) : iss.severity === 'Medium' ? (
                  <AlertTriangle className="w-5 h-5 text-amber-400 shrink-0 mt-0.5" />
                ) : (
                  <AlertTriangle className="w-5 h-5 text-sky-400 shrink-0 mt-0.5" />
                )}
                <div>
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-bold text-slate-200">{iss.category}</span>
                    <span
                      className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                        iss.severity === 'High'
                          ? 'bg-red-950/60 text-red-400 border border-red-500/30'
                          : iss.severity === 'Medium'
                          ? 'bg-amber-950/60 text-amber-400 border border-amber-500/30'
                          : 'bg-sky-950/60 text-sky-400 border border-sky-500/30'
                      }`}
                    >
                      {iss.severity} Severity
                    </span>
                  </div>
                  <p className="text-xs text-slate-300 mt-1">{iss.description}</p>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
};
