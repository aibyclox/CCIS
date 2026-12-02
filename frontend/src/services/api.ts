import axios from 'axios';
import {
  User,
  BehavioralProfile,
  SessionSummary,
  DashboardSummary,
  EvaluationMetrics,
  Scenario
} from '../types';
import {
  MOCK_USERS,
  MOCK_PROFILES,
  MOCK_SESSIONS,
  MOCK_DASHBOARD,
  MOCK_SCENARIOS,
  MOCK_EVALUATION,
  MOCK_ANALYSIS_SCENARIO_1
} from './mockData';
import { simulationEngine } from './simulationEngine';

const API_BASE = import.meta.env.VITE_API_URL || '/api';

const client = axios.create({
  baseURL: API_BASE,
  timeout: 4000,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Helper to determine if an HTTP response contains actual JSON data or an HTML fallback string
function isValidJsonResponse<T>(data: unknown): data is T {
  if (data === null || data === undefined) return false;
  if (typeof data === 'string') {
    const trimmed = data.trim();
    if (trimmed.startsWith('<!doctype') || trimmed.startsWith('<html') || trimmed.startsWith('<')) {
      return false;
    }
  }
  return typeof data === 'object';
}

// In-memory simulation state for standalone demo mode
let simulatedSessions = [...MOCK_SESSIONS];

export const api = {
  // Users
  getUsers: async (): Promise<User[]> => {
    try {
      const res = await client.get('/users');
      if (isValidJsonResponse<User[]>(res.data)) return res.data;
    } catch {
      // Fallback
    }
    return MOCK_USERS;
  },

  getUser: async (id: string): Promise<User> => {
    try {
      const res = await client.get(`/users/${id}`);
      if (isValidJsonResponse<User>(res.data)) return res.data;
    } catch {
      // Fallback
    }
    const found = MOCK_USERS.find((u) => u.id === id);
    return found || MOCK_USERS[0];
  },

  getUserBehavior: async (id: string): Promise<BehavioralProfile> => {
    try {
      const res = await client.get(`/users/${id}/behavior`);
      if (isValidJsonResponse<BehavioralProfile>(res.data)) return res.data;
    } catch {
      // Fallback
    }
    return MOCK_PROFILES[id] || MOCK_PROFILES['USER001'];
  },

  // Sessions
  getSessions: async (userId?: string, status?: string): Promise<SessionSummary[]> => {
    try {
      const res = await client.get('/sessions', { params: { user_id: userId, status } });
      if (isValidJsonResponse<SessionSummary[]>(res.data)) return res.data;
    } catch {
      // Fallback
    }
    let list = [...simulatedSessions];
    if (userId) list = list.filter((s) => s.user_id === userId);
    if (status) list = list.filter((s) => s.status === status);
    return list;
  },

  getSession: async (id: string): Promise<SessionSummary> => {
    try {
      const res = await client.get(`/sessions/${id}`);
      if (isValidJsonResponse<SessionSummary>(res.data)) return res.data;
    } catch {
      // Fallback
    }
    const session = simulatedSessions.find((s) => s.id === id);
    return session || simulatedSessions[0];
  },

  // Dashboard
  getDashboardSummary: async (): Promise<DashboardSummary> => {
    try {
      const res = await client.get('/dashboard/summary');
      if (isValidJsonResponse<DashboardSummary>(res.data) && 'cards' in (res.data as any)) {
        return res.data;
      }
    } catch {
      // Fallback
    }
    return MOCK_DASHBOARD;
  },

  // Analysis & Explanations
  analyzeSession: async (sessionId: string) => {
    try {
      const res = await client.post('/analyze/session', { session_id: sessionId });
      if (isValidJsonResponse(res.data)) return res.data;
    } catch {
      // Fallback
    }
    const sess = simulatedSessions.find((s) => s.id === sessionId);
    return sess?.analysis || MOCK_ANALYSIS_SCENARIO_1;
  },

  getExplanation: async (sessionId: string) => {
    try {
      const res = await client.get(`/explanations/${sessionId}`);
      if (isValidJsonResponse(res.data)) return res.data;
    } catch {
      // Fallback
    }
    return MOCK_ANALYSIS_SCENARIO_1;
  },

  getCounterfactual: async (sessionId: string) => {
    try {
      const res = await client.get(`/counterfactual/${sessionId}`);
      if (isValidJsonResponse(res.data)) return res.data;
    } catch {
      // Fallback
    }
    return MOCK_ANALYSIS_SCENARIO_1.counterfactual_result;
  },

  getAlerts: async () => {
    try {
      const res = await client.get('/alerts');
      if (isValidJsonResponse(res.data)) return res.data;
    } catch {
      // Fallback
    }
    return MOCK_DASHBOARD.recent_alerts;
  },

  // Scenarios & Simulation
  getScenarios: async (): Promise<Scenario[]> => {
    try {
      const res = await client.get('/simulation/scenarios');
      if (isValidJsonResponse<Scenario[]>(res.data)) return res.data;
    } catch {
      // Fallback
    }
    return MOCK_SCENARIOS;
  },

  startSimulation: async (scenarioId: string) => {
    try {
      const res = await client.post('/simulation/start', { scenario_id: scenarioId });
      if (isValidJsonResponse<any>(res.data) && res.data.session_id) {
        return res.data;
      }
    } catch {
      // Fallback to standalone engine
    }
    const started = simulationEngine.start(scenarioId);

    // Register active session into simulatedSessions list
    const newSession: SessionSummary = {
      id: started.session_id,
      user_id: started.user_id,
      username: started.username,
      user_role: started.user_role || 'Software Engineer',
      start_time: new Date().toISOString(),
      authentication_status: started.authentication_status,
      contradiction_score: 0,
      anomaly_score: 0,
      risk_score: 5,
      risk_level: 'LOW',
      hypothesis: 'Session Initiated',
      confidence: 0.95,
      status: 'ACTIVE_TELEMETRY',
      event_count: 0
    };
    simulatedSessions = [newSession, ...simulatedSessions.filter((s) => s.id !== newSession.id)];

    return started;
  },

  stepSimulation: async (sessionId: string) => {
    try {
      const res = await client.post('/simulation/step', { session_id: sessionId });
      if (isValidJsonResponse<any>(res.data) && res.data.emitted_event) {
        return res.data;
      }
    } catch {
      // Fallback to standalone engine
    }
    const stepped = simulationEngine.step(sessionId);

    // Update session summary in memory
    const existing = simulatedSessions.find((s) => s.id === sessionId);
    if (existing && stepped.analysis) {
      existing.contradiction_score = stepped.analysis.contradiction_score;
      existing.risk_score = stepped.analysis.risk_score;
      existing.risk_level = stepped.analysis.risk_level;
      existing.anomaly_score = Math.round(stepped.analysis.contradiction_score * 0.88);
      existing.event_count = stepped.step_index;
      existing.status = stepped.is_complete ? 'COMPLETED_ANALYZED' : 'ACTIVE_STEPPING';
      existing.hypothesis =
        stepped.analysis.risk_score > 60
          ? 'Compromised Authenticated Session'
          : 'Legitimate User Activity';
      existing.confidence = 0.94;
    }

    return stepped;
  },

  runAllSimulation: async (scenarioId: string) => {
    try {
      const res = await client.post('/simulation/run_all', { scenario_id: scenarioId });
      if (isValidJsonResponse<any>(res.data) && res.data.analysis) {
        return res.data;
      }
    } catch {
      // Fallback to standalone engine
    }
    return simulationEngine.runAll(scenarioId);
  },

  resetSimulation: async () => {
    try {
      const res = await client.post('/simulation/reset');
      if (isValidJsonResponse(res.data)) return res.data;
    } catch {
      // Fallback to standalone engine
    }
    simulationEngine.reset();
    simulatedSessions = [...MOCK_SESSIONS];
    return { status: 'SUCCESS', count: simulatedSessions.length };
  },

  // Model Evaluation
  getEvaluationMetrics: async (): Promise<EvaluationMetrics> => {
    try {
      const res = await client.get('/evaluation');
      if (isValidJsonResponse<EvaluationMetrics>(res.data) && 'proposed_model_metrics' in (res.data as any)) {
        return res.data;
      }
    } catch {
      // Fallback
    }
    return MOCK_EVALUATION;
  }
};
