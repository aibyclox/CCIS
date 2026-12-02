import React, { useEffect, useState } from 'react';
import {
  Users,
  Shield,
  AlertTriangle,
  Flame,
  Activity,
  ArrowUpRight,
  RefreshCw,
  Clock,
  ExternalLink
} from 'lucide-react';
import {
  AreaChart,
  Area,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer
} from 'recharts';
import { api } from '../services/api';
import { DashboardSummary } from '../types';

interface DashboardPageProps {
  onNavigateToSession?: (sessionId: string) => void;
  onNavigateToReasoning?: (sessionId: string) => void;
}

export const DashboardPage: React.FC<DashboardPageProps> = ({
  onNavigateToSession,
  onNavigateToReasoning
}) => {
  const [data, setData] = useState<DashboardSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);

  const fetchSummary = async () => {
    try {
      setRefreshing(true);
      const res = await api.getDashboardSummary();
      setData(res);
    } catch (err) {
      console.error('Failed to load dashboard summary:', err);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  useEffect(() => {
    fetchSummary();
    const interval = setInterval(fetchSummary, 6000);
    return () => clearInterval(interval);
  }, []);

  if (loading && !data) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="flex flex-col items-center space-y-3">
          <RefreshCw className="h-8 w-8 text-cyan-400 animate-spin" />
          <p className="text-sm font-mono text-slate-400">Loading CCIS Command Center telemetry...</p>
        </div>
      </div>
    );
  }

  const cards = data?.cards || {
    active_users: 6,
    active_sessions: 24,
    normal_sessions: 19,
    suspicious_sessions: 3,
    critical_alerts: 2
  };
  const risk_distribution = data?.risk_distribution || [];
  const recent_alerts = data?.recent_alerts || [];
  const event_stream = data?.event_stream || [];
  const risk_trend = data?.risk_trend || [];

  return (
    <div className="space-y-6 max-w-7xl mx-auto px-4 py-6">
      {/* Page Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 border-b border-soc-border pb-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight flex items-center space-x-2">
            <span>CCIS COMMAND CENTER</span>
            <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse"></span>
          </h1>
          <p className="text-sm text-slate-400">
            Real-time behavioral contradiction surveillance, sequence tracking & counterfactual defenses.
          </p>
        </div>
        <div className="flex items-center space-x-3">
          <button
            onClick={fetchSummary}
            disabled={refreshing}
            className="flex items-center space-x-1.5 px-3 py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-xs font-mono text-slate-300 border border-slate-700 transition"
          >
            <RefreshCw className={`h-3.5 w-3.5 ${refreshing ? 'animate-spin' : ''}`} />
            <span>SYNC TELEMETRY</span>
          </button>
        </div>
      </div>

      {/* Top 5 Metric Cards */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
        <div className="bg-soc-card border border-soc-border rounded-lg p-4">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-mono uppercase tracking-wider">Active Users</span>
            <Users className="h-4 w-4 text-cyan-400" />
          </div>
          <p className="text-2xl font-bold font-mono text-white mt-2">{cards.active_users}</p>
          <span className="text-[11px] text-cyan-400 font-mono">6 Baselines Tracked</span>
        </div>

        <div className="bg-soc-card border border-soc-border rounded-lg p-4">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-mono uppercase tracking-wider">Active Sessions</span>
            <Activity className="h-4 w-4 text-blue-400" />
          </div>
          <p className="text-2xl font-bold font-mono text-white mt-2">{cards.active_sessions}</p>
          <span className="text-[11px] text-slate-400 font-mono">Live Monitoring</span>
        </div>

        <div className="bg-soc-card border border-soc-border rounded-lg p-4">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-mono uppercase tracking-wider">Normal Sessions</span>
            <Shield className="h-4 w-4 text-emerald-400" />
          </div>
          <p className="text-2xl font-bold font-mono text-emerald-400 mt-2">{cards.normal_sessions}</p>
          <span className="text-[11px] text-emerald-500 font-mono">Consistent Identity</span>
        </div>

        <div className="bg-soc-card border border-soc-border rounded-lg p-4">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-mono uppercase tracking-wider">Suspicious</span>
            <AlertTriangle className="h-4 w-4 text-amber-400" />
          </div>
          <p className="text-2xl font-bold font-mono text-amber-400 mt-2">{cards.suspicious_sessions}</p>
          <span className="text-[11px] text-amber-500 font-mono">Elevated Audit</span>
        </div>

        <div className="bg-soc-card border border-soc-border rounded-lg p-4 col-span-2 md:col-span-1">
          <div className="flex items-center justify-between text-slate-400">
            <span className="text-xs font-mono uppercase tracking-wider">Critical Alerts</span>
            <Flame className="h-4 w-4 text-red-500" />
          </div>
          <p className="text-2xl font-bold font-mono text-red-400 mt-2">{cards.critical_alerts}</p>
          <span className="text-[11px] text-red-400 font-mono">Contradiction &gt;80</span>
        </div>
      </div>

      {/* Middle Row: Trend & Risk Distribution */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Behavioral Risk Trend Chart */}
        <div className="lg:col-span-2 bg-soc-card border border-soc-border rounded-lg p-5">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono">
                Behavioral Risk & Contradiction Trend
              </h2>
              <p className="text-xs text-slate-400">Aggregated session deviation metrics over recent timeframe</p>
            </div>
            <div className="flex items-center space-x-3 text-xs font-mono">
              <span className="flex items-center space-x-1 text-cyan-400">
                <span className="h-2 w-2 rounded-full bg-cyan-400"></span>
                <span>Avg Risk</span>
              </span>
              <span className="flex items-center space-x-1 text-amber-400">
                <span className="h-2 w-2 rounded-full bg-amber-400"></span>
                <span>Contradiction</span>
              </span>
            </div>
          </div>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={risk_trend}>
                <defs>
                  <linearGradient id="riskGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#06B6D4" stopOpacity={0.35} />
                    <stop offset="95%" stopColor="#06B6D4" stopOpacity={0.0} />
                  </linearGradient>
                  <linearGradient id="contraGrad" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#F59E0B" stopOpacity={0.35} />
                    <stop offset="95%" stopColor="#F59E0B" stopOpacity={0.0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#1F293D" vertical={false} />
                <XAxis dataKey="date" stroke="#64748B" tick={{ fontSize: 11 }} />
                <YAxis stroke="#64748B" domain={[0, 100]} tick={{ fontSize: 11 }} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#0D131F', borderColor: '#1F293D', borderRadius: '6px' }}
                  itemStyle={{ fontSize: '12px' }}
                />
                <Area type="monotone" dataKey="average_risk" stroke="#06B6D4" strokeWidth={2} fillOpacity={1} fill="url(#riskGrad)" name="Avg Risk" />
                <Area type="monotone" dataKey="contradiction_level" stroke="#F59E0B" strokeWidth={2} fillOpacity={1} fill="url(#contraGrad)" name="Contradiction" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Risk Distribution Chart */}
        <div className="bg-soc-card border border-soc-border rounded-lg p-5">
          <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1">
            Session Risk Tiers
          </h2>
          <p className="text-xs text-slate-400 mb-4">Breakdown across active and historical sessions</p>
          <div className="h-48 flex items-center justify-center">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={risk_distribution} layout="vertical" margin={{ left: 15, right: 15 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#1F293D" horizontal={false} />
                <XAxis type="number" stroke="#64748B" tick={{ fontSize: 10 }} />
                <YAxis dataKey="name" type="category" stroke="#94A3B8" tick={{ fontSize: 10 }} width={80} />
                <Tooltip contentStyle={{ backgroundColor: '#0D131F', borderColor: '#1F293D', borderRadius: '6px' }} />
                <Bar dataKey="count" radius={[0, 4, 4, 0]}>
                  {risk_distribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.fill} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
          <div className="grid grid-cols-2 gap-2 mt-2 pt-3 border-t border-soc-border text-center text-xs font-mono">
            <div>
              <span className="text-slate-400">Low Risk:</span>{' '}
              <span className="text-emerald-400 font-bold">{cards.normal_sessions}</span>
            </div>
            <div>
              <span className="text-slate-400">High/Crit:</span>{' '}
              <span className="text-red-400 font-bold">{cards.critical_alerts}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom Row: Recent Alerts Table & Live Event Stream */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Recent Alerts */}
        <div className="lg:col-span-2 bg-soc-card border border-soc-border rounded-lg p-5">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono">
                Recent Security Contradiction Alerts
              </h2>
              <p className="text-xs text-slate-400">Sessions where observed behavior conflicts with identity profile</p>
            </div>
            <span className="px-2 py-0.5 text-xs font-mono rounded bg-red-950 text-red-400 border border-red-800">
              Live Triage
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs font-mono">
              <thead className="bg-slate-900/80 text-slate-400 border-b border-soc-border">
                <tr>
                  <th className="py-2.5 px-3">SESSION</th>
                  <th className="py-2.5 px-3">USER</th>
                  <th className="py-2.5 px-3">TIME</th>
                  <th className="py-2.5 px-3">CONTRADICTION</th>
                  <th className="py-2.5 px-3">RISK</th>
                  <th className="py-2.5 px-3">PRIMARY HYPOTHESIS</th>
                  <th className="py-2.5 px-3 text-right">ACTION</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-soc-border">
                {recent_alerts.length === 0 ? (
                  <tr>
                    <td colSpan={7} className="py-8 text-center text-slate-500 font-sans">
                      No high-risk contradiction alerts active. All authenticated sessions conform to baseline.
                    </td>
                  </tr>
                ) : (
                  recent_alerts.map((alert) => (
                    <tr key={alert.session_id} className="hover:bg-slate-800/40 transition">
                      <td className="py-2.5 px-3 text-cyan-400 font-semibold">{alert.session_id}</td>
                      <td className="py-2.5 px-3 text-slate-300">{alert.username}</td>
                      <td className="py-2.5 px-3 text-slate-400">{alert.timestamp}</td>
                      <td className="py-2.5 px-3">
                        <span className="px-2 py-0.5 rounded text-[11px] font-bold bg-amber-950 text-amber-400 border border-amber-800">
                          {alert.contradiction_score}/100
                        </span>
                      </td>
                      <td className="py-2.5 px-3">
                        <span
                          className={`px-2 py-0.5 rounded text-[11px] font-bold ${
                            alert.risk_level === 'CRITICAL'
                              ? 'bg-red-950 text-red-400 border border-red-800'
                              : 'bg-amber-950 text-amber-400 border border-amber-800'
                          }`}
                        >
                          {alert.risk_score} [{alert.risk_level}]
                        </span>
                      </td>
                      <td className="py-2.5 px-3 text-slate-300 max-w-[200px] truncate" title={alert.hypothesis}>
                        {alert.hypothesis}
                      </td>
                      <td className="py-2.5 px-3 text-right">
                        <button
                          onClick={() => onNavigateToReasoning?.(alert.session_id)}
                          className="inline-flex items-center space-x-1 text-cyan-400 hover:text-cyan-300 font-mono text-[11px] underline"
                        >
                          <span>Explain</span>
                          <ExternalLink className="h-3 w-3" />
                        </button>
                      </td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </div>
        </div>

        {/* Live Event Stream */}
        <div className="bg-soc-card border border-soc-border rounded-lg p-5">
          <div className="flex items-center justify-between mb-3">
            <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono flex items-center space-x-2">
              <Clock className="h-4 w-4 text-cyan-400" />
              <span>Live Ingestion Feed</span>
            </h2>
            <span className="text-[10px] text-slate-400 font-mono">STREAMING</span>
          </div>
          <div className="space-y-2 max-h-[320px] overflow-y-auto pr-1">
            {event_stream.map((evt) => (
              <div
                key={evt.id}
                className="p-2 rounded bg-slate-900/70 border border-slate-800/80 text-[11px] font-mono flex flex-col space-y-1 hover:border-slate-700 transition"
              >
                <div className="flex items-center justify-between">
                  <span className="text-cyan-400 font-bold">{evt.action}</span>
                  <span className="text-slate-500 text-[10px]">{evt.time}</span>
                </div>
                <div className="text-slate-300 flex items-center justify-between">
                  <span className="truncate max-w-[140px] text-slate-400">{evt.application}</span>
                  <span
                    className={`px-1 rounded text-[10px] ${
                      evt.risk > 40 ? 'bg-red-950 text-red-400' : 'bg-slate-800 text-slate-400'
                    }`}
                  >
                    risk: {evt.risk}
                  </span>
                </div>
                <div className="text-slate-500 text-[10px] truncate" title={evt.resource}>
                  {evt.resource}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

