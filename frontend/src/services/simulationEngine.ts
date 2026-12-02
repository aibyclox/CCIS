import { SessionEvent, AnalysisDetails, SessionSummary } from '../types';
import { MOCK_USERS } from './mockData';

export interface StepSimulationResponse {
  session_id: string;
  step_index: number;
  total_steps: number;
  is_complete: boolean;
  emitted_event?: SessionEvent;
  analysis?: any;
  message?: string;
}

export interface ScenarioDefinition {
  id: string;
  name: string;
  user_id: string;
  username: string;
  user_role: string;
  description: string;
  authentication_status: string;
  expected_risk: string;
  events: Omit<SessionEvent, 'id'>[];
  stepAnalyses: any[];
}

export const SIMULATION_SCENARIOS: Record<string, ScenarioDefinition> = {
  scenario_1: {
    id: 'scenario_1',
    name: 'Normal Software Engineer Session',
    user_id: 'USER001',
    username: 'alex.dev',
    user_role: 'Software Engineer',
    description:
      'Legitimate daily developer workflow accessing code editor, git, repositories, and documentation during standard working hours (09:00 - 18:00).',
    authentication_status: 'AUTHENTICATION_SUCCESSFUL (MFA_VERIFIED)',
    expected_risk: 'LOW (SCORE: 5)',
    events: [
      {
        timestamp: new Date(Date.now() - 50000).toISOString(),
        action: 'LOGIN',
        application: 'VS_CODE',
        resource: 'auth://corp/sso-token',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'OFFICE_INTERNAL',
        privilege_level: 1,
        data_volume: 0.05,
        event_risk: 2.0
      },
      {
        timestamp: new Date(Date.now() - 40000).toISOString(),
        action: 'READ_CODE',
        application: 'VS_CODE',
        resource: 'src/core/auth.py',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'OFFICE_INTERNAL',
        privilege_level: 1,
        data_volume: 1.2,
        event_risk: 4.2
      },
      {
        timestamp: new Date(Date.now() - 30000).toISOString(),
        action: 'COMMIT_CODE',
        application: 'GIT',
        resource: 'git://repo/main',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'OFFICE_INTERNAL',
        privilege_level: 1,
        data_volume: 3.5,
        event_risk: 5.1
      },
      {
        timestamp: new Date(Date.now() - 20000).toISOString(),
        action: 'ACCESS_RESOURCE',
        application: 'PROJECT_REPOSITORY',
        resource: 'src/api/routes.py',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'OFFICE_INTERNAL',
        privilege_level: 1,
        data_volume: 2.8,
        event_risk: 4.8
      },
      {
        timestamp: new Date(Date.now() - 10000).toISOString(),
        action: 'REVIEW_DOC',
        application: 'DOCUMENTATION',
        resource: 'docs/architecture.md',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'OFFICE_INTERNAL',
        privilege_level: 1,
        data_volume: 0.8,
        event_risk: 3.5
      },
      {
        timestamp: new Date().toISOString(),
        action: 'LOGOUT',
        application: 'VS_CODE',
        resource: 'auth://session/close',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'OFFICE_INTERNAL',
        privilege_level: 1,
        data_volume: 0.01,
        event_risk: 1.0
      }
    ],
    stepAnalyses: [
      {
        risk_score: 5,
        risk_level: 'LOW',
        contradiction_score: 2,
        deviations: { app: 2, resource: 1, action: 2, sequence: 1, temporal: 0, privilege: 0, context: 0 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 98,
          'Compromised Authenticated Session': 1,
          'Insider-like Anomalous': 1,
          'Automated/System Process': 0
        },
        counterfactual: {
          original_contradiction: 2,
          counterfactual_contradiction: 1,
          score_delta: 1,
          explanation: 'Telemetry perfectly matches learned developer canonical Markov chain (LOGIN -> VS_CODE -> GIT).'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_CONTINUE_MONITORING',
          description: 'Telemetry conforms with established developer archetype. No defensive escalation required.',
          suggested_controls: ['Retain standard audit trail', 'Continuous background behavioral validation']
        }
      },
      {
        risk_score: 6,
        risk_level: 'LOW',
        contradiction_score: 3,
        deviations: { app: 3, resource: 2, action: 3, sequence: 2, temporal: 1, privilege: 0, context: 0 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 98,
          'Compromised Authenticated Session': 1,
          'Insider-like Anomalous': 1,
          'Automated/System Process': 0
        },
        counterfactual: {
          original_contradiction: 3,
          counterfactual_contradiction: 1,
          score_delta: 2,
          explanation: 'Source code inspection in VS Code conforms with 90-day established engineer DNA.'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_CONTINUE_MONITORING',
          description: 'Telemetry conforms with established developer archetype. No defensive escalation required.',
          suggested_controls: ['Retain standard audit trail', 'Continuous background behavioral validation']
        }
      },
      {
        risk_score: 7,
        risk_level: 'LOW',
        contradiction_score: 3,
        deviations: { app: 3, resource: 3, action: 2, sequence: 2, temporal: 1, privilege: 0, context: 0 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 98,
          'Compromised Authenticated Session': 1,
          'Insider-like Anomalous': 1,
          'Automated/System Process': 0
        },
        counterfactual: {
          original_contradiction: 3,
          counterfactual_contradiction: 2,
          score_delta: 1,
          explanation: 'Git commit activity from DEV-LAPTOP-MAC01 during core hours matches canonical workflow.'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_CONTINUE_MONITORING',
          description: 'Telemetry conforms with established developer archetype. No defensive escalation required.',
          suggested_controls: ['Retain standard audit trail', 'Continuous background behavioral validation']
        }
      },
      {
        risk_score: 7,
        risk_level: 'LOW',
        contradiction_score: 4,
        deviations: { app: 4, resource: 4, action: 3, sequence: 2, temporal: 1, privilege: 0, context: 1 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 97,
          'Compromised Authenticated Session': 1,
          'Insider-like Anomalous': 2,
          'Automated/System Process': 0
        },
        counterfactual: {
          original_contradiction: 4,
          counterfactual_contradiction: 2,
          score_delta: 2,
          explanation: 'Project repository file reading conforms with routine sprint development tasks.'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_CONTINUE_MONITORING',
          description: 'Telemetry conforms with established developer archetype. No defensive escalation required.',
          suggested_controls: ['Retain standard audit trail', 'Continuous background behavioral validation']
        }
      },
      {
        risk_score: 6,
        risk_level: 'LOW',
        contradiction_score: 3,
        deviations: { app: 3, resource: 3, action: 2, sequence: 2, temporal: 1, privilege: 0, context: 0 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 98,
          'Compromised Authenticated Session': 1,
          'Insider-like Anomalous': 1,
          'Automated/System Process': 0
        },
        counterfactual: {
          original_contradiction: 3,
          counterfactual_contradiction: 2,
          score_delta: 1,
          explanation: 'Documentation review matches expected wrap-up sequence for USER001.'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_CONTINUE_MONITORING',
          description: 'Telemetry conforms with established developer archetype. No defensive escalation required.',
          suggested_controls: ['Retain standard audit trail', 'Continuous background behavioral validation']
        }
      },
      {
        risk_score: 4,
        risk_level: 'LOW',
        contradiction_score: 1,
        deviations: { app: 1, resource: 1, action: 1, sequence: 1, temporal: 0, privilege: 0, context: 0 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 99,
          'Compromised Authenticated Session': 0,
          'Insider-like Anomalous': 1,
          'Automated/System Process': 0
        },
        counterfactual: {
          original_contradiction: 1,
          counterfactual_contradiction: 1,
          score_delta: 0,
          explanation: 'Session completed with clean logout. Zero behavioral contradictions detected across all 7 vectors.'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_ARCHIVE_SESSION',
          description: 'Benign session successfully completed and recorded in baseline behavioral profile.',
          suggested_controls: ['Archive audit trail', 'Update user Markov baseline transition counts']
        }
      }
    ]
  },

  scenario_2: {
    id: 'scenario_2',
    name: 'Valid Account Compromise (Attacker Session)',
    user_id: 'USER001',
    username: 'alex.dev',
    user_role: 'Software Engineer',
    description:
      'Legitimate credentials used via anonymous proxy at 02:15 AM to escalate privileges, dump credential vaults, forge API tokens, and bulk exfiltrate customer records.',
    authentication_status: 'AUTHENTICATION_SUCCESSFUL (VALID_CREDENTIALS)',
    expected_risk: 'CRITICAL (SCORE: 98)',
    events: [
      {
        timestamp: new Date(Date.now() - 50000).toISOString(),
        action: 'LOGIN',
        application: 'SSO_PORTAL',
        resource: 'auth://corp/sso',
        device: 'EXTERNAL-UNKNOWN-DEVICE',
        location_category: 'ANONYMOUS_PROXY',
        privilege_level: 1,
        data_volume: 0.05,
        event_risk: 25.0
      },
      {
        timestamp: new Date(Date.now() - 40000).toISOString(),
        action: 'ELEVATE_SESSION',
        application: 'ADMIN_PANEL',
        resource: 'iam://master/security_tokens',
        device: 'EXTERNAL-UNKNOWN-DEVICE',
        location_category: 'ANONYMOUS_PROXY',
        privilege_level: 3,
        data_volume: 12.0,
        event_risk: 75.0
      },
      {
        timestamp: new Date(Date.now() - 30000).toISOString(),
        action: 'QUERY_SECRETS',
        application: 'CREDENTIAL_STORE',
        resource: 'vault://production/db_credentials',
        device: 'EXTERNAL-UNKNOWN-DEVICE',
        location_category: 'ANONYMOUS_PROXY',
        privilege_level: 3,
        data_volume: 45.0,
        event_risk: 88.0
      },
      {
        timestamp: new Date(Date.now() - 20000).toISOString(),
        action: 'GENERATE_PERSISTENT_KEY',
        application: 'TOKEN_CREATION',
        resource: 'iam://api_keys/root_service_account',
        device: 'EXTERNAL-UNKNOWN-DEVICE',
        location_category: 'ANONYMOUS_PROXY',
        privilege_level: 3,
        data_volume: 2.5,
        event_risk: 92.0
      },
      {
        timestamp: new Date(Date.now() - 10000).toISOString(),
        action: 'BULK_EXPORT',
        application: 'SENSITIVE_RESOURCE',
        resource: 'db://customers/financial_pii_dump',
        device: 'EXTERNAL-UNKNOWN-DEVICE',
        location_category: 'ANONYMOUS_PROXY',
        privilege_level: 3,
        data_volume: 850.0,
        event_risk: 96.0
      },
      {
        timestamp: new Date().toISOString(),
        action: 'EXPORT_EXTERNAL',
        application: 'LARGE_DATA_ACCESS',
        resource: 'cloud://blob_storage/exfil_staging.tar.gz',
        device: 'EXTERNAL-UNKNOWN-DEVICE',
        location_category: 'ANONYMOUS_PROXY',
        privilege_level: 3,
        data_volume: 1420.0,
        event_risk: 98.0
      }
    ],
    stepAnalyses: [
      {
        risk_score: 28,
        risk_level: 'LOW',
        contradiction_score: 22,
        deviations: { app: 20, resource: 15, action: 15, sequence: 18, temporal: 88, privilege: 10, context: 92 },
        hypothesis_probabilities: {
          'Legitimate Unusual Activity': 45,
          'Compromised Authenticated Session': 42,
          'Insider-like Anomalous': 10,
          'Automated/System Process': 3
        },
        counterfactual: {
          original_contradiction: 22,
          counterfactual_contradiction: 5,
          score_delta: 17,
          explanation: 'Login originated at 02:15 AM from ANONYMOUS_PROXY on unapproved device EXTERNAL-UNKNOWN-DEVICE.'
        },
        recommendation: {
          recommended_action: 'HEIGHTEN_OBSERVATION',
          description: 'Valid credentials authenticated outside typical 09:00-18:00 window. Contextual anomaly flagged.',
          suggested_controls: ['Enable fine-grained audit telemetry', 'Queue biometric step-up prompt on privileged action']
        }
      },
      {
        risk_score: 58,
        risk_level: 'MEDIUM',
        contradiction_score: 56,
        deviations: { app: 76, resource: 60, action: 72, sequence: 55, temporal: 90, privilege: 94, context: 94 },
        hypothesis_probabilities: {
          'Compromised Authenticated Session': 68,
          'Insider-like Anomalous': 20,
          'Legitimate Unusual Activity': 9,
          'Automated/System Process': 3
        },
        counterfactual: {
          original_contradiction: 56,
          counterfactual_contradiction: 12,
          score_delta: 44,
          explanation: 'Access to ADMIN_PANEL with privilege elevation to Tier 3 contradicts standard Tier 1 engineer permissions.'
        },
        recommendation: {
          recommended_action: 'STEP_UP_CHALLENGE_REQUIRED',
          description: 'Privilege escalation attempted from non-corporate origin. Restrict master security token endpoints.',
          suggested_controls: ['Prompt user for hardware token MFA', 'Restrict IAM token generation endpoints']
        }
      },
      {
        risk_score: 82,
        risk_level: 'CRITICAL',
        contradiction_score: 79,
        deviations: { app: 90, resource: 92, action: 88, sequence: 78, temporal: 92, privilege: 96, context: 95 },
        hypothesis_probabilities: {
          'Compromised Authenticated Session': 82,
          'Insider-like Anomalous': 12,
          'Automated/System Process': 4,
          'Legitimate Unusual Activity': 2
        },
        counterfactual: {
          original_contradiction: 79,
          counterfactual_contradiction: 14,
          score_delta: 65,
          explanation: 'Replacing vault credential store query with user repository access reduces contradiction by 65 points.'
        },
        recommendation: {
          recommended_action: 'RESTRICT_SESSION_AND_INVALIDATE_TOKENS',
          description: 'Secret vault query executed by developer identity. Immediate defensive throttling active.',
          suggested_controls: ['Invalidate current session bearer token', 'Block database vault master secrets endpoint']
        }
      },
      {
        risk_score: 91,
        risk_level: 'CRITICAL',
        contradiction_score: 89,
        deviations: { app: 95, resource: 94, action: 92, sequence: 90, temporal: 93, privilege: 98, context: 96 },
        hypothesis_probabilities: {
          'Compromised Authenticated Session': 89,
          'Insider-like Anomalous': 7,
          'Automated/System Process': 3,
          'Legitimate Unusual Activity': 1
        },
        counterfactual: {
          original_contradiction: 89,
          counterfactual_contradiction: 13,
          score_delta: 76,
          explanation: 'Root service account API key creation violates learned Markov transition probabilities (p < 0.0001).'
        },
        recommendation: {
          recommended_action: 'REVOKE_GENERATED_KEYS_AND_QUARANTINE',
          description: 'Attacker attempting persistent backdoor key creation under valid developer identity.',
          suggested_controls: ['Immediately purge created API key', 'Freeze developer account in IAM']
        }
      },
      {
        risk_score: 96,
        risk_level: 'CRITICAL',
        contradiction_score: 94,
        deviations: { app: 98, resource: 97, action: 95, sequence: 94, temporal: 95, privilege: 99, context: 97 },
        hypothesis_probabilities: {
          'Compromised Authenticated Session': 94,
          'Insider-like Anomalous': 4,
          'Automated/System Process': 2,
          'Legitimate Unusual Activity': 0
        },
        counterfactual: {
          original_contradiction: 94,
          counterfactual_contradiction: 12,
          score_delta: 82,
          explanation: 'Mass extraction of 850 MB customer PII is a severe volume anomaly exceeding 3-sigma historical baseline.'
        },
        recommendation: {
          recommended_action: 'IMMEDIATE_SESSION_TERMINATION',
          description: 'Mass customer PII dump in progress from anonymous proxy. Session intercepted by Cognitive Engine.',
          suggested_controls: ['Sever active TCP socket', 'Blacklist proxy IP range at perimeter firewall']
        }
      },
      {
        risk_score: 98,
        risk_level: 'CRITICAL',
        contradiction_score: 96,
        deviations: { app: 99, resource: 98, action: 97, sequence: 96, temporal: 96, privilege: 99, context: 98 },
        hypothesis_probabilities: {
          'Compromised Authenticated Session': 96,
          'Insider-like Anomalous': 3,
          'Automated/System Process': 1,
          'Legitimate Unusual Activity': 0
        },
        counterfactual: {
          original_contradiction: 96,
          counterfactual_contradiction: 12,
          score_delta: 84,
          explanation:
            'Replacing 5 anomalous administrative and exfiltration actions with user USER001 standard engineering workflow drops Behavioral Contradiction Score from 96.0 (CRITICAL) to 12.0 (BENIGN).'
        },
        recommendation: {
          recommended_action: 'SESSION_TERMINATED_AND_HOST_ISOLATED',
          description:
            'Valid account credentials hijacked. Attacker intercepted mid-exfiltration. Forensics snapshot triggered.',
          suggested_controls: [
            'Revoked active OAuth tokens and AWS STS credentials',
            'Enforced mandatory credential reset on USER001',
            'Isolated origin proxy subnet (185.220.101.0/24)',
            'Generated automated IR incident ticket in SOC dashboard'
          ]
        }
      }
    ]
  },

  scenario_3: {
    id: 'scenario_3',
    name: 'Legitimate Unusual Activity (Authorized Escalation)',
    user_id: 'USER001',
    username: 'alex.dev',
    user_role: 'Software Engineer',
    description:
      'Developer on-call inspecting admin pipeline permissions before standard code commit and doc review. Shows false-positive handling and human-in-the-loop triage.',
    authentication_status: 'AUTHENTICATION_SUCCESSFUL (VPN_AUTHORIZED)',
    expected_risk: 'MEDIUM (SCORE: 42)',
    events: [
      {
        timestamp: new Date(Date.now() - 40000).toISOString(),
        action: 'LOGIN',
        application: 'VS_CODE',
        resource: 'auth://session/token',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'VPN_AUTHORIZED',
        privilege_level: 1,
        data_volume: 0.05,
        event_risk: 5.0
      },
      {
        timestamp: new Date(Date.now() - 30000).toISOString(),
        action: 'READ_AUDIT',
        application: 'ADMIN_PANEL',
        resource: 'iam://audit/pipeline_permissions',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'VPN_AUTHORIZED',
        privilege_level: 2,
        data_volume: 4.5,
        event_risk: 45.0
      },
      {
        timestamp: new Date(Date.now() - 20000).toISOString(),
        action: 'COMMIT_CODE',
        application: 'PROJECT_REPOSITORY',
        resource: 'git://repo/main/ci_fix',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'VPN_AUTHORIZED',
        privilege_level: 1,
        data_volume: 8.0,
        event_risk: 15.0
      },
      {
        timestamp: new Date(Date.now() - 10000).toISOString(),
        action: 'REVIEW_DOC',
        application: 'DOCUMENTATION',
        resource: 'docs/architecture.md',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'VPN_AUTHORIZED',
        privilege_level: 1,
        data_volume: 1.2,
        event_risk: 5.0
      },
      {
        timestamp: new Date().toISOString(),
        action: 'LOGOUT',
        application: 'VS_CODE',
        resource: 'auth://session/close',
        device: 'DEV-LAPTOP-MAC01',
        location_category: 'VPN_AUTHORIZED',
        privilege_level: 1,
        data_volume: 0.01,
        event_risk: 2.0
      }
    ],
    stepAnalyses: [
      {
        risk_score: 8,
        risk_level: 'LOW',
        contradiction_score: 5,
        deviations: { app: 4, resource: 4, action: 3, sequence: 2, temporal: 8, privilege: 0, context: 6 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 88,
          'Legitimate Unusual Activity': 9,
          'Compromised Authenticated Session': 2,
          'Insider-like Anomalous': 1
        },
        counterfactual: {
          original_contradiction: 5,
          counterfactual_contradiction: 2,
          score_delta: 3,
          explanation: 'Connection through verified corporate VPN from known developer workstation.'
        },
        recommendation: {
          recommended_action: 'ALLOW_SESSION',
          description: 'Authorized corporate VPN session conforming to baseline identity.',
          suggested_controls: ['Routine logging enabled']
        }
      },
      {
        risk_score: 44,
        risk_level: 'MEDIUM',
        contradiction_score: 38,
        deviations: { app: 48, resource: 42, action: 40, sequence: 32, temporal: 12, privilege: 55, context: 10 },
        hypothesis_probabilities: {
          'Legitimate Unusual Activity': 68,
          'Compromised Authenticated Session': 18,
          'Insider-like Anomalous': 12,
          'Automated/System Process': 2
        },
        counterfactual: {
          original_contradiction: 38,
          counterfactual_contradiction: 8,
          score_delta: 30,
          explanation:
            'Access to ADMIN_PANEL momentarily diverges from developer baseline, but originates from corporate device.'
        },
        recommendation: {
          recommended_action: 'STEP_UP_AUDIT_LOGGING',
          description:
            'Benign privilege divergence detected. System applies contextual smoothing to avoid false-positive lockout.',
          suggested_controls: ['Annotate on-call ticket ID', 'Continue passive behavioral monitoring']
        }
      },
      {
        risk_score: 30,
        risk_level: 'LOW',
        contradiction_score: 22,
        deviations: { app: 25, resource: 20, action: 18, sequence: 16, temporal: 10, privilege: 20, context: 8 },
        hypothesis_probabilities: {
          'Legitimate Unusual Activity': 78,
          'Legitimate User Activity': 14,
          'Compromised Authenticated Session': 6,
          'Insider-like Anomalous': 2
        },
        counterfactual: {
          original_contradiction: 22,
          counterfactual_contradiction: 6,
          score_delta: 16,
          explanation: 'Resumption of Git commit activity confirms legitimate on-call developer fixing pipeline issue.'
        },
        recommendation: {
          recommended_action: 'REDUCE_ALERT_TIER',
          description: 'Workflow reconciled with developer role profile. Risk normalized to baseline.',
          suggested_controls: ['Record on-call resolution in audit log']
        }
      },
      {
        risk_score: 18,
        risk_level: 'LOW',
        contradiction_score: 12,
        deviations: { app: 14, resource: 12, action: 10, sequence: 8, temporal: 8, privilege: 10, context: 5 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 82,
          'Legitimate Unusual Activity': 15,
          'Compromised Authenticated Session': 2,
          'Insider-like Anomalous': 1
        },
        counterfactual: {
          original_contradiction: 12,
          counterfactual_contradiction: 4,
          score_delta: 8,
          explanation: 'Documentation review matches expected post-incident postmortem documentation.'
        },
        recommendation: {
          recommended_action: 'ALLOW_AND_CONTINUE',
          description: 'Session confirmed benign. False-positive avoided through multi-vector behavioral reasoning.',
          suggested_controls: ['Maintain standard telemetry']
        }
      },
      {
        risk_score: 10,
        risk_level: 'LOW',
        contradiction_score: 6,
        deviations: { app: 6, resource: 5, action: 4, sequence: 4, temporal: 5, privilege: 0, context: 2 },
        hypothesis_probabilities: {
          'Legitimate User Activity': 92,
          'Legitimate Unusual Activity': 7,
          'Compromised Authenticated Session': 1,
          'Insider-like Anomalous': 0
        },
        counterfactual: {
          original_contradiction: 6,
          counterfactual_contradiction: 2,
          score_delta: 4,
          explanation: 'Clean logout completed. Behavioral engine correctly classified legitimate on-call escalation without interruption.'
        },
        recommendation: {
          recommended_action: 'ARCHIVE_SESSION_BENIGN',
          description: 'Authorized on-call workflow successfully documented and archived.',
          suggested_controls: ['Retain on-call audit marker']
        }
      }
    ]
  },

  scenario_4: {
    id: 'scenario_4',
    name: 'Off-Hours Rapid Automated Exfiltration',
    user_id: 'USER005',
    username: 'david.data',
    user_role: 'Data Analyst',
    description:
      'Data analyst credentials used at 02:30 AM via Tor exit node querying unmasked cardholder tables and pushing to external webhook.',
    authentication_status: 'AUTHENTICATION_SUCCESSFUL (SERVICE_TOKEN)',
    expected_risk: 'CRITICAL (SCORE: 99)',
    events: [
      {
        timestamp: new Date(Date.now() - 40000).toISOString(),
        action: 'LOGIN',
        application: 'SSO_PORTAL',
        resource: 'auth://corp/api-gateway',
        device: 'BOT-HEADLESS-CLIENT',
        location_category: 'TOR_EXIT_NODE',
        privilege_level: 1,
        data_volume: 0.05,
        event_risk: 30.0
      },
      {
        timestamp: new Date(Date.now() - 30000).toISOString(),
        action: 'QUERY_METADATA',
        application: 'BIGQUERY_RESTRICTED',
        resource: 'schema://financial_db/credit_cards',
        device: 'BOT-HEADLESS-CLIENT',
        location_category: 'TOR_EXIT_NODE',
        privilege_level: 2,
        data_volume: 18.0,
        event_risk: 65.0
      },
      {
        timestamp: new Date(Date.now() - 20000).toISOString(),
        action: 'BATCH_EXTRACT',
        application: 'SQL_DATABASE',
        resource: 'db://pii/unmasked_cardholders',
        device: 'BOT-HEADLESS-CLIENT',
        location_category: 'TOR_EXIT_NODE',
        privilege_level: 3,
        data_volume: 420.0,
        event_risk: 86.0
      },
      {
        timestamp: new Date(Date.now() - 10000).toISOString(),
        action: 'FAST_EXFIL',
        application: 'DATA_STREAM',
        resource: 'webhook://darkweb/dropzone_pipe',
        device: 'BOT-HEADLESS-CLIENT',
        location_category: 'TOR_EXIT_NODE',
        privilege_level: 3,
        data_volume: 980.0,
        event_risk: 96.0
      },
      {
        timestamp: new Date().toISOString(),
        action: 'DELETE_LOGS',
        application: 'SESSION_PURGE',
        resource: 'audit://syslog/session_history',
        device: 'BOT-HEADLESS-CLIENT',
        location_category: 'TOR_EXIT_NODE',
        privilege_level: 3,
        data_volume: 0.1,
        event_risk: 99.0
      }
    ],
    stepAnalyses: [
      {
        risk_score: 34,
        risk_level: 'LOW',
        contradiction_score: 28,
        deviations: { app: 25, resource: 18, action: 15, sequence: 20, temporal: 94, privilege: 10, context: 98 },
        hypothesis_probabilities: {
          'Compromised Authenticated Session': 48,
          'Automated/System Process': 40,
          'Insider-like Anomalous': 8,
          'Legitimate Unusual Activity': 4
        },
        counterfactual: {
          original_contradiction: 28,
          counterfactual_contradiction: 6,
          score_delta: 22,
          explanation: 'Connection from Tor exit node using headless browser user-agent at 02:30 AM.'
        },
        recommendation: {
          recommended_action: 'ENFORCE_STEP_UP_CHALLENGE',
          description: 'Anomalous network routing detected. Step-up challenge queued.',
          suggested_controls: ['Challenge with biometric MFA', 'Restrict high-privilege queries']
        }
      },
      {
        risk_score: 70,
        risk_level: 'HIGH',
        contradiction_score: 66,
        deviations: { app: 72, resource: 78, action: 65, sequence: 60, temporal: 95, privilege: 70, context: 98 },
        hypothesis_probabilities: {
          'Automated/System Process': 65,
          'Compromised Authenticated Session': 28,
          'Insider-like Anomalous': 5,
          'Legitimate Unusual Activity': 2
        },
        counterfactual: {
          original_contradiction: 66,
          counterfactual_contradiction: 12,
          score_delta: 54,
          explanation: 'Querying restricted financial cardholder schemas deviates from analyst routine BI reports.'
        },
        recommendation: {
          recommended_action: 'THROTTLE_QUERY_EXECUTION',
          description: 'Restricted financial schema accessed outside business hours. Rate limit enforced.',
          suggested_controls: ['Throttle database connections', 'Alert database administrator']
        }
      },
      {
        risk_score: 88,
        risk_level: 'CRITICAL',
        contradiction_score: 85,
        deviations: { app: 88, resource: 92, action: 86, sequence: 80, temporal: 96, privilege: 92, context: 99 },
        hypothesis_probabilities: {
          'Automated/System Process': 78,
          'Compromised Authenticated Session': 18,
          'Insider-like Anomalous': 3,
          'Legitimate Unusual Activity': 1
        },
        counterfactual: {
          original_contradiction: 85,
          counterfactual_contradiction: 14,
          score_delta: 71,
          explanation: 'Batch extraction of 420 MB unmasked customer card records violates privilege baseline.'
        },
        recommendation: {
          recommended_action: 'SUSPEND_DATABASE_ACCESS',
          description: 'High-volume exfiltration extraction underway. Database user account frozen.',
          suggested_controls: ['Terminate active SQL query sessions', 'Revoke database read permissions']
        }
      },
      {
        risk_score: 97,
        risk_level: 'CRITICAL',
        contradiction_score: 94,
        deviations: { app: 96, resource: 98, action: 95, sequence: 94, temporal: 97, privilege: 98, context: 99 },
        hypothesis_probabilities: {
          'Automated/System Process': 84,
          'Compromised Authenticated Session': 13,
          'Insider-like Anomalous': 2,
          'Legitimate Unusual Activity': 1
        },
        counterfactual: {
          original_contradiction: 94,
          counterfactual_contradiction: 12,
          score_delta: 82,
          explanation: 'Piping extracted customer tables to external webhook dropzone confirmed malicious exfiltration.'
        },
        recommendation: {
          recommended_action: 'EMERGENCY_NETWORK_BLACKHOLE',
          description: 'Perimeter firewall blackhole active. Tor destination IPs dropped at border router.',
          suggested_controls: ['Drop all outbound packets to destination webhook', 'Null-route connection']
        }
      },
      {
        risk_score: 99,
        risk_level: 'CRITICAL',
        contradiction_score: 97,
        deviations: { app: 98, resource: 99, action: 98, sequence: 97, temporal: 98, privilege: 99, context: 99 },
        hypothesis_probabilities: {
          'Automated/System Process': 88,
          'Compromised Authenticated Session': 10,
          'Insider-like Anomalous': 2,
          'Legitimate Unusual Activity': 0
        },
        counterfactual: {
          original_contradiction: 97,
          counterfactual_contradiction: 11,
          score_delta: 86,
          explanation: 'Attempted audit log deletion intercepted. Forensic tamper protection engaged.'
        },
        recommendation: {
          recommended_action: 'REVOKE_ALL_TOKENS_AND_DISPATCH_IR',
          description: 'Automated adversary attack halted. Syslog write-once replica preserved for forensic analysis.',
          suggested_controls: [
            'Revoke David Data IAM credentials and API keys',
            'Lock out compromised service account across all regions',
            'Trigger P1 Security Incident Response escalation'
          ]
        }
      }
    ]
  }
};

