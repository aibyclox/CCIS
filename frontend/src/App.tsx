import React, { useState } from 'react';
import { Navbar } from './components/Navbar';
import { DashboardPage } from './pages/DashboardPage';
import { BehavioralDnaPage } from './pages/BehavioralDnaPage';
import { LiveSessionPage } from './pages/LiveSessionPage';
import { AiReasoningPage } from './pages/AiReasoningPage';
import { DemoModePage } from './pages/DemoModePage';
import { ModelEvaluationPage } from './pages/ModelEvaluationPage';

export const App: React.FC = () => {
  const [currentTab, setCurrentTab] = useState<string>('dashboard');
  const [targetSessionId, setTargetSessionId] = useState<string | undefined>(undefined);

  const handleNavigateToSession = (sessionId: string) => {
    setTargetSessionId(sessionId);
    setCurrentTab('sessions');
  };

  const handleNavigateToReasoning = (sessionId: string) => {
    setTargetSessionId(sessionId);
    setCurrentTab('reasoning');
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#0A0E17] text-slate-100 selection:bg-cyan-500 selection:text-black">
      <Navbar
        currentTab={currentTab}
        onSelectTab={(tab) => {
          setCurrentTab(tab);
        }}
      />

      <main className="flex-1 pb-12">
        {currentTab === 'dashboard' && (
          <DashboardPage
            onNavigateToSession={handleNavigateToSession}
            onNavigateToReasoning={handleNavigateToReasoning}
          />
        )}
        {currentTab === 'dna' && <BehavioralDnaPage />}
        {currentTab === 'sessions' && (
          <LiveSessionPage
            initialSessionId={targetSessionId}
            onNavigateToReasoning={handleNavigateToReasoning}
          />
        )}
        {currentTab === 'reasoning' && (
          <AiReasoningPage initialSessionId={targetSessionId} />
        )}
        {currentTab === 'demo' && <DemoModePage />}
        {currentTab === 'evaluation' && <ModelEvaluationPage />}
      </main>

      <footer className="border-t border-soc-border py-4 bg-[#080B12] text-center text-xs font-mono text-slate-500">
        <div className="max-w-7xl mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-2">
          <span>
            Cognitive Cyber Immune System (CCIS) • Final-Year AIML Engineering Project
          </span>
          <span className="text-slate-600">
            Safe Simulated Environment • Defensive Behavioral Research Architecture
          </span>
        </div>
      </footer>
    </div>
  );
};

export default App;

