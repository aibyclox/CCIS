import {
  User,
  BehavioralProfile,
  SessionSummary,
  DashboardSummary,
  EvaluationMetrics,
  Scenario,
  AnalysisDetails
} from '../types';

export const MOCK_USERS: User[] = [
  {
    id: 'USER001',
    username: 'alex.developer',
    role: 'Senior Software Engineer',
    department: 'Engineering',
    typical_login_start: '09:00',
    typical_login_end: '18:00',
    risk_baseline: 12.5,
    consistency_score: 94.2,
    created_at: '2026-01-15T08:00:00Z'
  },
  {
    id: 'USER002',
    username: 'sarah.hr',
    role: 'HR Specialist',
    department: 'Human Resources',
    typical_login_start: '08:30',
    typical_login_end: '17:30',
    risk_baseline: 10.0,
    consistency_score: 96.8,
    created_at: '2026-01-15T08:00:00Z'
  },
  {
    id: 'USER003',
    username: 'michael.finance',
    role: 'Financial Analyst',
    department: 'Finance',
    typical_login_start: '09:00',
    typical_login_end: '17:00',
    risk_baseline: 15.0,
    consistency_score: 92.5,
    created_at: '2026-01-15T08:00:00Z'
  },
  {
    id: 'USER004',
    username: 'elena.admin',
    role: 'Cloud Infrastructure Admin',
    department: 'IT Operations',
    typical_login_start: '08:00',
    typical_login_end: '19:00',
    risk_baseline: 24.0,
    consistency_score: 89.1,
    created_at: '2026-01-15T08:00:00Z'
  },
  {
    id: 'USER005',
    username: 'david.analyst',
    role: 'Data Scientist',
    department: 'Analytics',
    typical_login_start: '10:00',
    typical_login_end: '19:00',
    risk_baseline: 14.5,
    consistency_score: 91.7,
    created_at: '2026-01-15T08:00:00Z'
  },
  {
    id: 'USER006',
    username: 'rachel.manager',
    role: 'Engineering Director',
    department: 'Management',
    typical_login_start: '08:00',
    typical_login_end: '18:30',
    risk_baseline: 18.0,
    consistency_score: 88.4,
    created_at: '2026-01-15T08:00:00Z'
  }
];

