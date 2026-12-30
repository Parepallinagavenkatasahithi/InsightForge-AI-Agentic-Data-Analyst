import React, { Component } from 'react';
import type { ReactNode } from 'react';

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  message: string;
}

export class ErrorBoundary extends Component<Props, State> {
  state: State = { hasError: false, message: '' };

  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, message: error.message || 'Unexpected rendering error.' };
  }

  render(): ReactNode {
    if (this.state.hasError) {
      return (
        <div role="alert" className="min-h-screen bg-dark-bg text-slate-100 flex items-center justify-center p-6">
          <div className="max-w-md w-full bg-dark-card border border-red-500/40 rounded-2xl p-6 text-center space-y-3">
            <h1 className="text-lg font-bold text-red-400">Something went wrong</h1>
            <p className="text-xs text-slate-300">{this.state.message}</p>
            <button
              onClick={() => this.setState({ hasError: false, message: '' })}
              className="px-4 py-2 rounded-lg bg-indigo-600 hover:bg-indigo-500 text-xs font-semibold text-white"
            >
              Try Again
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

export const EmptyState: React.FC<{ title: string; subtitle: string }> = ({ title, subtitle }) => (
  <div className="p-8 text-center border border-dashed border-dark-border rounded-xl bg-dark-bg/40">
    <p className="text-sm font-semibold text-slate-200">{title}</p>
    <p className="text-xs text-slate-400 mt-1">{subtitle}</p>
  </div>
);
