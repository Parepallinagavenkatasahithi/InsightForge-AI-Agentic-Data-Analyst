import React, { useState, useEffect } from 'react';
import { X, AlertTriangle, Cpu } from 'lucide-react';
import type { AnomalyResponse } from '../types';
import { api } from '../services/api';

interface AnomalyModalProps {
  isOpen: boolean;
  onClose: () => void;
  datasetId: string | null;
}

export const AnomalyModal: React.FC<AnomalyModalProps> = ({ isOpen, onClose, datasetId }) => {
  const [method, setMethod] = useState<'iqr' | 'zscore' | 'isolation_forest'>('iqr');
  const [data, setData] = useState<AnomalyResponse | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (isOpen && datasetId) {
      fetchAnomalies();
    }
  }, [isOpen, datasetId, method]);

  const fetchAnomalies = async () => {
    if (!datasetId) return;
    setLoading(true);
    try {
      const res = await api.detectAnomalies(datasetId, method);
      setData(res);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4">
      <div className="bg-dark-card border border-dark-border w-full max-w-4xl rounded-2xl p-6 shadow-2xl relative max-h-[85vh] flex flex-col">
        <button
          onClick={onClose}
          className="absolute top-4 right-4 text-slate-400 hover:text-white p-1 rounded-lg hover:bg-dark-border/50"
        >
          <X className="w-5 h-5" />
        </button>

        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-3">
            <div className="p-3 bg-amber-950/60 border border-amber-500/30 rounded-xl text-amber-400">
              <AlertTriangle className="w-6 h-6" />
            </div>
            <div>
              <h3 className="text-lg font-bold text-slate-100">Anomaly Detection Engine</h3>
              <p className="text-xs text-slate-400">Identify mathematical and statistical outliers</p>
            </div>
          </div>

          {/* Method Selector */}
          <div className="flex gap-1 bg-dark-bg p-1 rounded-xl border border-dark-border">
            <button
              onClick={() => setMethod('iqr')}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                method === 'iqr' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              IQR Method
            </button>
            <button
              onClick={() => setMethod('zscore')}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                method === 'zscore' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              Z-Score Method
            </button>
            <button
              onClick={() => setMethod('isolation_forest')}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                method === 'isolation_forest' ? 'bg-indigo-600 text-white' : 'text-slate-400 hover:text-slate-200'
              }`}
            >
              Isolation Forest (ML)
            </button>
          </div>
        </div>

        {/* Content */}
        {loading ? (
          <div className="py-16 text-center text-slate-400 text-xs flex flex-col items-center gap-2">
            <Cpu className="w-6 h-6 animate-spin text-amber-400" />
            <span>Calculating statistical anomaly bounds...</span>
          </div>
        ) : data ? (
          <div className="flex-1 overflow-y-auto pr-2">
            <div className="mb-3 text-xs text-slate-400 font-medium">
              Flagged <span className="text-amber-400 font-bold">{data.total_anomalies}</span> anomalous records via {method.toUpperCase()}
            </div>
            {data.anomalies.length === 0 ? (
              <div className="p-8 text-center text-slate-500 text-xs border border-dashed border-dark-border rounded-xl">
                No anomalies detected with the current parameters.
              </div>
            ) : (
              <div className="overflow-x-auto border border-dark-border rounded-xl">
                <table className="w-full text-left text-xs border-collapse">
                  <thead>
                    <tr className="bg-dark-bg/80 border-b border-dark-border text-slate-400">
                      <th className="p-3">Row #</th>
                      <th className="p-3">Column</th>
                      <th className="p-3">Actual Value</th>
                      <th className="p-3">Expected Range / Stats</th>
                      <th className="p-3">Anomaly Score</th>
                      <th className="p-3">Explanation</th>
                    </tr>
                  </thead>
                  <tbody>
                    {data.anomalies.map((anom, idx) => (
                      <tr key={idx} className="border-b border-dark-border/40 hover:bg-dark-bg/40 text-slate-300">
                        <td className="p-3 font-mono font-bold text-amber-400">#{anom.row_index}</td>
                        <td className="p-3 font-medium text-slate-200">{anom.column_name}</td>
                        <td className="p-3 font-bold text-slate-100">{typeof anom.actual_value === 'number' ? anom.actual_value.toLocaleString() : String(anom.actual_value)}</td>
                        <td className="p-3 font-mono text-[11px] text-slate-400">{anom.expected_range_or_stat}</td>
                        <td className="p-3 font-bold text-amber-400">{anom.anomaly_score}</td>
                        <td className="p-3 text-[11px] text-slate-300">{anom.explanation}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        ) : null}
      </div>
    </div>
  );
};