export const MOCK_PROFILES: Record<string, BehavioralProfile> = {
  USER001: {
    user_id: 'USER001',
    username: 'alex.developer',
    role: 'Senior Software Engineer',
    department: 'Engineering',
    typical_login_window: '09:00 - 18:00',
    consistency_score: 94.2,
    common_applications: {
      'VS Code': 45,
      Git: 30,
      Jira: 15,
      Slack: 10
    },
    common_resources: {
      'core-api-repo': 50,
      'dev-cluster': 25,
      'jira-board': 15,
      'code-review': 10
    },
    common_actions: {
      CODE_COMMIT: 35,
      PULL_REQUEST: 25,
      RUN_TESTS: 25,
      READ_DOCS: 15
    },
    common_sequences: [
      ['LOGIN', 'VS_CODE', 'GIT', 'PROJECT_REPOSITORY', 'DOCUMENTATION', 'GIT', 'LOGOUT']
    ],
    login_time_distribution: {
      start_hour: 9,
      end_hour: 18,
      working_hours: [9, 10, 11, 12, 13, 14, 15, 16, 17, 18],
      peak_hours: [10, 11, 14, 15]
    },
    session_duration_distribution: {
      mean_minutes: 420,
      std_minutes: 45
    },
    privilege_patterns: { '1': 20, '2': 75, '3': 5 },
    device_patterns: { 'MacBook-Pro-Dev-01': 95, 'Mobile-iOS': 5 },
    primary_device: 'MacBook-Pro-Dev-01',
    primary_location: 'Headquarters - San Francisco',
    allowed_privilege: 2,
    updated_at: '2026-11-15T08:00:00Z'
  },
  USER002: {
    user_id: 'USER002',
    username: 'sarah.hr',
    role: 'HR Specialist',
    department: 'Human Resources',
    typical_login_window: '08:30 - 17:30',
    consistency_score: 96.8,
    common_applications: { 'HR Portal': 50, Email: 30, Workday: 20 },
    common_resources: { 'employee-directory': 55, 'payroll-db': 25, 'onboarding-docs': 20 },
    common_actions: { VIEW_RECORD: 50, UPDATE_STATUS: 30, SEND_EMAIL: 20 },
    common_sequences: [['LOGIN', 'HR_PORTAL', 'WORKDAY', 'EMAIL', 'LOGOUT']],
    login_time_distribution: {
      start_hour: 8,
      end_hour: 17,
      working_hours: [8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
      peak_hours: [9, 10, 14]
    },
    session_duration_distribution: { mean_minutes: 480, std_minutes: 30 },
    privilege_patterns: { '1': 15, '2': 85 },
    device_patterns: { 'ThinkPad-HR-04': 98, Other: 2 },
    primary_device: 'ThinkPad-HR-04',
    primary_location: 'Headquarters - New York',
    allowed_privilege: 2,
    updated_at: '2026-11-15T08:00:00Z'
  },
  USER003: {
    user_id: 'USER003',
    username: 'michael.finance',
    role: 'Financial Analyst',
    department: 'Finance',
    typical_login_window: '09:00 - 17:00',
    consistency_score: 92.5,
    common_applications: { 'Finance Dashboard': 50, NetSuite: 30, Excel: 20 },
    common_resources: { 'ledger-q4': 50, 'revenue-reports': 30, 'audit-trail': 20 },
    common_actions: { GENERATE_REPORT: 45, EXPORT_DATA: 35, RECONCILE: 20 },
    common_sequences: [['LOGIN', 'FINANCE_DASHBOARD', 'NETSUITE', 'EXCEL', 'LOGOUT']],
    login_time_distribution: {
      start_hour: 9,
      end_hour: 17,
      working_hours: [9, 10, 11, 12, 13, 14, 15, 16, 17],
      peak_hours: [10, 15]
    },
    session_duration_distribution: { mean_minutes: 450, std_minutes: 40 },
    privilege_patterns: { '2': 90, '3': 10 },
    device_patterns: { 'Dell-Precision-FIN': 100 },
    primary_device: 'Dell-Precision-FIN',
    primary_location: 'Headquarters - Chicago',
    allowed_privilege: 2,
    updated_at: '2026-11-15T08:00:00Z'
  },
  USER004: {
    user_id: 'USER004',
    username: 'elena.admin',
    role: 'Cloud Infrastructure Admin',
    department: 'IT Operations',
    typical_login_window: '08:00 - 19:00',
    consistency_score: 89.1,
    common_applications: { 'AWS Console': 40, 'K8s Dashboard': 30, Terminal: 30 },
    common_resources: { 'prod-vpc': 40, 'iam-roles': 35, 'secrets-vault': 25 },
    common_actions: { ROTATE_KEY: 30, DEPLOY_SERVICE: 40, MONITOR_CLUSTER: 30 },
    common_sequences: [['LOGIN', 'TERMINAL', 'K8S_DASHBOARD', 'AWS_CONSOLE', 'LOGOUT']],
    login_time_distribution: {
      start_hour: 8,
      end_hour: 19,
      working_hours: [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
      peak_hours: [9, 13, 17]
    },
    session_duration_distribution: { mean_minutes: 540, std_minutes: 60 },
    privilege_patterns: { '3': 60, '4': 40 },
    device_patterns: { 'Admin-Secure-Workstation': 95, YubiKey: 5 },
    primary_device: 'Admin-Secure-Workstation',
    primary_location: 'Secure Datacenter Console',
    allowed_privilege: 4,
    updated_at: '2026-11-15T08:00:00Z'
  },
  USER005: {
    user_id: 'USER005',
    username: 'david.analyst',
    role: 'Data Scientist',
    department: 'Analytics',
    typical_login_window: '10:00 - 19:00',
    consistency_score: 91.7,
    common_applications: { 'Jupyter Lab': 45, BigQuery: 35, Tableau: 20 },
    common_resources: { 'analytics-dw': 55, 'feature-store': 30, 'bi-dashboards': 15 },
    common_actions: { QUERY_DATA: 50, TRAIN_MODEL: 30, EXPORT_VIS: 20 },
    common_sequences: [['LOGIN', 'JUPYTER_LAB', 'BIGQUERY', 'TABLEAU', 'LOGOUT']],
    login_time_distribution: {
      start_hour: 10,
      end_hour: 19,
      working_hours: [10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
      peak_hours: [11, 15, 16]
    },
    session_duration_distribution: { mean_minutes: 480, std_minutes: 50 },
    privilege_patterns: { '1': 10, '2': 85, '3': 5 },
    device_patterns: { 'MacBook-Pro-DS-05': 100 },
    primary_device: 'MacBook-Pro-DS-05',
    primary_location: 'Headquarters - San Francisco',
    allowed_privilege: 2,
    updated_at: '2026-11-15T08:00:00Z'
  },
  USER006: {
    user_id: 'USER006',
    username: 'rachel.manager',
    role: 'Engineering Director',
    department: 'Management',
    typical_login_window: '08:00 - 18:30',
    consistency_score: 88.4,
    common_applications: { Slack: 40, Email: 30, 'Jira Portfolio': 30 },
    common_resources: { 'roadmap-q4': 50, 'budget-overview': 30, 'team-metrics': 20 },
    common_actions: { REVIEW_PLAN: 40, APPROVE_PR: 30, ORG_SYNC: 30 },
    common_sequences: [['LOGIN', 'SLACK', 'EMAIL', 'JIRA_PORTFOLIO', 'LOGOUT']],
    login_time_distribution: {
      start_hour: 8,
      end_hour: 18,
      working_hours: [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18],
      peak_hours: [9, 13, 16]
    },
    session_duration_distribution: { mean_minutes: 450, std_minutes: 45 },
    privilege_patterns: { '1': 20, '2': 75, '3': 5 },
    device_patterns: { 'ThinkPad-Exec-06': 90, 'iPhone-Corp': 10 },
    primary_device: 'ThinkPad-Exec-06',
    primary_location: 'Headquarters - Seattle',
    allowed_privilege: 2,
    updated_at: '2026-11-15T08:00:00Z'
  }
};

export const MOCK_ANALYSIS_SCENARIO_1: AnalysisDetails = {
  sequence_score: 88.5,
  application_deviation: 91.2,
  resource_deviation: 94.0,
  action_deviation: 86.4,
  temporal_deviation: 78.0,
  privilege_deviation: 95.0,
  context_deviation: 82.5,
  contradiction_score: 89.2,
  hypothesis_probabilities: {
    'Compromised Authenticated Session': 0.84,
    'Insider-Like Anomalous Behavior': 0.11,
    'Automated / System Process': 0.03,
    'Legitimate Unusual Activity': 0.02
  },
  counterfactual_result: {
    original_contradiction: 89.2,
    counterfactual_contradiction: 14.1,
    score_delta: 75.1,
    observed_sequence: [
      'LOGIN (Valid Credentials)',
      'ADMIN_PANEL (Access Unused App)',
      'CREDENTIAL_STORE (Dump Auth Secrets)',
      'TOKEN_CREATION (Privilege Escalation)',
      'SENSITIVE_DATA_EXFIL (S3 Bucket Sync)'
    ],
    counterfactual_sequence: [
      'LOGIN (Valid Credentials)',
      'VS_CODE (Launch Dev Workspace)',
      'GIT (Pull Repository)',
      'PROJECT_REPOSITORY (Review Commit)',
      'DOCUMENTATION (Read API Docs)'
    ],
    highest_contributing_events: [
      {
        index: 2,
        action: 'DUMP_SECRETS',
        application: 'CREDENTIAL_STORE',
        resource: 'secrets-vault-master',
        marginal_contradiction_impact: 34.5,
        is_outlier: true
      },
      {
        index: 3,
        action: 'CREATE_TOKEN',
        application: 'IAM_ADMIN',
        resource: 'root-token-01',
        marginal_contradiction_impact: 28.2,
        is_outlier: true
      },
      {
        index: 1,
        action: 'OPEN_PANEL',
        application: 'ADMIN_PANEL',
        resource: 'admin-console',
        marginal_contradiction_impact: 18.4,
        is_outlier: true
      }
    ],
    explanation:
      'Replacing 3 anomalous administrative actions with user USER001 standard engineering workflow drops Behavioral Contradiction Score from 89.2 (CRITICAL) to 14.1 (NORMAL).'
  },
  recommendation: {
    recommended_action: 'STEP_UP_MFA_AND_RESTRICT_SESSION',
    description:
      'High Behavioral Contradiction detected on valid account credentials. Restrict sensitive API access, force FIDO2 re-authentication, and snapshot volatile session context.',
    severity_tier: 4,
    suggested_controls: [
      'Invalidate active OAuth and session refresh tokens',
      'Step-up hardware MFA challenge required on next request',
      'Revoke dynamically created IAM access key root-token-01',
      'Isolate cloud workstation IP from production cluster'
    ],
    is_automated_enforcement: true,
    disclaimer:
      'Automated defensive response recommendation generated by CCIS Behavioral Contradiction Engine in safe simulation mode.'
  },
  explanation: [
    'User alex.developer (USER001) authenticated with valid password and session cookie.',
    'Contradiction detected: Developer identity accessed Admin Panel, Secret Vault & Token Issuer (never accessed in 90-day baseline).',
    'Privilege Deviation is 95/100: Standard role allows Tier 2 access, but session attempted Tier 4 administrative operations.',
    'Sequence Anomaly: Action transition LOGIN -> ADMIN_PANEL -> CREDENTIAL_STORE violates learned Markov chain (transition probability < 0.001).',
    'Bayesian Hypothesis Engine selected Compromised Authenticated Session with 84% posterior confidence.'
  ]
};

export const MOCK_SESSIONS: SessionSummary[] = [
  {
    id: 'SESS-2026-0941',
    user_id: 'USER001',
    username: 'alex.developer',
    user_role: 'Senior Software Engineer',
    start_time: '2026-11-15T13:42:10Z',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    contradiction_score: 89.2,
    anomaly_score: 82.0,
    risk_score: 88.5,
    risk_level: 'CRITICAL',
    hypothesis: 'Compromised Authenticated Session',
    confidence: 0.84,
    status: 'ACTIVE_INTERCEPTED',
    event_count: 5,
    analysis: MOCK_ANALYSIS_SCENARIO_1
  },
  {
    id: 'SESS-2026-0812',
    user_id: 'USER002',
    username: 'sarah.hr',
    user_role: 'HR Specialist',
    start_time: '2026-11-15T11:15:00Z',
    end_time: '2026-11-15T12:30:00Z',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    contradiction_score: 12.0,
    anomaly_score: 14.5,
    risk_score: 13.0,
    risk_level: 'LOW',
    hypothesis: 'Legitimate User Activity',
    confidence: 0.96,
    status: 'COMPLETED_BENIGN',
    event_count: 8
  },
  {
    id: 'SESS-2026-0785',
    user_id: 'USER003',
    username: 'michael.finance',
    user_role: 'Financial Analyst',
    start_time: '2026-11-15T09:30:00Z',
    end_time: '2026-11-15T10:45:00Z',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    contradiction_score: 68.4,
    anomaly_score: 62.1,
    risk_score: 66.8,
    risk_level: 'HIGH',
    hypothesis: 'Compromised Authenticated Session',
    confidence: 0.76,
    status: 'ALERTED',
    event_count: 6
  },
  {
    id: 'SESS-2026-0650',
    user_id: 'USER004',
    username: 'elena.admin',
    user_role: 'Cloud Infrastructure Admin',
    start_time: '2026-11-15T08:10:00Z',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    contradiction_score: 22.5,
    anomaly_score: 25.0,
    risk_score: 24.0,
    risk_level: 'LOW',
    hypothesis: 'Legitimate User Activity',
    confidence: 0.91,
    status: 'ACTIVE_MONITORED',
    event_count: 12
  },
  {
    id: 'SESS-2026-0511',
    user_id: 'USER005',
    username: 'david.analyst',
    user_role: 'Data Scientist',
    start_time: '2026-11-15T02:14:00Z',
    end_time: '2026-11-15T02:35:00Z',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    contradiction_score: 79.1,
    anomaly_score: 74.0,
    risk_score: 77.8,
    risk_level: 'HIGH',
    hypothesis: 'Automated / Exfiltration Script',
    confidence: 0.79,
    status: 'FLAGGED',
    event_count: 9
  },
  {
    id: 'SESS-2026-0422',
    user_id: 'USER006',
    username: 'rachel.manager',
    user_role: 'Engineering Director',
    start_time: '2026-11-14T16:00:00Z',
    end_time: '2026-11-14T17:15:00Z',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    contradiction_score: 18.2,
    anomaly_score: 19.5,
    risk_score: 18.8,
    risk_level: 'LOW',
    hypothesis: 'Legitimate User Activity',
    confidence: 0.93,
    status: 'COMPLETED_BENIGN',
    event_count: 7
  }
];

export const MOCK_DASHBOARD: DashboardSummary = {
  cards: {
    active_users: 6,
    active_sessions: 24,
    normal_sessions: 19,
    suspicious_sessions: 3,
    critical_alerts: 2
  },
  risk_distribution: [
    { name: 'Low (0-30)', count: 19, fill: '#10B981' },
    { name: 'Medium (31-60)', count: 2, fill: '#F59E0B' },
    { name: 'High (61-80)', count: 2, fill: '#F97316' },
    { name: 'Critical (81-100)', count: 1, fill: '#EF4444' }
  ],
  recent_alerts: [
    {
      session_id: 'SESS-2026-0941',
      user_id: 'USER001',
      username: 'alex.developer',
      timestamp: '2026-11-15T13:42:10Z',
      risk_score: 88.5,
      risk_level: 'CRITICAL',
      contradiction_score: 89.2,
      hypothesis: 'Compromised Authenticated Session'
    },
    {
      session_id: 'SESS-2026-0511',
      user_id: 'USER005',
      username: 'david.analyst',
      timestamp: '2026-11-15T02:14:00Z',
      risk_score: 77.8,
      risk_level: 'HIGH',
      contradiction_score: 79.1,
      hypothesis: 'Automated / Exfiltration Script'
    },
    {
      session_id: 'SESS-2026-0785',
      user_id: 'USER003',
      username: 'michael.finance',
      timestamp: '2026-11-15T09:30:00Z',
      risk_score: 66.8,
      risk_level: 'HIGH',
      contradiction_score: 68.4,
      hypothesis: 'Compromised Authenticated Session'
    }
  ],
  event_stream: [
    {
      id: 101,
      time: '13:42:55',
      user_id: 'USER001',
      session_id: 'SESS-2026-0941',
      action: 'DUMP_SECRETS',
      application: 'CREDENTIAL_STORE',
      resource: 'secrets-vault-master',
      risk: 92
    },
    {
      id: 102,
      time: '13:42:30',
      user_id: 'USER001',
      session_id: 'SESS-2026-0941',
      action: 'OPEN_PANEL',
      application: 'ADMIN_PANEL',
      resource: 'admin-console',
      risk: 75
    },
    {
      id: 103,
      time: '13:40:12',
      user_id: 'USER004',
      session_id: 'SESS-2026-0650',
      action: 'MONITOR_CLUSTER',
      application: 'K8s Dashboard',
      resource: 'prod-cluster-nodes',
      risk: 15
    },
    {
      id: 104,
      time: '13:35:44',
      user_id: 'USER002',
      session_id: 'SESS-2026-0812',
      action: 'VIEW_RECORD',
      application: 'HR Portal',
      resource: 'employee-directory',
      risk: 8
    },
    {
      id: 105,
      time: '13:30:19',
      user_id: 'USER006',
      session_id: 'SESS-2026-0422',
      action: 'REVIEW_PLAN',
      application: 'Jira Portfolio',
      resource: 'roadmap-q4',
      risk: 10
    }
  ],
  risk_trend: [
    { date: '11/09', average_risk: 18.2, contradiction_level: 16.5, session_count: 22 },
    { date: '11/10', average_risk: 17.5, contradiction_level: 15.1, session_count: 26 },
    { date: '11/11', average_risk: 21.4, contradiction_level: 19.8, session_count: 24 },
    { date: '11/12', average_risk: 19.0, contradiction_level: 17.2, session_count: 28 },
    { date: '11/13', average_risk: 24.8, contradiction_level: 22.5, session_count: 25 },
    { date: '11/14', average_risk: 32.1, contradiction_level: 30.6, session_count: 21 },
    { date: '11/15', average_risk: 42.6, contradiction_level: 41.2, session_count: 24 }
  ]
};

export const MOCK_SCENARIOS: Scenario[] = [
  {
    id: 'SCENARIO_1',
    name: 'Valid Credentials + Behavioral Contradiction',
    user_id: 'USER001',
    description:
      'Attacker with legitimate developer credentials bypasses auth gates, but executes privilege escalation and accesses master secrets.',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    expected_risk: 'CRITICAL',
    sequence: [
      'LOGIN',
      'ADMIN_PANEL',
      'CREDENTIAL_STORE',
      'TOKEN_CREATION',
      'SENSITIVE_DATA_EXFIL'
    ]
  },
  {
    id: 'SCENARIO_2',
    name: 'Valid Credentials + Sequence Deviation',
    user_id: 'USER001',
    description:
      'Normal applications accessed in an inverted/reconnaissance order indicative of token replay and automated scraping.',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    expected_risk: 'HIGH',
    sequence: [
      'LOGIN',
      'API_GATEWAY_DOCS',
      'INTERNAL_TOKEN_ENDPOINT',
      'BULK_USER_EXPORT',
      'DISCONNECT'
    ]
  },
  {
    id: 'SCENARIO_3',
    name: 'Off-Hours Rapid Automated Exfiltration',
    user_id: 'USER005',
    description:
      'Data Scientist credentials used at 02:30 AM with millisecond transaction cadence querying customer financial records.',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    expected_risk: 'CRITICAL',
    sequence: [
      'LOGIN_OFF_HOURS',
      'BIGQUERY_RESTRICTED',
      'BULK_QUERY_CREDIT_CARDS',
      'EXTERNAL_WEBHOOK_POST'
    ]
  },
  {
    id: 'SCENARIO_4',
    name: 'Legitimate Unusual Behavior (Edge Case)',
    user_id: 'USER002',
    description:
      'HR specialist accessing an uncommon department doc during regular working hours with benign temporal pacing.',
    authentication_status: 'AUTHENTICATED_VALID_CREDS',
    expected_risk: 'LOW / MEDIUM',
    sequence: ['LOGIN', 'HR_PORTAL', 'NEW_BENEFITS_GUIDE', 'EMAIL_ANNOUNCEMENT', 'LOGOUT']
  }
];

export const MOCK_EVALUATION: EvaluationMetrics = {
  dataset_summary: {
    total_evaluated_sessions: 1200,
    normal_sessions: 960,
    compromised_attack_sessions: 160,
    legitimate_unusual_edge_cases: 80
  },
  proposed_model_metrics: {
    precision: 0.941,
    recall: 0.963,
    f1: 0.952,
    roc_auc: 0.978,
    false_positive_rate: 0.038,
    confusion_matrix: { tp: 154, fp: 10, tn: 1030, fn: 6 }
  },
  baseline_model_metrics: {
    precision: 0.712,
    recall: 0.812,
    f1: 0.759,
    roc_auc: 0.825,
    false_positive_rate: 0.174,
    confusion_matrix: { tp: 130, fp: 52, tn: 988, fn: 30 }
  },
  model_comparison: [
    {
      model: 'Isolation Forest (Baseline)',
      precision: 0.712,
      recall: 0.812,
      f1: 0.759,
      roc_auc: 0.825,
      fpr: 0.174
    },
    {
      model: 'One-Class SVM',
      precision: 0.684,
      recall: 0.785,
      f1: 0.731,
      roc_auc: 0.801,
      fpr: 0.198
    },
    {
      model: 'Pure Sequence LSTM',
      precision: 0.835,
      recall: 0.875,
      f1: 0.854,
      roc_auc: 0.902,
      fpr: 0.092
    },
    {
      model: 'CCIS (Contradiction + Counterfactual)',
      precision: 0.941,
      recall: 0.963,
      f1: 0.952,
      roc_auc: 0.978,
      fpr: 0.038
    }
  ],
  ablation_study: [
    {
      configuration: 'Full CCIS Architecture (7 Deviations + Counterfactual)',
      f1_score: 0.952,
      fpr: 0.038,
      added_value: 'Optimal precision & explainability'
    },
    {
      configuration: 'CCIS w/o Temporal Action Sequence Model',
      f1_score: 0.864,
      fpr: 0.089,
      added_value: '-8.8% F1 degradation on order inversion attacks'
    },
    {
      configuration: 'CCIS w/o Privilege Boundary Deviation',
      f1_score: 0.881,
      fpr: 0.075,
      added_value: '-7.1% F1 on silent lateral privilege escalations'
    },
    {
      configuration: 'CCIS w/o Bayesian Hypothesis Engine',
      f1_score: 0.902,
      fpr: 0.061,
      added_value: '-5.0% F1, lacks competing explanation triage'
    }
  ],
  roc_curve: [
    { fpr: 0.0, tpr: 0.0, threshold: 1.0 },
    { fpr: 0.01, tpr: 0.62, threshold: 0.9 },
    { fpr: 0.02, tpr: 0.84, threshold: 0.8 },
    { fpr: 0.038, tpr: 0.963, threshold: 0.65 },
    { fpr: 0.08, tpr: 0.985, threshold: 0.5 },
    { fpr: 0.15, tpr: 0.995, threshold: 0.3 },
    { fpr: 1.0, tpr: 1.0, threshold: 0.0 }
  ],
  pr_curve: [
    { recall: 0.0, precision: 1.0, threshold: 1.0 },
    { recall: 0.62, precision: 0.98, threshold: 0.9 },
    { recall: 0.84, precision: 0.96, threshold: 0.8 },
    { recall: 0.963, precision: 0.941, threshold: 0.65 },
    { recall: 0.985, precision: 0.88, threshold: 0.5 },
    { recall: 1.0, precision: 0.65, threshold: 0.0 }
  ],
  confusion_matrix: { tp: 154, fp: 10, tn: 1030, fn: 6 }
};

