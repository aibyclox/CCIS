import React, { Component, ErrorInfo, ReactNode } from 'react';
import { AlertOctagon, RefreshCw } from 'lucide-react';

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  error: Error | null;
}

export class ErrorBoundary extends Component<Props, State> {
  public state: State = {
    hasError: false,
    error: null
  };

  public static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('CCIS Uncaught Component Error:', error, errorInfo);
  }

  public handleReload = () => {
    window.location.reload();
  };

  public render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen bg-[#0A0E17] text-slate-100 flex items-center justify-center p-6">
          <div className="max-w-lg w-full bg-[#111827] border border-red-500/40 rounded-xl p-6 shadow-2xl space-y-4">
            <div className="flex items-center space-x-3 text-red-400">
              <AlertOctagon className="h-8 w-8 flex-shrink-0" />
              <div>
                <h2 className="text-lg font-bold tracking-tight">CCIS Security Console Interrupted</h2>
                <p className="text-xs text-slate-400 font-mono">Component Lifecycle Recovery Handler</p>
              </div>
            </div>

            <div className="p-3 bg-black/60 rounded border border-red-900/50 text-xs font-mono text-red-300 break-all">
              {this.state.error?.message || 'An unknown render error occurred.'}
            </div>

            <div className="flex justify-end space-x-3 pt-2">
              <button
                onClick={this.handleReload}
                className="flex items-center space-x-2 px-4 py-2 rounded bg-cyan-600 hover:bg-cyan-500 text-white text-xs font-mono font-medium transition"
              >
                <RefreshCw className="h-3.5 w-3.5" />
                <span>RELOAD COMMAND CENTER</span>
              </button>
            </div>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}

