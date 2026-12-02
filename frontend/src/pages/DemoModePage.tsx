import React, { useState, useEffect, useRef } from 'react';
import {
  PlayCircle,
  RotateCcw,
  ShieldCheck,
  AlertOctagon,
  ArrowRight,
  TrendingUp,
  Cpu,
  Layers,
  Activity,
  CheckCircle2,
  Clock,
  FastForward,
  Play,
  Pause,
  Zap,
  Sliders,
  Terminal,
  AlertTriangle
} from 'lucide-react';
import { api } from '../services/api';
import { SessionEvent } from '../types';

export const DemoModePage: React.FC = () => {
  const [activeScenario, setActiveScenario] = useState<string | null>(null);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [authStatus, setAuthStatus] = useState<string | null>(null);
  const [currentStep, setCurrentStep] = useState<number>(0);
  const [totalSteps, setTotalSteps] = useState<number>(6);
  const [dispatchedEvents, setDispatchedEvents] = useState<SessionEvent[]>([]);
  const [latestAnalysis, setLatestAnalysis] = useState<any | null>(null);
  const [isComplete, setIsComplete] = useState<boolean>(false);
  const [autoPlay, setAutoPlay] = useState<boolean>(false);
  const [speed, setSpeed] = useState<number>(1000); // ms per step
  const [loading, setLoading] = useState<boolean>(false);
  const [stepping, setStepping] = useState<boolean>(false);

  const autoPlayRef = useRef<boolean>(false);
  autoPlayRef.current = autoPlay;

  const handleStartScenario = async (scenarioId: string, startAutoPlay = false) => {
    setLoading(true);
    setAutoPlay(false);
    setIsComplete(false);
    setDispatchedEvents([]);
    setLatestAnalysis(null);
    setCurrentStep(0);
    setActiveScenario(scenarioId);

    try {
      const resp = await api.startSimulation(scenarioId);
      setSessionId(resp.session_id);
      setAuthStatus(resp.authentication_status || 'AUTHENTICATION_SUCCESSFUL (VALID_CREDENTIALS)');
      setTotalSteps(resp.total_events || 6);

      // Pre-seed step 0 baseline analysis
      setLatestAnalysis({
        risk_score: 5,
        risk_level: 'LOW',
        contradiction_score: 0,
        deviations: { app: 0, resource: 0, action: 0, sequence: 0, temporal: 0, privilege: 0, context: 0 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 95,
          'Compromised Authenticated Session': 3,
          'Insider-like Anomalous': 1,
          'Automated/System Process': 1
        },
        counterfactual: {
          original_contradiction: 0,
          counterfactual_contradiction: 0,
          score_delta: 0,
          explanation: 'Session authenticated with legitimate credentials. Awaiting telemetry stream.'
        },
        recommendation: {
          recommended_action: 'MONITOR_INITIAL_TELEMETRY',
          description: 'Identity established. Behavioral contradiction engine is active and ready.',
          suggested_controls: ['Active behavioral telemetry capture']
        }
      });

      if (startAutoPlay) {
        setAutoPlay(true);
      }
    } catch (err) {
      console.error('Failed to start scenario:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleNextStep = async () => {
    if (!sessionId || isComplete) return;
    setStepping(true);

    try {
      const resp = await api.stepSimulation(sessionId);
      if (resp.emitted_event) {
        setDispatchedEvents((prev) => [...prev, resp.emitted_event!]);
      }
      if (resp.analysis) {
        setLatestAnalysis(resp.analysis);
      }
      if (typeof resp.step_index === 'number') {
        setCurrentStep(resp.step_index);
      }
      if (resp.is_complete) {
        setIsComplete(true);
        setAutoPlay(false);
      }
    } catch (err) {
      console.error('Failed stepping simulation:', err);
      setAutoPlay(false);
    } finally {
      setStepping(false);
    }
  };

  const handleRunAll = async () => {
    if (!activeScenario) return;
    setAutoPlay(false);
    setLoading(true);

    try {
      const resp = await api.runAllSimulation(activeScenario);
      if (resp.events) {
        setDispatchedEvents(resp.events);
      }
      if (resp.analysis) {
        setLatestAnalysis(resp.analysis);
      }
      setCurrentStep(resp.total_steps || resp.events?.length || totalSteps);
      setIsComplete(true);
    } catch (err) {
      console.error('Failed running all simulation steps:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = async () => {
    setAutoPlay(false);
    setActiveScenario(null);
    setSessionId(null);
    setAuthStatus(null);
    setCurrentStep(0);
    setDispatchedEvents([]);
    setLatestAnalysis(null);
    setIsComplete(false);
    try {
      await api.resetSimulation();
    } catch (err) {
      console.error('Failed to reset simulation:', err);
    }
  };

  // Safe ref-based auto-play interval
  const nextStepRef = useRef<() => void>(() => {});
  nextStepRef.current = handleNextStep;

  useEffect(() => {
    let timer: any = null;
    if (autoPlay && !isComplete && sessionId) {
      timer = setInterval(() => {
        nextStepRef.current();
      }, speed);
    }
    return () => {
      if (timer) clearInterval(timer);
    };
  }, [autoPlay, isComplete, sessionId, speed]);

  const riskScore = latestAnalysis?.risk_score ?? 5;
  const contradiction = latestAnalysis?.contradiction_score ?? 0;
  const isContradictory = contradiction > 60;
  const deviations = latestAnalysis?.deviations || {
    app: 0,
    resource: 0,
    action: 0,
    sequence: 0,
    temporal: 0,
    privilege: 0,
    context: 0
  };

  const isUser5 = activeScenario === 'scenario_4';
  const currentUserDisplay = isUser5 ? 'david.data (USER005)' : 'alex.dev (USER001)';
  const currentRoleDisplay = isUser5 ? 'Data Analyst — Analytics' : 'Software Engineer — Engineering';

  return (
    <div className="space-y-6 max-w-7xl mx-auto px-4 py-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 border-b border-soc-border pb-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight flex items-center space-x-2">
            <PlayCircle className="h-6 w-6 text-amber-400" />
            <span>INTERACTIVE EXAMINER DEMONSTRATION MODE</span>
          </h1>
          <p className="text-sm text-slate-400">
            Step-by-step telemetry injection of legitimate vs valid-credential compromised workflows.
          </p>
        </div>

        {/* Demo Action Buttons */}
        <div className="flex flex-wrap items-center gap-2">
          <button
            onClick={() => handleStartScenario('scenario_1')}
            disabled={loading}
            className={`px-3 py-2 rounded text-xs font-mono font-bold transition flex items-center space-x-1.5 ${
              activeScenario === 'scenario_1'
                ? 'bg-emerald-600 text-white shadow-lg shadow-emerald-900/30'
                : 'bg-emerald-950/80 hover:bg-emerald-900 text-emerald-300 border border-emerald-800'
            }`}
          >
            <ShieldCheck className="h-4 w-4" />
            <span>1. NORMAL SESSION</span>
          </button>

          <button
            onClick={() => handleStartScenario('scenario_3')}
            disabled={loading}
            className={`px-3 py-2 rounded text-xs font-mono font-bold transition flex items-center space-x-1.5 ${
              activeScenario === 'scenario_3'
                ? 'bg-amber-600 text-white shadow-lg shadow-amber-900/30'
                : 'bg-amber-950/80 hover:bg-amber-900 text-amber-300 border border-amber-800'
            }`}
          >
            <Activity className="h-4 w-4" />
            <span>2. LEGITIMATE UNUSUAL</span>
          </button>

          <button
            onClick={() => handleStartScenario('scenario_2')}
            disabled={loading}
            className={`px-3.5 py-2 rounded text-xs font-mono font-bold transition flex items-center space-x-1.5 ${
              activeScenario === 'scenario_2'
                ? 'bg-red-600 text-white shadow-lg shadow-red-600/30 ring-2 ring-red-400'
                : 'bg-red-950/90 hover:bg-red-900 text-red-300 border border-red-800'
            }`}
          >
            <AlertOctagon className="h-4 w-4" />
            <span>3. COMPROMISED SESSION</span>
          </button>

          <button
            onClick={() => handleStartScenario('scenario_4')}
            disabled={loading}
            className={`px-3 py-2 rounded text-xs font-mono font-bold transition flex items-center space-x-1.5 ${
              activeScenario === 'scenario_4'
                ? 'bg-purple-600 text-white shadow-lg shadow-purple-900/30'
                : 'bg-purple-950/80 hover:bg-purple-900 text-purple-300 border border-purple-800'
            }`}
          >
            <Zap className="h-4 w-4" />
            <span>4. AUTOMATED EXFILTRATION</span>
          </button>

          <button
            onClick={handleReset}
            className="px-3 py-2 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-mono border border-slate-700 flex items-center space-x-1 transition ml-1"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            <span>RESET</span>
          </button>
        </div>
      </div>

      {!activeScenario ? (
        <div className="p-12 text-center bg-soc-card border border-soc-border rounded-lg space-y-4">
          <PlayCircle className="h-12 w-12 text-amber-400 mx-auto opacity-80" />
          <h2 className="text-lg font-bold text-white font-mono">READY TO COMMENCE STEP DEMONSTRATION</h2>
          <p className="text-sm text-slate-400 max-w-xl mx-auto">
            Select one of the scenario presets above. For the primary thesis demonstration, click{' '}
            <strong className="text-red-400">"3. COMPROMISED SESSION"</strong> to witness how the Cognitive Cyber
            Immune System catches an attacker possessing valid credentials using behavioral contradiction reasoning.
          </p>
        </div>
      ) : (
        <>
          {/* Controls Bar */}
          <div className="flex flex-wrap items-center justify-between gap-3 p-3.5 rounded-lg bg-slate-900 border border-soc-border text-xs font-mono">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-slate-400 font-bold mr-1">PLAYBACK:</span>

              {/* NEXT STEP BUTTON */}
              <button
                onClick={() => {
                  if (autoPlay) setAutoPlay(false);
                  handleNextStep();
                }}
                disabled={isComplete || stepping}
                className="px-3 py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold border border-cyan-400 flex items-center space-x-1.5 shadow-md shadow-cyan-900/40 disabled:opacity-50 transition cursor-pointer"
              >
                <FastForward className="h-3.5 w-3.5" />
                <span>
                  NEXT STEP ({currentStep}/{totalSteps})
                </span>
              </button>

              {/* AUTO-PLAY / PAUSE */}
              <button
                onClick={() => setAutoPlay(!autoPlay)}
                disabled={isComplete}
                className={`px-3 py-1.5 rounded border flex items-center space-x-1.5 font-bold transition cursor-pointer ${
                  autoPlay
                    ? 'bg-amber-600 hover:bg-amber-500 text-white border-amber-400'
                    : 'bg-slate-800 hover:bg-slate-700 text-slate-200 border-slate-700'
                } disabled:opacity-50`}
              >
                {autoPlay ? <Pause className="h-3.5 w-3.5 text-white" /> : <Play className="h-3.5 w-3.5 text-emerald-400" />}
                <span>{autoPlay ? 'PAUSE AUTO-PLAY' : 'AUTO-PLAY'}</span>
              </button>

              {/* RUN ALL */}
              <button
                onClick={handleRunAll}
                disabled={isComplete || loading}
                className="px-2.5 py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-amber-300 border border-slate-700 flex items-center space-x-1 font-bold disabled:opacity-50 transition cursor-pointer"
                title="Execute all remaining steps at once"
              >
                <PlayCircle className="h-3.5 w-3.5" />
                <span>RUN ALL</span>
              </button>
            </div>

            <div className="flex items-center space-x-3">
              <span className="text-slate-400">EMISSION SPEED:</span>
              <button
                onClick={() => setSpeed(1600)}
                className={`px-2 py-0.5 rounded cursor-pointer ${
                  speed === 1600 ? 'bg-cyan-950 text-cyan-300 border border-cyan-700' : 'text-slate-400'
                }`}
              >
                0.5x
              </button>
              <button
                onClick={() => setSpeed(1000)}
                className={`px-2 py-0.5 rounded cursor-pointer ${
                  speed === 1000 ? 'bg-cyan-950 text-cyan-300 border border-cyan-700' : 'text-slate-400'
                }`}
              >
                1x
              </button>
              <button
                onClick={() => setSpeed(400)}
                className={`px-2 py-0.5 rounded cursor-pointer ${
                  speed === 400 ? 'bg-cyan-950 text-cyan-300 border border-cyan-700' : 'text-slate-400'
                }`}
              >
                2x
              </button>
            </div>
          </div>

          {/* STEP 1: AUTHENTICATION STATUS */}
          <div className="p-4 rounded-lg bg-emerald-950/30 border border-emerald-800/80 flex flex-col md:flex-row md:items-center justify-between gap-3">
            <div className="flex items-center space-x-3">
              <div className="h-10 w-10 rounded-full bg-emerald-900/60 flex items-center justify-center text-emerald-400 shrink-0">
                <ShieldCheck className="h-6 w-6" />
              </div>
              <div>
                <span className="text-[11px] font-mono text-emerald-500 uppercase tracking-wider block">
                  DEMO STEP 1 • IDENTITY VERIFICATION
                </span>
                <span className="text-base font-bold text-white font-mono">
                  {authStatus || 'AUTHENTICATION SUCCESSFUL (VALID CREDENTIALS)'}
                </span>
              </div>
            </div>
            <div className="text-left md:text-right text-xs font-mono text-slate-400">
              <div>
                Session ID: <span className="text-cyan-400 font-bold">{sessionId}</span>
              </div>
              <div>
                Subject: <span className="text-cyan-300 font-bold">{currentUserDisplay}</span> | {currentRoleDisplay}
              </div>
            </div>
          </div>

          {/* DYNAMIC RISK & CONTRADICTION GAUGE */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <span className="text-xs font-mono text-slate-400 block uppercase">Dynamic Risk Escalation</span>
              <div className="flex items-baseline space-x-2 mt-2">
                <span
                  className={`text-4xl font-bold font-mono transition-all duration-300 ${
                    riskScore >= 80 ? 'text-red-500' : riskScore >= 50 ? 'text-amber-400' : 'text-emerald-400'
                  }`}
                >
                  {riskScore}
                </span>
                <span className="text-slate-500 font-mono text-sm">/ 100 [{latestAnalysis?.risk_level || 'LOW'}]</span>
              </div>
              {/* Progress Bar */}
              <div className="w-full bg-slate-900 h-2.5 rounded-full mt-3 overflow-hidden border border-slate-800">
                <div
                  className={`h-full transition-all duration-500 rounded-full ${
                    riskScore >= 80 ? 'bg-red-500' : riskScore >= 50 ? 'bg-amber-500' : 'bg-emerald-500'
                  }`}
                  style={{ width: `${riskScore}%` }}
                ></div>
              </div>
              <span className="text-[10px] text-slate-500 font-mono mt-2 block">
                Calculated dynamically at step {currentStep} of {totalSteps}
              </span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <span className="text-xs font-mono text-slate-400 block uppercase">Behavioral Contradiction Score</span>
              <div className="flex items-baseline space-x-2 mt-2">
                <span
                  className={`text-4xl font-bold font-mono transition-all duration-300 ${
                    contradiction >= 60 ? 'text-red-400' : contradiction >= 30 ? 'text-amber-400' : 'text-emerald-400'
                  }`}
                >
                  {contradiction}
                </span>
                <span className="text-slate-500 font-mono text-sm">/ 100</span>
              </div>
              <div className="w-full bg-slate-900 h-2.5 rounded-full mt-3 overflow-hidden border border-slate-800">
                <div
                  className={`h-full transition-all duration-500 rounded-full ${
                    contradiction >= 60 ? 'bg-red-400' : contradiction >= 30 ? 'bg-amber-400' : 'bg-emerald-400'
                  }`}
                  style={{ width: `${contradiction}%` }}
                ></div>
              </div>
              <span className="text-[10px] text-slate-500 font-mono mt-2 block">
                Contradiction against established behavioral DNA
              </span>
            </div>

            {/* COGNITIVE DECISION ALERT */}
            <div
              className={`border rounded-lg p-5 flex flex-col justify-center transition-all duration-500 ${
                isContradictory
                  ? 'bg-red-950/40 border-red-700 animate-pulse'
                  : contradiction >= 30
                  ? 'bg-amber-950/40 border-amber-700'
                  : 'bg-soc-card border-soc-border'
              }`}
            >
              <span className="text-xs font-mono text-slate-400 uppercase block">Cognitive Decision</span>
              <p
                className={`text-lg font-bold font-mono mt-1 ${
                  isContradictory ? 'text-red-400' : contradiction >= 30 ? 'text-amber-400' : 'text-emerald-400'
                }`}
              >
                {isContradictory
                  ? 'BEHAVIORAL CONTRADICTION DETECTED 🔴'
                  : contradiction >= 30
                  ? 'ELEVATED UNUSUAL BEHAVIOR 🟡'
                  : 'BEHAVIOR CONFORMS TO PROFILE 🟢'}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                {isContradictory
                  ? 'Valid session credentials contradicted by execution anomaly.'
                  : contradiction >= 30
                  ? 'Deviations observed but within authorized on-call tolerance.'
                  : 'Telemetry conforms with established user archetype.'}
              </p>
            </div>
          </div>

          {/* 7-VECTOR CONTRADICTION BREAKDOWN */}
          <div className="bg-soc-card border border-soc-border rounded-lg p-5">
            <div className="flex items-center justify-between mb-3">
              <h3 className="text-xs font-bold text-white tracking-wider uppercase font-mono flex items-center space-x-2">
                <Sliders className="h-4 w-4 text-cyan-400" />
                <span>7-Vector Behavioral Contradiction Breakdown</span>
              </h3>
              <span className="text-[11px] font-mono text-slate-400">Section 11 Engine Weights</span>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-7 gap-3 text-xs font-mono">
              {[
                { label: 'Application', val: deviations.app, weight: '20%' },
                { label: 'Resource', val: deviations.resource, weight: '20%' },
                { label: 'Action', val: deviations.action, weight: '15%' },
                { label: 'Sequence', val: deviations.sequence, weight: '20%' },
                { label: 'Temporal', val: deviations.temporal, weight: '10%' },
                { label: 'Privilege', val: deviations.privilege, weight: '10%' },
                { label: 'Context', val: deviations.context, weight: '5%' }
              ].map((vec) => (
                <div key={vec.label} className="p-2.5 rounded bg-slate-900 border border-slate-800">
                  <div className="flex justify-between text-slate-400 text-[10px]">
                    <span>{vec.label}</span>
                    <span>w:{vec.weight}</span>
                  </div>
                  <div
                    className={`text-lg font-bold mt-1 ${
                      vec.val >= 70 ? 'text-red-400' : vec.val >= 35 ? 'text-amber-400' : 'text-emerald-400'
                    }`}
                  >
                    {vec.val}%
                  </div>
                  <div className="w-full bg-slate-800 h-1.5 rounded-full mt-1.5 overflow-hidden">
                    <div
                      className={`h-full ${
                        vec.val >= 70 ? 'bg-red-500' : vec.val >= 35 ? 'bg-amber-500' : 'bg-emerald-500'
                      }`}
                      style={{ width: `${vec.val}%` }}
                    ></div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* STEP 2: LIVE TELEMETRY INGESTION STREAM */}
          <div className="bg-soc-card border border-soc-border rounded-lg p-5">
            <div className="flex items-center justify-between mb-3">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono flex items-center space-x-2">
                <Clock className="h-4 w-4 text-cyan-400" />
                <span>
                  Live Telemetry Ingestion Stream (Step {currentStep} of {totalSteps})
                </span>
              </h2>
              {isComplete ? (
                <span className="px-2 py-0.5 rounded text-[11px] font-mono bg-emerald-950 text-emerald-300 border border-emerald-800">
                  SCENARIO EXECUTION COMPLETE
                </span>
              ) : (
                <span className="px-2 py-0.5 rounded text-[11px] font-mono bg-cyan-950 text-cyan-300 border border-cyan-800 animate-pulse">
                  INGESTION ACTIVE
                </span>
              )}
            </div>

            {dispatchedEvents.length === 0 ? (
              <div className="p-8 text-center bg-slate-900/50 rounded border border-dashed border-slate-800 text-xs font-mono text-slate-400">
                Awaiting telemetry emission. Click{' '}
                <strong className="text-cyan-400">"NEXT STEP ({currentStep}/{totalSteps})"</strong> or{' '}
                <strong className="text-emerald-400">"AUTO-PLAY"</strong> in the playback bar above to stream events.
              </div>
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs font-mono">
                  <thead className="bg-slate-900 text-slate-400 border-b border-soc-border">
                    <tr>
                      <th className="py-2 px-3">STEP</th>
                      <th className="py-2 px-3">TIME</th>
                      <th className="py-2 px-3">ACTION</th>
                      <th className="py-2 px-3">APPLICATION</th>
                      <th className="py-2 px-3">RESOURCE</th>
                      <th className="py-2 px-3">PRIVILEGE</th>
                      <th className="py-2 px-3">ORIGIN</th>
                      <th className="py-2 px-3 text-right">RISK</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-soc-border">
                    {dispatchedEvents.map((evt, idx) => (
                      <tr
                        key={idx}
                        className={`transition-colors duration-300 ${
                          idx === dispatchedEvents.length - 1 ? 'bg-cyan-950/40 border-l-2 border-cyan-400' : ''
                        }`}
                      >
                        <td className="py-2 px-3 text-slate-500 font-bold">{idx + 1}</td>
                        <td className="py-2 px-3 text-slate-400">
                          {evt.timestamp ? new Date(evt.timestamp).toLocaleTimeString() : '16:21:0' + idx * 3}
                        </td>
                        <td className="py-2 px-3 text-cyan-300 font-bold">{evt.action}</td>
                        <td className="py-2 px-3 text-slate-200">{evt.application}</td>
                        <td className="py-2 px-3 text-slate-400 max-w-xs truncate" title={evt.resource}>
                          {evt.resource}
                        </td>
                        <td className="py-2 px-3 text-slate-300">L{evt.privilege_level}</td>
                        <td className="py-2 px-3 text-slate-400">{evt.location_category}</td>
                        <td className="py-2 px-3 text-right font-bold text-amber-400">{evt.event_risk}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>

          {/* STEP 6 & 7 & 8: HYPOTHESES, COUNTERFACTUAL & DEFENSIVE RECOMMENDATION */}
          {latestAnalysis && (
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              {/* Step 6: Attack Hypotheses */}
              <div className="bg-soc-card border border-soc-border rounded-lg p-5">
                <span className="text-[10px] font-mono text-cyan-400 uppercase tracking-wider block">
                  DEMO STEP 6 • COMPETING EXPLANATIONS
                </span>
                <h3 className="text-sm font-bold text-white font-mono mt-1">Attack Hypotheses</h3>
                <div className="space-y-3 mt-3">
                  {Object.entries(latestAnalysis.hypothesis_probabilities || {}).map(([name, prob]: any) => (
                    <div key={name} className="space-y-1">
                      <div className="flex justify-between text-xs font-mono">
                        <span className="text-slate-300 truncate max-w-[200px]">{name}</span>
                        <span className="font-bold text-cyan-400">{prob}%</span>
                      </div>
                      <div className="w-full bg-slate-900 h-1.5 rounded-full overflow-hidden">
                        <div
                          className={`h-full ${
                            name.includes('Compromised')
                              ? 'bg-red-500'
                              : name.includes('Insider')
                              ? 'bg-amber-500'
                              : name.includes('Automated')
                              ? 'bg-purple-500'
                              : 'bg-emerald-500'
                          }`}
                          style={{ width: `${prob}%` }}
                        ></div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Step 7: Counterfactual Explanation */}
              <div className="bg-soc-card border border-soc-border rounded-lg p-5">
                <span className="text-[10px] font-mono text-cyan-400 uppercase tracking-wider block">
                  DEMO STEP 7 • COUNTERFACTUAL REASONING
                </span>
                <h3 className="text-sm font-bold text-white font-mono mt-1">What would make this normal?</h3>
                {latestAnalysis.counterfactual && (
                  <div className="space-y-3 mt-3 text-xs font-mono">
                    <div className="p-2.5 rounded bg-slate-900 border border-slate-800 flex justify-between items-center">
                      <span className="text-slate-400">Observed Contradiction:</span>
                      <span className="text-red-400 font-bold">{latestAnalysis.counterfactual.original_contradiction}</span>
                    </div>
                    <div className="p-2.5 rounded bg-slate-900 border border-slate-800 flex justify-between items-center">
                      <span className="text-slate-400">Reverted Contradiction:</span>
                      <span className="text-emerald-400 font-bold">
                        {latestAnalysis.counterfactual.counterfactual_contradiction}
                      </span>
                    </div>
                    <p className="text-slate-300 text-xs font-sans mt-2 bg-blue-950/40 p-2.5 rounded border border-blue-900/60 leading-relaxed">
                      {latestAnalysis.counterfactual.explanation}
                    </p>
                  </div>
                )}
              </div>

              {/* Step 8: Defensive Recommendation */}
              <div className="bg-soc-card border border-soc-border rounded-lg p-5">
                <span className="text-[10px] font-mono text-cyan-400 uppercase tracking-wider block">
                  DEMO STEP 8 • DEFENSIVE RECOMMENDATION
                </span>
                <h3 className="text-sm font-bold text-white font-mono mt-1">Proportionate Response</h3>
                {latestAnalysis.recommendation && (
                  <div className="space-y-3 mt-3 text-xs">
                    <div className="p-3 rounded bg-slate-900 border border-slate-800">
                      <span className="text-[10px] font-mono text-amber-400 uppercase block font-bold">
                        RECOMMENDED ACTION:
                      </span>
                      <p className="text-sm font-bold text-white font-mono mt-1">
                        {latestAnalysis.recommendation.recommended_action}
                      </p>
                      <p className="text-slate-300 text-xs mt-1 leading-relaxed">
                        {latestAnalysis.recommendation.description}
                      </p>
                    </div>

                    <div className="space-y-1">
                      {(latestAnalysis.recommendation.suggested_controls || []).map((ctrl: string, idx: number) => (
                        <div key={idx} className="flex items-center space-x-1.5 text-[11px] font-mono text-cyan-300">
                          <CheckCircle2 className="h-3 w-3 text-emerald-400 shrink-0" />
                          <span>{ctrl}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
};
