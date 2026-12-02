import React from 'react';
import {
  ShieldAlert,
  Dna,
  Activity,
  Cpu,
  PlayCircle,
  BarChart3,
  ShieldCheck,
  Terminal
} from 'lucide-react';

interface NavbarProps {
  currentTab: string;
  onSelectTab: (tab: string) => void;
  activeAlertCount?: number;
}

export const Navbar: React.FC<NavbarProps> = ({ currentTab, onSelectTab, activeAlertCount = 0 }) => {
  const navItems = [
    { id: 'dashboard', label: 'Command Center', icon: Activity },
    { id: 'dna', label: 'Behavioral DNA', icon: Dna },
    { id: 'sessions', label: 'Live Sessions', icon: Terminal },
    { id: 'reasoning', label: 'AI Reasoning', icon: Cpu },
    { id: 'demo', label: 'Live Demo Mode', icon: PlayCircle, highlight: true },
    { id: 'evaluation', label: 'Model Evaluation', icon: BarChart3 }
  ];

  return (
    <header className="border-b border-soc-border bg-[#0D131F]/90 backdrop-blur sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Brand Logo & Title */}
          <div className="flex items-center space-x-3 cursor-pointer" onClick={() => onSelectTab('dashboard')}>
            <div className="h-10 w-10 rounded-lg bg-gradient-to-br from-cyan-500 to-blue-600 flex items-center justify-center shadow-lg shadow-cyan-500/20">
              <ShieldCheck className="h-6 w-6 text-white" />
            </div>
            <div>
              <div className="flex items-center space-x-2">
                <span className="text-xl font-bold tracking-wider text-white">CCIS</span>
                <span className="text-xs px-2 py-0.5 rounded-full bg-cyan-950 text-cyan-400 border border-cyan-800/60 font-mono">
                  v1.0.0
                </span>
              </div>
              <p className="text-[11px] text-slate-400 hidden md:block">
                Cognitive Cyber Immune System • Behavioral Contradiction Engine
              </p>
            </div>
          </div>

          {/* Navigation Links */}
          <nav className="flex space-x-1">
            {navItems.map((item) => {
              const Icon = item.icon;
              const isActive = currentTab === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => onSelectTab(item.id)}
                  className={`flex items-center space-x-2 px-3 py-2 rounded-md text-xs md:text-sm font-medium transition-all ${
                    isActive
                      ? 'bg-soc-accent/20 text-soc-cyan border border-soc-accent/40 text-cyan-300'
                      : item.highlight
                      ? 'text-amber-400 hover:bg-amber-950/30 border border-amber-500/30'
                      : 'text-slate-300 hover:bg-slate-800/60 hover:text-white'
                  }`}
                >
                  <Icon className={`h-4 w-4 ${isActive ? 'text-cyan-400' : item.highlight ? 'text-amber-400' : 'text-slate-400'}`} />
                  <span>{item.label}</span>
                  {item.id === 'sessions' && activeAlertCount > 0 && (
                    <span className="ml-1.5 px-1.5 py-0.2 rounded-full text-[10px] bg-red-600 text-white font-mono">
                      {activeAlertCount}
                    </span>
                  )}
                </button>
              );
            })}
          </nav>

          {/* System Status Indicator */}
          <div className="hidden lg:flex items-center space-x-3 text-xs font-mono">
            <div className="flex items-center space-x-2 px-2.5 py-1 rounded bg-slate-900 border border-slate-800">
              <span className="relative flex h-2 w-2">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
              </span>
              <span className="text-slate-300">CORE DEFENSE ACTIVE</span>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
};

