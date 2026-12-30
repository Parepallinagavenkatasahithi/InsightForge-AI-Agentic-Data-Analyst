import React, { useState } from 'react';
import { X, UploadCloud, CheckCircle2, AlertCircle } from 'lucide-react';
import { api } from '../services/api';

interface UploadModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccess: () => void;
}

export const UploadModal: React.FC<UploadModalProps> = ({ isOpen, onClose, onSuccess }) => {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const [dragging, setDragging] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [successMsg, setSuccessMsg] = useState<string | null>(null);

  if (!isOpen) return null;

  const acceptFile = (selected: File) => {
    if (!selected.name.toLowerCase().endsWith('.csv')) {
      setError('Only CSV files are supported.');
      setFile(null);
      return;
    }
    if (selected.size === 0) {
      setError('Selected CSV file is empty.');
      setFile(null);
      return;
    }
    setError(null);
    setFile(selected);
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) acceptFile(e.target.files[0]);
  };

  const handleDrop = (e: React.DragEvent<HTMLLabelElement>) => {
    e.preventDefault();
    setDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) acceptFile(e.dataTransfer.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    setError(null);
    try {
      await api.uploadDataset(file);
      setSuccessMsg(`Successfully uploaded and validated '${file.name}'`);
      window.setTimeout(() => {
        onSuccess();
        onClose();
      }, 600);
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : 'Failed to upload CSV dataset.');
    } finally {
      setUploading(false);
    }
  };

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="Upload CSV Dataset"
      className="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4"
    >
      <div className="bg-dark-card border border-dark-border w-full max-w-md rounded-2xl p-6 shadow-2xl relative">
        <button
          onClick={onClose}
          aria-label="Close upload dialog"
          className="absolute top-4 right-4 text-slate-400 hover:text-white p-1 rounded-lg hover:bg-dark-border/50"
        >
          <X className="w-5 h-5" />
        </button>

        <h3 className="text-lg font-bold text-slate-100 mb-1">Upload CSV Dataset</h3>
        <p className="text-xs text-slate-400 mb-5">
          Drag and drop or click to select a CSV file for automated profiling.
        </p>

        <label
          onDragOver={(e) => {
            e.preventDefault();
            setDragging(true);
          }}
          onDragLeave={() => setDragging(false)}
          onDrop={handleDrop}
          className={`border-2 border-dashed rounded-xl p-8 flex flex-col items-center justify-center cursor-pointer transition-all bg-dark-bg/40 mb-4 group ${
            dragging ? 'border-indigo-400 bg-indigo-950/30' : 'border-dark-border hover:border-indigo-500/60'
          }`}
        >
          <UploadCloud className="w-10 h-10 text-indigo-400 mb-2 group-hover:scale-110 transition-transform" />
          <span className="text-xs font-semibold text-slate-200">
            {file ? file.name : 'Drag & drop or click to select CSV'}
          </span>
          <span className="text-[11px] text-slate-500 mt-1">Supports UTF-8, Latin1, CSV up to 50MB</span>
          <input type="file" accept=".csv" onChange={handleFileChange} className="hidden" />
        </label>

        {error && (
          <div role="alert" className="p-3 bg-red-950/40 border border-red-500/30 rounded-lg text-xs text-red-300 flex items-center gap-2 mb-4">
            <AlertCircle className="w-4 h-4 text-red-400 shrink-0" />
            <span>{error}</span>
          </div>
        )}

        {successMsg && (
          <div role="status" className="p-3 bg-emerald-950/40 border border-emerald-500/30 rounded-lg text-xs text-emerald-300 flex items-center gap-2 mb-4">
            <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0" />
            <span>{successMsg}</span>
          </div>
        )}

        <div className="flex justify-end gap-2 mt-4">
          <button onClick={onClose} className="py-2 px-4 rounded-xl text-xs font-medium text-slate-400 hover:text-white">
            Cancel
          </button>
          <button
            onClick={handleUpload}
            disabled={!file || uploading}
            className="py-2.5 px-5 rounded-xl bg-indigo-600 hover:bg-indigo-500 disabled:bg-slate-800 disabled:text-slate-600 text-white text-xs font-semibold shadow-lg shadow-indigo-600/25 active:scale-95 transition-all"
          >
            {uploading ? 'Validating & Profiling...' : 'Confirm Upload'}
          </button>
        </div>
      </div>
    </div>
  );
};
