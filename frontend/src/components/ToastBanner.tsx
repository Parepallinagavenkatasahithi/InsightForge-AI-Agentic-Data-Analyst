import React, { useEffect } from 'react';
import { X, CheckCircle2, AlertCircle } from 'lucide-react';

interface ToastBannerProps {
  message: string | null;
  variant?: 'error' | 'success';
  onDismiss: () => void;
}

export const ToastBanner: React.FC<ToastBannerProps> = ({ message, variant = 'error', onDismiss }) => {
  useEffect(() => {
    if (!message) return;
    const timer = window.setTimeout(onDismiss, 5000);
    return () => window.clearTimeout(timer);
  }, [message, onDismiss]);

  if (!message) return null;

  const isErr = variant === 'error';
  return (
    <div
      role={isErr ? 'alert' : 'status'}
      className={`fixed bottom-5 right-5 z-50 flex items-center gap-2 px-4 py-3 rounded-xl border shadow-xl text-xs font-medium ${
        isErr
          ? 'bg-red-950/90 border-red-500/40 text-red-200'
          : 'bg-emerald-950/90 border-emerald-500/40 text-emerald-200'
      }`}
    >
      {isErr ? <AlertCircle className="w-4 h-4 shrink-0" /> : <CheckCircle2 className="w-4 h-4 shrink-0" />}
      <span>{message}</span>
      <button onClick={onDismiss} aria-label="Dismiss notification" className="ml-2 hover:opacity-80">
        <X className="w-3.5 h-3.5" />
      </button>
    </div>
  );
};
