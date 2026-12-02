export interface User {
  id: string;
  username: string;
  role: string;
  department: string;
  typical_login_start: string;
  typical_login_end: string;
  risk_baseline: number;
  consistency_score: number;
  created_at: string;
}

export interface BehavioralProfile {
  user_id: string;
  username: string;
  role: string;
  department: string;
  typical_login_window: string;
  consistency_score: number;
  common_applications: Record<string, number>;
  common_resources: Record<string, number>;
  common_actions: Record<string, number>;
  common_sequences: string[][];
  login_time_distribution: {
    start_hour?: number;
    end_hour?: number;
    working_hours?: number[];
    peak_hours?: number[];
  };
  session_duration_distribution: {
    mean_minutes?: number;
    std_minutes?: number;
  };
  privilege_patterns: Record<string, number>;
  device_patterns: Record<string, number>;
  primary_device: string;
  primary_location: string;
  allowed_privilege: number;
  updated_at: string;
}

export interface SessionEvent {
  id: number;
  timestamp: string;
  action: string;
  application: string;
  resource: string;
  device: string;
  location_category: string;
  privilege_level: number;
  data_volume: number;
  event_risk: number;
}

export interface AnalysisDetails {
  sequence_score: number;
  application_deviation: number;
  resource_deviation: number;
  action_deviation: number;
  temporal_deviation: number;
  privilege_deviation: number;
  context_deviation: number;
  contradiction_score: number;
  hypothesis_probabilities: Record<string, number>;
  counterfactual_result: {
    original_contradiction: number;
    counterfactual_contradiction: number;
    score_delta: number;
    observed_sequence: string[];
    counterfactual_sequence: string[];
    highest_contributing_events: Array<{
      index: number;
      action: string;
      application: string;
      resource: string;
      marginal_contradiction_impact: number;
      is_outlier: boolean;
    }>;
    explanation: string;
  };
  recommendation: {
    recommended_action: string;
    description: string;
    severity_tier: number;
    suggested_controls: string[];
    is_automated_enforcement: boolean;
    disclaimer: string;
  };
  explanation: string[];
}

export interface SessionSummary {
  id: string;
  user_id: string;
  username: string;
  user_role: string;
  start_time: string;
  end_time?: string;
  authentication_status: string;
  contradiction_score: number;
  anomaly_score: number;
  risk_score: number;
  risk_level: string;
  hypothesis: string;
  confidence: number;
  status: string;
  event_count?: number;
  events?: SessionEvent[];
  analysis?: AnalysisDetails;
}

export interface DashboardSummary {
  cards: {
    active_users: number;
    active_sessions: number;
    normal_sessions: number;
    suspicious_sessions: number;
    critical_alerts: number;
  };
  risk_distribution: Array<{ name: string; count: number; fill: string }>;
  recent_alerts: Array<{
    session_id: string;
    user_id: string;
    username: string;
    timestamp: string;
    risk_score: number;
    risk_level: string;
    contradiction_score: number;
    hypothesis: string;
  }>;
  event_stream: Array<{
    id: number;
    time: string;
    user_id: string;
    session_id: string;
    action: string;
    application: string;
    resource: string;
    risk: number;
  }>;
  risk_trend: Array<{
    date: string;
    average_risk: number;
    contradiction_level: number;
    session_count: number;
  }>;
}

export interface EvaluationMetrics {
  dataset_summary: {
    total_evaluated_sessions: number;
    normal_sessions: number;
    compromised_attack_sessions: number;
    legitimate_unusual_edge_cases: number;
  };
  proposed_model_metrics: {
    precision: number;
    recall: number;
    f1: number;
    roc_auc: number;
    false_positive_rate: number;
    confusion_matrix: { tp: number; fp: number; tn: number; fn: number };
  };
  baseline_model_metrics: {
    precision: number;
    recall: number;
    f1: number;
    roc_auc: number;
    false_positive_rate: number;
    confusion_matrix: { tp: number; fp: number; tn: number; fn: number };
  };
  model_comparison: Array<{
    model: string;
    precision: number;
    recall: number;
    f1: number;
    roc_auc: number;
    fpr: number;
  }>;
  ablation_study: Array<{
    configuration: string;
    f1_score: number;
    fpr: number;
    added_value: string;
  }>;
  roc_curve: Array<{ fpr: number; tpr: number; threshold: number }>;
  pr_curve: Array<{ recall: number; precision: number; threshold: number }>;
  confusion_matrix: { tp: number; fp: number; tn: number; fn: number };
}

export interface Scenario {
  id: string;
  name: string;
  user_id: string;
  description: string;
  authentication_status: string;
  expected_risk: string;
  sequence: string[];
}

