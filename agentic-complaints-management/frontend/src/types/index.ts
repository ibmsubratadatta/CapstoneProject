export interface Complaint {
  id: string;
  reference_number: string;
  customer_id: string;
  channel: string;
  narrative: string;
  category?: string;
  sub_category?: string;
  product?: string;
  sentiment?: string;
  priority?: string;
  is_vulnerable: boolean;
  vulnerability_reasons?: string[];
  assigned_team?: string;
  status: string;
  sla_target_hours: number;
  target_resolution_date?: string;
  statutory_deadline_date?: string;
  claimed_detriment: number;
  recommended_redress: number;
  approved_redress?: number;
  requires_human_approval: boolean;
  approval_reasons?: string[];
  legal_threat_flag: boolean;
  confidence_score: number;
  resolution_type?: string;
  customer_letter_text?: string;
  created_at: string;
  updated_at: string;
  resolved_at?: string;
  evidence?: {
    customerProfile?: any;
    accountDetails?: any;
    relevantTransactions?: any[];
    disputeRecords?: any[];
    crmInteractions?: any[];
    evidenceGaps?: string[];
    integrityHash?: string;
    evidenceSummary?: string;
  };
  policyDecision?: {
    liabilityOutcome?: string;
    liabilityRationale?: string;
    matchedPolicies?: string[];
    fcaClausesCited?: string[];
    directLoss?: number;
    consequentialLoss?: number;
    distressInconvenience?: number;
    totalRedress?: number;
    confidenceScore?: number;
    policySummary?: string;
  };
  approvals?: any[];
  auditEvents?: any[];
}

export interface KPISummary {
  totalComplaints: number;
  newComplaints: number;
  underInvestigation: number;
  pendingApprovals: number;
  resolvedComplaints: number;
  closedComplaints: number;
  p1PriorityCount: number;
  vulnerableCount: number;
  slaBreachRiskCount: number;
  avgResolutionTimeHours: number;
  straightThroughProcessingRate: number;
  categoryDistribution: Record<string, number>;
  priorityDistribution: Record<string, number>;
}

export interface AuditEvent {
  id: string;
  complaint_id: string;
  event_type: string;
  actor: string;
  actor_type: string;
  action_taken: string;
  payload_snapshot?: any;
  integrity_hash: string;
  timestamp: string;
}