// In-memory state tracking active stepped simulations
interface ActiveSimulationState {
  sessionId: string;
  scenarioId: string;
  scenario: ScenarioDefinition;
  currentIndex: number;
  dispatchedEvents: SessionEvent[];
  latestAnalysis: any;
  isComplete: boolean;
}

const activeSimulations = new Map<string, ActiveSimulationState>();

export const simulationEngine = {
  start: (scenarioId: string) => {
    const normalizedKey = scenarioId.toLowerCase().trim();
    const scenario =
      SIMULATION_SCENARIOS[normalizedKey] ||
      SIMULATION_SCENARIOS[normalizedKey.replace('scenario-', 'scenario_')] ||
      SIMULATION_SCENARIOS['scenario_2'];

    const sessionId = `SIM-${scenario.id.toUpperCase()}-${Math.random().toString(36).substring(2, 8).toUpperCase()}`;

    const state: ActiveSimulationState = {
      sessionId,
      scenarioId: scenario.id,
      scenario,
      currentIndex: 0,
      dispatchedEvents: [],
      latestAnalysis: {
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
          explanation: 'Session initialized with valid authentication credentials. Awaiting telemetry stream.'
        },
        recommendation: {
          recommended_action: 'MONITOR_INITIAL_TELEMETRY',
          description: 'User identity verified. Ingesting behavioral sequence events.',
          suggested_controls: ['Active behavioral telemetry capture']
        }
      },
      isComplete: false
    };

    activeSimulations.set(sessionId, state);

    return {
      session_id: sessionId,
      scenario_id: scenario.id,
      scenario_name: scenario.name,
      user_id: scenario.user_id,
      username: scenario.username,
      authentication_status: scenario.authentication_status,
      total_events: scenario.events.length,
      status: 'INITIALIZED',
      message: `Simulation session ${sessionId} initialized with valid authentication.`
    };
  },

  step: (sessionId: string): StepSimulationResponse => {
    let state = activeSimulations.get(sessionId);

    // If state doesn't exist (e.g. page refreshed), auto-create fallback scenario_2
    if (!state) {
      const scenario = SIMULATION_SCENARIOS['scenario_2'];
      state = {
        sessionId,
        scenarioId: 'scenario_2',
        scenario,
        currentIndex: 0,
        dispatchedEvents: [],
        latestAnalysis: null,
        isComplete: false
      };
      activeSimulations.set(sessionId, state);
    }

    if (state.currentIndex >= state.scenario.events.length) {
      state.isComplete = true;
      return {
        session_id: sessionId,
        step_index: state.currentIndex,
        total_steps: state.scenario.events.length,
        is_complete: true,
        message: 'All scenario events have already been dispatched.'
      };
    }

    const rawEvt = state.scenario.events[state.currentIndex];
    const emittedEvent: SessionEvent = {
      id: state.currentIndex + 1,
      ...rawEvt
    };

    state.dispatchedEvents.push(emittedEvent);
    const analysis = state.scenario.stepAnalyses[state.currentIndex] || state.scenario.stepAnalyses[state.scenario.stepAnalyses.length - 1];
    state.latestAnalysis = analysis;
    state.currentIndex += 1;
    const isComplete = state.currentIndex >= state.scenario.events.length;
    state.isComplete = isComplete;

    return {
      session_id: sessionId,
      step_index: state.currentIndex,
      total_steps: state.scenario.events.length,
      is_complete: isComplete,
      emitted_event: emittedEvent,
      analysis
    };
  },

  runAll: (scenarioId: string) => {
    const startRes = simulationEngine.start(scenarioId);
    const state = activeSimulations.get(startRes.session_id)!;

    while (!state.isComplete && state.currentIndex < state.scenario.events.length) {
      simulationEngine.step(startRes.session_id);
    }

    return {
      session_id: startRes.session_id,
      scenario_id: scenarioId,
      step_index: state.currentIndex,
      total_steps: state.scenario.events.length,
      is_complete: true,
      events: state.dispatchedEvents,
      analysis: state.latestAnalysis
    };
  },

  reset: () => {
    activeSimulations.clear();
    return {
      status: 'SUCCESS',
      message: 'Demonstration simulation state reset successfully.'
    };
  }
};

