import React from 'react';
import { Download } from 'lucide-react';

interface ExportFormatMenuProps {
  onExport: (format: 'html' | 'md' | 'json') => void;
}

export const ExportFormatMenu: React.FC<ExportFormatMenuProps> = ({ onExport }) => (
  <div className="flex items-center gap-1.5">
    {(['html', 'md', 'json'] as const).map((fmt) => (
      <button
        key={fmt}
        type="button"
        onClick={() => onExport(fmt)}
        className="px-2.5 py-1 rounded-md bg-dark-bg border border-dark-border hover:border-emerald-500/50 text-[11px] font-semibold text-emerald-300 flex items-center gap-1 uppercase"
      >
        <Download className="w-3 h-3" /> {fmt}
      </button>
    ))}
  </div>
);
