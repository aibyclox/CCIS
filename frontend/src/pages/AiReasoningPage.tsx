import React, { useEffect, useState } from 'react';
import {
  Cpu,
  ShieldCheck,
  AlertTriangle,
  Layers,
  ArrowRight,
  TrendingDown,
  HelpCircle,
  CheckCircle2,
  AlertOctagon,
  FileText,
  Activity,
  GitBranch,
  RefreshCw
} from 'lucide-react';
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Cell
} from 'recharts';
import { api } from '../services/api';
import { SessionSummary } from '../types';

interface AiReasoningPageProps {
  initialSessionId?: string;
}

export const AiReasoningPage: React.FC<AiReasoningPageProps> = ({ initialSessionId }) => {
  const [sessions, setSessions] = useState<SessionSummary[]>([]);
  const [selectedSessionId, setSelectedSessionId] = useState<string>(initialSessionId || '');
  const [sessionDetail, setSessionDetail] = useState<SessionSummary | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchList = async () => {
      try {
        const list = await api.getSessions();
        setSessions(list);
        if (!selectedSessionId && list.length > 0) {
          // Default to the highest risk session for impressive demonstration
          const sorted = [...list].sort((a, b) => b.risk_score - a.risk_score);
          setSelectedSessionId(sorted[0].id);
        }
      } catch (err) {
        console.error('Failed to load sessions:', err);
      }
    };
    fetchList();
  }, []);

  useEffect(() => {
    if (initialSessionId) {
      setSelectedSessionId(initialSessionId);
    }
  }, [initialSessionId]);

  useEffect(() => {
    const fetchDetail = async () => {
      if (!selectedSessionId) return;
      setLoading(true);
      try {
        const det = await api.getSession(selectedSessionId);
        setSessionDetail(det);
      } catch (err) {
        console.error('Failed to load session details:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchDetail();
  }, [selectedSessionId]);

  const analysis = sessionDetail?.analysis;
  const contradiction = analysis?.contradiction_score ?? (sessionDetail?.contradiction_score || 0);
  const isHighRisk = (sessionDetail?.risk_score || 0) >= 60;

  // Hypothesis data for chart
  const hypothesisData = analysis?.hypothesis_probabilities
    ? Object.entries(analysis.hypothesis_probabilities).map(([name, prob]) => ({
        name,
        probability: prob
      }))
    : [];

  // Deviations data for chart
  const deviationData = analysis
    ? [
        { name: 'Application', value: analysis.application_deviation },
        { name: 'Resource Target', value: analysis.resource_deviation },
        { name: 'Action', value: analysis.action_deviation },
        { name: 'Sequence (LSTM)', value: analysis.sequence_score },
        { name: 'Temporal (Time)', value: analysis.temporal_deviation },
        { name: 'Privilege Level', value: analysis.privilege_deviation },
        { name: 'Context / Origin', value: analysis.context_deviation }
      ]
    : [];

  const cf = analysis?.counterfactual_result;

  return (
    <div className="space-y-6 max-w-7xl mx-auto px-4 py-6">
      {/* Header & Session Selector */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 border-b border-soc-border pb-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight flex items-center space-x-2">
            <Cpu className="h-6 w-6 text-cyan-400" />
            <span>AI COGNITIVE REASONING & COUNTERFACTUAL ENGINE</span>
          </h1>
          <p className="text-sm text-slate-400">
            Explainable behavioral contradiction deduction, competing attack hypotheses, and counterfactual intervention.
          </p>
        </div>

        <div className="flex items-center space-x-3">
          <label className="text-xs font-mono text-slate-400">TARGET SESSION:</label>
          <select
            value={selectedSessionId}
            onChange={(e) => setSelectedSessionId(e.target.value)}
            className="bg-soc-card border border-soc-border rounded px-3 py-1.5 text-xs font-mono text-cyan-300 focus:outline-none focus:border-cyan-500 max-w-xs"
          >
            {sessions.map((s) => (
              <option key={s.id} value={s.id}>
                {s.id} — {s.username} (Risk: {s.risk_score})
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* PIPELINE ARCHITECTURE VISUAL FLOW (Section 23) */}
      <div className="bg-soc-card border border-soc-border rounded-lg p-5">
        <h2 className="text-xs font-semibold text-slate-400 tracking-wider uppercase font-mono mb-3">
          CCIS Cognitive Pipeline Execution Flow
        </h2>
        <div className="flex flex-wrap items-center justify-between gap-2 text-xs font-mono">
          <div className="px-3 py-2 rounded bg-slate-900 border border-slate-700 text-slate-300">
            1. Raw Telemetry Events
          </div>
          <ArrowRight className="h-4 w-4 text-cyan-500 hidden sm:block" />
          <div className="px-3 py-2 rounded bg-slate-900 border border-slate-700 text-slate-300">
            2. Behavioral Profile (DNA)
          </div>
          <ArrowRight className="h-4 w-4 text-cyan-500 hidden sm:block" />
          <div className="px-3 py-2 rounded bg-slate-900 border border-slate-700 text-slate-300">
            3. LSTM Sequence Model
          </div>
          <ArrowRight className="h-4 w-4 text-cyan-500 hidden sm:block" />
          <div className="px-3 py-2 rounded bg-cyan-950/80 border border-cyan-700 text-cyan-300 font-bold">
            4. Contradiction Engine
          </div>
          <ArrowRight className="h-4 w-4 text-cyan-500 hidden sm:block" />
          <div className="px-3 py-2 rounded bg-slate-900 border border-slate-700 text-slate-300">
            5. Attack Hypotheses
          </div>
          <ArrowRight className="h-4 w-4 text-cyan-500 hidden sm:block" />
          <div className="px-3 py-2 rounded bg-slate-900 border border-slate-700 text-slate-300">
            6. Counterfactual Engine
          </div>
          <ArrowRight className="h-4 w-4 text-cyan-500 hidden sm:block" />
          <div className="px-3 py-2 rounded bg-emerald-950/80 border border-emerald-700 text-emerald-300 font-bold">
            7. Defensive Response
          </div>
        </div>
      </div>

      {loading || !sessionDetail ? (
        <div className="flex items-center justify-center min-h-[40vh]">
          <RefreshCw className="h-8 w-8 text-cyan-400 animate-spin" />
        </div>
      ) : (
        <>
          {/* Identity & Contradiction Banner */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">AUTHENTICATION IDENTITY</span>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">
                {sessionDetail.authentication_status} ✓
              </p>
              <span className="text-[11px] text-slate-400 font-mono">
                User: {sessionDetail.username} ({sessionDetail.user_role})
              </span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">BEHAVIORAL IDENTITY</span>
              <p
                className={`text-lg font-bold font-mono mt-1 ${
                  isHighRisk ? 'text-red-400 animate-pulse' : 'text-emerald-400'
                }`}
              >
                {isHighRisk ? 'CONTRADICTORY 🔴' : 'CONSISTENT 🟢'}
              </p>
              <span className="text-[11px] text-slate-400 font-mono">
                Contradiction: {contradiction}/100
              </span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">COMPOSITE RISK RATING</span>
              <p
                className={`text-2xl font-bold font-mono mt-1 ${
                  isHighRisk ? 'text-red-400' : 'text-emerald-400'
                }`}
              >
                {sessionDetail.risk_score}
                <span className="text-xs font-normal text-slate-500"> / 100 [{sessionDetail.risk_level}]</span>
              </p>
              <span className="text-[11px] text-slate-400 font-mono">Multi-factor weighted</span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">DOMINANT HYPOTHESIS</span>
              <p className="text-sm font-bold text-white mt-1.5 truncate" title={sessionDetail.hypothesis}>
                {sessionDetail.hypothesis}
              </p>
              <span className="text-[11px] text-cyan-400 font-mono">
                Model Confidence: {Math.round(sessionDetail.confidence * 100)}%
              </span>
            </div>
          </div>

          {/* Row 2: 7 Behavioral Deviations Breakdown & Competing Hypotheses */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* 7 Behavioral Deviations */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1">
                7-Vector Behavioral Deviation Breakdown
              </h2>
              <p className="text-xs text-slate-400 mb-4">
                Quantitative divergence across individual dimensions of user identity
              </p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={deviationData} layout="vertical" margin={{ top: 5, right: 30, left: 40, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1F293D" horizontal={false} />
                    <XAxis type="number" domain={[0, 100]} stroke="#64748B" tick={{ fontSize: 10 }} />
                    <YAxis dataKey="name" type="category" stroke="#94A3B8" tick={{ fontSize: 10 }} width={110} />
                    <Tooltip
                      contentStyle={{ backgroundColor: '#0D131F', borderColor: '#1F293D', borderRadius: '6px' }}
                      formatter={(val) => [`${val} / 100`, 'Deviation']}
                    />
                    <Bar dataKey="value" radius={[0, 4, 4, 0]}>
                      {deviationData.map((d, idx) => (
                        <Cell
                          key={`cell-${idx}`}
                          fill={d.value >= 70 ? '#EF4444' : d.value >= 40 ? '#F59E0B' : '#10B981'}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Competing Attack Hypotheses */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1">
                Competing Attack Hypotheses (Bayesian Evidential Ranking)
              </h2>
              <p className="text-xs text-slate-400 mb-4">
                Probabilistic likelihood distribution for competing operational explanations
              </p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={hypothesisData} layout="vertical" margin={{ top: 5, right: 30, left: 40, bottom: 5 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1F293D" horizontal={false} />
                    <XAxis type="number" domain={[0, 100]} unit="%" stroke="#64748B" tick={{ fontSize: 10 }} />
                    <YAxis dataKey="name" type="category" stroke="#94A3B8" tick={{ fontSize: 10 }} width={140} />
                    <Tooltip
                      contentStyle={{ backgroundColor: '#0D131F', borderColor: '#1F293D', borderRadius: '6px' }}
                      formatter={(val) => [`${val}%`, 'Probability']}
                    />
                    <Bar dataKey="probability" radius={[0, 4, 4, 0]}>
                      {hypothesisData.map((h, idx) => (
                        <Cell
                          key={`hypo-${idx}`}
                          fill={h.name.includes('Compromised') ? '#EF4444' : h.name.includes('Insider') ? '#F97316' : '#06B6D4'}
                        />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>

          {/* Row 3: Counterfactual Reasoning Engine (Section 14) */}
          <div className="bg-soc-card border border-soc-border rounded-lg p-5">
            <div className="flex items-center justify-between mb-3">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono flex items-center space-x-2">
                <GitBranch className="h-4 w-4 text-cyan-400" />
                <span>Counterfactual Reasoning Engine: Trajectory Reversion</span>
              </h2>
              <span className="text-xs font-mono text-cyan-400 px-2 py-0.5 rounded bg-cyan-950 border border-cyan-800">
                What would have to change for this session to look normal?
              </span>
            </div>

            {cf && (
              <div className="space-y-4">
                {/* Score Comparison Delta */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 p-4 rounded bg-slate-900 border border-slate-800 text-center font-mono">
                  <div>
                    <span className="text-slate-400 text-xs block">OBSERVED CONTRADICTION</span>
                    <span className="text-2xl font-bold text-red-400">{cf.original_contradiction}</span>
                  </div>
                  <div className="flex flex-col items-center justify-center">
                    <span className="text-emerald-400 text-xs font-bold flex items-center space-x-1">
                      <TrendingDown className="h-4 w-4" />
                      <span>DELTA: -{cf.score_delta} POINTS</span>
                    </span>
                    <span className="text-[10px] text-slate-500">Reversion to Baseline</span>
                  </div>
                  <div>
                    <span className="text-slate-400 text-xs block">COUNTERFACTUAL CONTRADICTION</span>
                    <span className="text-2xl font-bold text-emerald-400">{cf.counterfactual_contradiction}</span>
                  </div>
                </div>

                {/* Explanation text */}
                <div className="p-3.5 rounded bg-blue-950/30 border border-blue-900/60 text-xs text-blue-200">
                  <span className="font-bold text-cyan-300">Counterfactual Synthesis: </span>
                  {cf.explanation}
                </div>

                {/* Top Contributing Outlier Events */}
                <div>
                  <h3 className="text-xs font-mono font-bold text-slate-300 uppercase mb-2">
                    Leave-One-Out Marginal Contradiction Contributions (Root-Cause Events)
                  </h3>
                  <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-3">
                    {cf.highest_contributing_events.map((evt, idx) => (
                      <div
                        key={idx}
                        className={`p-3 rounded border text-xs font-mono ${
                          evt.is_outlier
                            ? 'bg-red-950/30 border-red-800/80'
                            : 'bg-slate-900 border-slate-800'
                        }`}
                      >
                        <div className="flex items-center justify-between text-slate-400 text-[10px]">
                          <span>EVENT #{evt.index}</span>
                          <span className="text-red-400 font-bold">+{evt.marginal_contradiction_impact} PTS</span>
                        </div>
                        <p className="text-white font-semibold mt-1">{evt.action}</p>
                        <p className="text-slate-400 text-[11px] truncate">{evt.application}</p>
                        <p className="text-slate-500 text-[10px] truncate" title={evt.resource}>
                          {evt.resource}
                        </p>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Row 4: Explainable Bullet Reasons & SOC Defensive Recommendation (Sections 15 & 16) */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Explainable Reasons */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-2 flex items-center space-x-2">
                <FileText className="h-4 w-4 text-cyan-400" />
                <span>Explainable Diagnostic Evidence</span>
              </h2>
              <p className="text-xs text-slate-400 mb-4">
                Specific behavioral contradictions identified without vague black-box declarations
              </p>

              <div className="space-y-2.5">
                {(analysis?.explanation || []).map((reason, idx) => (
                  <div
                    key={idx}
                    className="p-3 rounded bg-slate-900 border border-slate-800 flex items-start space-x-3 text-xs"
                  >
                    <span className="h-5 w-5 rounded-full bg-cyan-950 text-cyan-400 border border-cyan-800 flex items-center justify-center shrink-0 font-mono text-[11px]">
                      {idx + 1}
                    </span>
                    <span className="text-slate-300 leading-relaxed">{reason}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Defensive Recommendation */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-2 flex items-center space-x-2">
                <ShieldCheck className="h-4 w-4 text-emerald-400" />
                <span>Recommended Defensive Action</span>
              </h2>
              <p className="text-xs text-slate-400 mb-4">
                Risk-proportionate SOC mitigation controls (defensive recommendations only)
              </p>

              {analysis?.recommendation && (
                <div className="space-y-4">
                  <div className="p-4 rounded bg-slate-900 border border-slate-800">
                    <span className="text-[10px] font-mono text-slate-400 uppercase tracking-wider block">
                      SEVERITY TIER {analysis.recommendation.severity_tier} ACTION:
                    </span>
                    <p className="text-base font-bold text-white mt-1">
                      {analysis.recommendation.recommended_action}
                    </p>
                    <p className="text-xs text-slate-300 mt-2 leading-relaxed">
                      {analysis.recommendation.description}
                    </p>
                  </div>

                  <div>
                    <span className="text-xs font-mono font-bold text-slate-300 block mb-2 uppercase">
                      Suggested Mitigation Controls:
                    </span>
                    <div className="space-y-1.5">
                      {analysis.recommendation.suggested_controls.map((ctrl, idx) => (
                        <div
                          key={idx}
                          className="flex items-center space-x-2 text-xs font-mono text-cyan-300 p-2 rounded bg-slate-900/60 border border-slate-800"
                        >
                          <CheckCircle2 className="h-3.5 w-3.5 text-emerald-400 shrink-0" />
                          <span>{ctrl}</span>
                        </div>
                      ))}
                    </div>
                  </div>

                  <p className="text-[10px] font-mono text-slate-500 italic">
                    *{analysis.recommendation.disclaimer}
                  </p>
                </div>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
};

