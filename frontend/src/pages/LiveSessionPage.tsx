import React, { useEffect, useState } from 'react';
import {
  Terminal,
  ShieldCheck,
  AlertOctagon,
  ArrowRight,
  Clock,
  Layers,
  Activity,
  Cpu,
  RefreshCw,
  Info
} from 'lucide-react';
import { api } from '../services/api';
import { SessionSummary } from '../types';

interface LiveSessionPageProps {
  initialSessionId?: string;
  onNavigateToReasoning?: (sessionId: string) => void;
}

export const LiveSessionPage: React.FC<LiveSessionPageProps> = ({
  initialSessionId,
  onNavigateToReasoning
}) => {
  const [sessions, setSessions] = useState<SessionSummary[]>([]);
  const [selectedSessionId, setSelectedSessionId] = useState<string>(initialSessionId || '');
  const [sessionDetail, setSessionDetail] = useState<SessionSummary | null>(null);
  const [loading, setLoading] = useState(true);

  // Load session list
  useEffect(() => {
    const fetchList = async () => {
      try {
        const list = await api.getSessions();
        setSessions(list);
        if (!selectedSessionId && list.length > 0) {
          setSelectedSessionId(list[0].id);
        }
      } catch (err) {
        console.error('Failed to load sessions:', err);
      }
    };
    fetchList();
  }, []);

  // If initialSessionId changes from outside
  useEffect(() => {
    if (initialSessionId) {
      setSelectedSessionId(initialSessionId);
    }
  }, [initialSessionId]);

  // Load session details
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

  const contradiction = sessionDetail?.contradiction_score || 0;
  const isContradictory = contradiction > 60.0;

  return (
    <div className="space-y-6 max-w-7xl mx-auto px-4 py-6">
      {/* Header & Session Selector */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 border-b border-soc-border pb-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight flex items-center space-x-2">
            <Terminal className="h-6 w-6 text-cyan-400" />
            <span>LIVE SESSION SURVEILLANCE & TIMELINE</span>
          </h1>
          <p className="text-sm text-slate-400">
            Real-time audit telemetry, authentication verification, and behavioral identity comparison.
          </p>
        </div>

        <div className="flex items-center space-x-3">
          <label className="text-xs font-mono text-slate-400">INSPECT SESSION:</label>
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

      {loading || !sessionDetail ? (
        <div className="flex items-center justify-center min-h-[40vh]">
          <RefreshCw className="h-8 w-8 text-cyan-400 animate-spin" />
        </div>
      ) : (
        <>
          {/* CORE HYPOTHESIS DICHOTOMY BANNER: AUTHENTICATION vs BEHAVIORAL IDENTITY */}
          <div
            className={`border rounded-lg p-5 flex flex-col md:flex-row items-start md:items-center justify-between gap-4 ${
              isContradictory
                ? 'bg-red-950/30 border-red-800/80'
                : 'bg-emerald-950/20 border-emerald-800/60'
            }`}
          >
            <div className="flex items-center space-x-4">
              <div
                className={`h-12 w-12 rounded-lg flex items-center justify-center shrink-0 ${
                  isContradictory ? 'bg-red-900/50 text-red-400' : 'bg-emerald-900/50 text-emerald-400'
                }`}
              >
                {isContradictory ? <AlertOctagon className="h-7 w-7" /> : <ShieldCheck className="h-7 w-7" />}
              </div>
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <span className="text-xs font-mono text-slate-400">SESSION: {sessionDetail.id}</span>
                  <span className="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-slate-300">
                    USER: {sessionDetail.username} ({sessionDetail.user_role})
                  </span>
                </div>
                <div className="flex flex-wrap items-center gap-3 mt-1.5">
                  <span className="inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-full text-xs font-bold font-mono bg-emerald-950 text-emerald-300 border border-emerald-700">
                    <span>Authentication:</span>
                    <span>VALID ✓</span>
                  </span>

                  <span
                    className={`inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-full text-xs font-bold font-mono ${
                      isContradictory
                        ? 'bg-red-950 text-red-300 border border-red-700 animate-pulse'
                        : 'bg-emerald-950 text-emerald-300 border border-emerald-700'
                    }`}
                  >
                    <span>Behavioral Identity:</span>
                    <span>{isContradictory ? 'CONTRADICTORY 🔴' : 'CONSISTENT 🟢'}</span>
                  </span>
                </div>
              </div>
            </div>

            <div className="flex items-center space-x-4">
              <div className="text-right font-mono">
                <span className="text-[11px] text-slate-400 block">COMPOSITE RISK</span>
                <span
                  className={`text-2xl font-bold ${
                    sessionDetail.risk_score >= 80
                      ? 'text-red-400'
                      : sessionDetail.risk_score >= 50
                      ? 'text-amber-400'
                      : 'text-emerald-400'
                  }`}
                >
                  {sessionDetail.risk_score}/100
                </span>
              </div>
              <button
                onClick={() => onNavigateToReasoning?.(sessionDetail.id)}
                className="px-3.5 py-2 rounded bg-cyan-600 hover:bg-cyan-500 text-xs font-mono text-white flex items-center space-x-1.5 transition shadow"
              >
                <Cpu className="h-4 w-4" />
                <span>AI REASONING</span>
              </button>
            </div>
          </div>

          {/* 4 Score Metric Cards */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">CONTRADICTION SCORE</span>
              <p
                className={`text-2xl font-bold font-mono mt-1 ${
                  contradiction > 60 ? 'text-red-400' : 'text-emerald-400'
                }`}
              >
                {contradiction}
                <span className="text-xs text-slate-500 font-normal"> / 100</span>
              </p>
              <span className="text-[10px] text-slate-400 font-mono">7-Vector Weighted CCIS</span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">LSTM SEQUENCE SCORE</span>
              <p className="text-2xl font-bold font-mono text-amber-400 mt-1">
                {sessionDetail.analysis?.sequence_score ?? 0}
                <span className="text-xs text-slate-500 font-normal"> / 100</span>
              </p>
              <span className="text-[10px] text-slate-400 font-mono">Transition Surprisal</span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">ISOLATION FOREST ANOMALY</span>
              <p className="text-2xl font-bold font-mono text-blue-400 mt-1">
                {sessionDetail.anomaly_score}
                <span className="text-xs text-slate-500 font-normal"> / 100</span>
              </p>
              <span className="text-[10px] text-slate-400 font-mono">Baseline Outlier Density</span>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <span className="text-xs font-mono text-slate-400 block">TOP HYPOTHESIS</span>
              <p className="text-sm font-bold text-white mt-1.5 truncate" title={sessionDetail.hypothesis}>
                {sessionDetail.hypothesis}
              </p>
              <span className="text-[10px] text-cyan-400 font-mono">
                Confidence: {Math.round(sessionDetail.confidence * 100)}%
              </span>
            </div>
          </div>

          {/* Expected vs Observed Sequence Track */}
          <div className="bg-soc-card border border-soc-border rounded-lg p-5">
            <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-2 flex items-center space-x-2">
              <Layers className="h-4 w-4 text-cyan-400" />
              <span>Expected Baseline Sequence vs Observed Trajectory</span>
            </h2>

            <div className="space-y-3 mt-3 text-xs font-mono">
              {/* Expected */}
              <div className="p-3 rounded bg-slate-900 border border-slate-800 flex items-center space-x-2 overflow-x-auto">
                <span className="text-emerald-400 font-bold shrink-0">EXPECTED (DNA):</span>
                {(
                  sessionDetail.analysis?.counterfactual_result?.counterfactual_sequence || [
                    'LOGIN',
                    'VS_CODE',
                    'GIT',
                    'PROJECT_REPOSITORY',
                    'DOCUMENTATION',
                    'LOGOUT'
                  ]
                ).map((step, idx, arr) => (
                  <React.Fragment key={idx}>
                    <span className="px-2 py-0.5 rounded bg-emerald-950/60 text-emerald-300 border border-emerald-800 shrink-0">
                      {step}
                    </span>
                    {idx < arr.length - 1 && <ArrowRight className="h-3 w-3 text-slate-600 shrink-0" />}
                  </React.Fragment>
                ))}
              </div>

              {/* Observed */}
              <div
                className={`p-3 rounded border flex items-center space-x-2 overflow-x-auto ${
                  isContradictory
                    ? 'bg-red-950/30 border-red-800/80'
                    : 'bg-slate-900 border-slate-800'
                }`}
              >
                <span
                  className={`font-bold shrink-0 ${
                    isContradictory ? 'text-red-400' : 'text-cyan-400'
                  }`}
                >
                  OBSERVED:
                </span>
                {(
                  sessionDetail.analysis?.counterfactual_result?.observed_sequence ||
                  (sessionDetail.events || []).map((e) => e.application || e.action)
                ).map((step, idx, arr) => (
                  <React.Fragment key={idx}>
                    <span
                      className={`px-2 py-0.5 rounded shrink-0 ${
                        isContradictory && idx > 0
                          ? 'bg-red-950 text-red-300 border border-red-800 font-bold'
                          : 'bg-slate-800 text-cyan-300 border border-slate-700'
                      }`}
                    >
                      {step}
                    </span>
                    {idx < arr.length - 1 && <ArrowRight className="h-3 w-3 text-slate-600 shrink-0" />}
                  </React.Fragment>
                ))}
              </div>
            </div>
          </div>

          {/* Sequential Event Timeline */}
          <div className="bg-soc-card border border-soc-border rounded-lg p-5">
            <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-3 flex items-center space-x-2">
              <Clock className="h-4 w-4 text-cyan-400" />
              <span>Event Stream Timeline (Chronological Execution)</span>
            </h2>

            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs font-mono">
                <thead className="bg-slate-900 text-slate-400 border-b border-soc-border">
                  <tr>
                    <th className="py-2.5 px-3">#</th>
                    <th className="py-2.5 px-3">TIMESTAMP</th>
                    <th className="py-2.5 px-3">ACTION</th>
                    <th className="py-2.5 px-3">APPLICATION</th>
                    <th className="py-2.5 px-3">RESOURCE TARGET</th>
                    <th className="py-2.5 px-3">PRIVILEGE</th>
                    <th className="py-2.5 px-3">ORIGIN / DEVICE</th>
                    <th className="py-2.5 px-3">DATA VOL</th>
                    <th className="py-2.5 px-3 text-right">EVENT RISK</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-soc-border">
                  {(sessionDetail.events || []).map((evt, idx) => (
                    <tr key={evt.id || idx} className="hover:bg-slate-800/40 transition">
                      <td className="py-2.5 px-3 text-slate-500">{idx + 1}</td>
                      <td className="py-2.5 px-3 text-slate-400">
                        {evt.timestamp ? new Date(evt.timestamp).toLocaleTimeString() : '—'}
                      </td>
                      <td className="py-2.5 px-3 font-semibold text-cyan-300">{evt.action}</td>
                      <td className="py-2.5 px-3 text-slate-200">{evt.application}</td>
                      <td className="py-2.5 px-3 text-slate-400 max-w-xs truncate" title={evt.resource}>
                        {evt.resource}
                      </td>
                      <td className="py-2.5 px-3">
                        <span
                          className={`px-1.5 py-0.5 rounded text-[10px] ${
                            evt.privilege_level >= 3
                              ? 'bg-red-950 text-red-300 border border-red-800'
                              : 'bg-slate-800 text-slate-300'
                          }`}
                        >
                          L{evt.privilege_level}
                        </span>
                      </td>
                      <td className="py-2.5 px-3 text-slate-400">
                        {evt.location_category} ({evt.device})
                      </td>
                      <td className="py-2.5 px-3 text-slate-300">{evt.data_volume} MB</td>
                      <td className="py-2.5 px-3 text-right">
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                            evt.event_risk >= 70
                              ? 'bg-red-950 text-red-400'
                              : evt.event_risk >= 30
                              ? 'bg-amber-950 text-amber-400'
                              : 'bg-slate-800 text-slate-400'
                          }`}
                        >
                          {evt.event_risk}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </>
      )}
    </div>
  );
};

