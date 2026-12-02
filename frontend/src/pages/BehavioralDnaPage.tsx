import React, { useEffect, useState } from 'react';
import {
  Dna,
  UserCheck,
  Clock,
  Shield,
  Laptop,
  Layers,
  ArrowRight,
  TrendingUp,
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
  PieChart,
  Pie,
  Cell
} from 'recharts';
import { api } from '../services/api';
import { User, BehavioralProfile } from '../types';

const COLORS = ['#06B6D4', '#3B82F6', '#8B5CF6', '#10B981', '#F59E0B', '#EC4899'];

export const BehavioralDnaPage: React.FC = () => {
  const [users, setUsers] = useState<User[]>([]);
  const [selectedUserId, setSelectedUserId] = useState<string>('USER001');
  const [profile, setProfile] = useState<BehavioralProfile | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchUsers = async () => {
      try {
        const uList = await api.getUsers();
        setUsers(uList);
      } catch (err) {
        console.error('Failed to load users:', err);
      }
    };
    fetchUsers();
  }, []);

  useEffect(() => {
    const fetchProfile = async () => {
      if (!selectedUserId) return;
      setLoading(true);
      try {
        const p = await api.getUserBehavior(selectedUserId);
        setProfile(p);
      } catch (err) {
        console.error('Failed to load profile:', err);
      } finally {
        setLoading(false);
      }
    };
    fetchProfile();
  }, [selectedUserId]);

  const appData = profile?.common_applications
    ? Object.entries(profile.common_applications).map(([app, freq]) => ({
        name: app,
        percentage: Math.round(freq * 100)
      }))
    : [];

  const resourceData = profile?.common_resources
    ? Object.entries(profile.common_resources).map(([res, freq]) => ({
        name: res.split('/').pop() || res,
        fullName: res,
        percentage: Math.round(freq * 100)
      }))
    : [];

  return (
    <div className="space-y-6 max-w-7xl mx-auto px-4 py-6">
      {/* Header & User Selector */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 border-b border-soc-border pb-4">
        <div>
          <h1 className="text-2xl font-bold text-white tracking-tight flex items-center space-x-2">
            <Dna className="h-6 w-6 text-cyan-400" />
            <span>BEHAVIORAL DNA PROFILER</span>
          </h1>
          <p className="text-sm text-slate-400">
            Learned normative behavioral identity, application affinity, and Markov sequence signatures.
          </p>
        </div>

        {/* User Selector Dropdown */}
        <div className="flex items-center space-x-3">
          <label className="text-xs font-mono text-slate-400">TARGET IDENTITY:</label>
          <select
            value={selectedUserId}
            onChange={(e) => setSelectedUserId(e.target.value)}
            className="bg-soc-card border border-soc-border rounded px-3 py-1.5 text-xs font-mono text-cyan-300 focus:outline-none focus:border-cyan-500"
          >
            {users.map((u) => (
              <option key={u.id} value={u.id}>
                {u.id} — {u.username} ({u.role})
              </option>
            ))}
          </select>
        </div>
      </div>

      {loading || !profile ? (
        <div className="flex items-center justify-center min-h-[40vh]">
          <RefreshCw className="h-8 w-8 text-cyan-400 animate-spin" />
        </div>
      ) : (
        <>
          {/* Top Identity Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <div className="flex items-center space-x-2 text-slate-400 text-xs font-mono">
                <UserCheck className="h-4 w-4 text-cyan-400" />
                <span>USER IDENTITY</span>
              </div>
              <p className="text-lg font-bold text-white mt-1">{profile.username}</p>
              <p className="text-xs text-slate-400 font-mono">{profile.role}</p>
              <div className="mt-2 inline-block px-2 py-0.5 rounded bg-blue-950 text-blue-400 border border-blue-800 text-[11px] font-mono">
                Dept: {profile.department}
              </div>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <div className="flex items-center space-x-2 text-slate-400 text-xs font-mono">
                <Clock className="h-4 w-4 text-emerald-400" />
                <span>LOGIN WINDOW</span>
              </div>
              <p className="text-lg font-bold text-emerald-400 mt-1 font-mono">{profile.typical_login_window}</p>
              <p className="text-xs text-slate-400">Standard business working hours</p>
              <div className="mt-2 text-[11px] text-slate-400 font-mono">
                Peak: 09:00, 10:00, 14:00
              </div>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <div className="flex items-center space-x-2 text-slate-400 text-xs font-mono">
                <Shield className="h-4 w-4 text-purple-400" />
                <span>PRIVILEGE LEVEL</span>
              </div>
              <p className="text-lg font-bold text-purple-300 mt-1 font-mono">
                Tier {profile.allowed_privilege} {profile.allowed_privilege === 3 ? '(Admin/Root)' : profile.allowed_privilege === 2 ? '(Elevated)' : '(Standard User)'}
              </p>
              <p className="text-xs text-slate-400">Authorized capability ceiling</p>
              <div className="mt-2 text-[11px] text-emerald-400 font-mono">
                Zero Escalation Violations
              </div>
            </div>

            <div className="bg-soc-card border border-soc-border rounded-lg p-4">
              <div className="flex items-center space-x-2 text-slate-400 text-xs font-mono">
                <TrendingUp className="h-4 w-4 text-cyan-400" />
                <span>CONSISTENCY SCORE</span>
              </div>
              <p className="text-2xl font-bold text-cyan-400 mt-1 font-mono">{profile.consistency_score}%</p>
              <p className="text-xs text-slate-400">High profile predictability</p>
              <div className="w-full bg-slate-800 h-1.5 rounded-full mt-2 overflow-hidden">
                <div
                  className="bg-cyan-500 h-full rounded-full"
                  style={{ width: `${profile.consistency_score}%` }}
                ></div>
              </div>
            </div>
          </div>

          {/* Charts Row: Application & Resource Frequencies */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Top Applications */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1">
                Authorized Application Affinity Distribution
              </h2>
              <p className="text-xs text-slate-400 mb-4">Historical frequency percentage for {profile.username}</p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={appData} margin={{ top: 10, right: 10, left: -20, bottom: 20 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1F293D" vertical={false} />
                    <XAxis dataKey="name" stroke="#94A3B8" tick={{ fontSize: 10 }} angle={-25} textAnchor="end" />
                    <YAxis stroke="#64748B" unit="%" tick={{ fontSize: 11 }} />
                    <Tooltip
                      contentStyle={{ backgroundColor: '#0D131F', borderColor: '#1F293D', borderRadius: '6px' }}
                      formatter={(val) => [`${val}%`, 'Frequency']}
                    />
                    <Bar dataKey="percentage" radius={[4, 4, 0, 0]}>
                      {appData.map((_, idx) => (
                        <Cell key={`cell-${idx}`} fill={COLORS[idx % COLORS.length]} />
                      ))}
                    </Bar>
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Top Resources */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1">
                Frequent Resource URIs
              </h2>
              <p className="text-xs text-slate-400 mb-4">Baseline artifacts, repositories, or records typically accessed</p>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart data={resourceData} layout="vertical" margin={{ top: 10, right: 20, left: 20, bottom: 10 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#1F293D" horizontal={false} />
                    <XAxis type="number" stroke="#64748B" unit="%" tick={{ fontSize: 10 }} />
                    <YAxis dataKey="name" type="category" stroke="#94A3B8" tick={{ fontSize: 10 }} width={120} />
                    <Tooltip
                      contentStyle={{ backgroundColor: '#0D131F', borderColor: '#1F293D', borderRadius: '6px' }}
                      formatter={(val, _, props) => [`${val}% (${props.payload.fullName})`, 'Access Frequency']}
                    />
                    <Bar dataKey="percentage" fill="#06B6D4" radius={[0, 4, 4, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>

          {/* Canonical Sequence Signatures & Device Fingerprint */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Canonical Sequences */}
            <div className="lg:col-span-2 bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1 flex items-center space-x-2">
                <Layers className="h-4 w-4 text-cyan-400" />
                <span>Canonical Temporal Action Sequences (Learned Sequences)</span>
              </h2>
              <p className="text-xs text-slate-400 mb-4">
                Normal sequential workflows encoded into the temporal sequence model (LSTM).
              </p>

              <div className="space-y-3">
                {profile.common_sequences.map((seq, seqIdx) => (
                  <div
                    key={seqIdx}
                    className="p-3 rounded bg-slate-900/80 border border-soc-border flex items-center space-x-2 overflow-x-auto text-xs font-mono"
                  >
                    <span className="text-slate-500 font-bold shrink-0">Seq #{seqIdx + 1}:</span>
                    {seq.map((step, stepIdx) => (
                      <React.Fragment key={stepIdx}>
                        <span
                          className={`px-2.5 py-1 rounded shrink-0 ${
                            step === 'LOGIN' || step === 'LOGOUT'
                              ? 'bg-blue-950 text-blue-300 border border-blue-800'
                              : 'bg-slate-800 text-cyan-300 border border-slate-700'
                          }`}
                        >
                          {step}
                        </span>
                        {stepIdx < seq.length - 1 && (
                          <ArrowRight className="h-3 w-3 text-slate-600 shrink-0" />
                        )}
                      </React.Fragment>
                    ))}
                  </div>
                ))}
              </div>
            </div>

            {/* Hardware & Network Fingerprint */}
            <div className="bg-soc-card border border-soc-border rounded-lg p-5">
              <h2 className="text-sm font-semibold text-white tracking-wider uppercase font-mono mb-1 flex items-center space-x-2">
                <Laptop className="h-4 w-4 text-cyan-400" />
                <span>Authorized Context</span>
              </h2>
              <p className="text-xs text-slate-400 mb-4">Baseline device and origin bounds</p>

              <div className="space-y-3 text-xs font-mono">
                <div className="p-3 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-500 block text-[10px]">PRIMARY HARDWARE ID</span>
                  <span className="text-slate-200 font-bold">{profile.primary_device}</span>
                </div>
                <div className="p-3 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-500 block text-[10px]">ROUTING ZONE</span>
                  <span className="text-emerald-400 font-bold">{profile.primary_location}</span>
                </div>
                <div className="p-3 rounded bg-slate-900 border border-slate-800">
                  <span className="text-slate-500 block text-[10px]">DATA VOLUME EXPECTATION</span>
                  <span className="text-slate-300">&lt; 35 MB / session</span>
                </div>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  );
};

