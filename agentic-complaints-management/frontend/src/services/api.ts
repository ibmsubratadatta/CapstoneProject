const BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export async function fetchKPISummary() {
  const res = await fetch(`${BASE_URL}/metrics/kpi-summary`, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch KPI summary');
  return res.json();
}

export async function fetchComplaints(params?: { status?: string; priority?: string; search?: string }) {
  const query = new URLSearchParams();
  if (params?.status) query.append('status', params.status);
  if (params?.priority) query.append('priority', params.priority);
  if (params?.search) query.append('search', params.search);

  const res = await fetch(`${BASE_URL}/complaints?${query.toString()}`, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch complaints');
  return res.json();
}

export async function fetchComplaintDetail(id: string) {
  const res = await fetch(`${BASE_URL}/complaints/${id}`, { cache: 'no-store' });
  if (!res.ok) throw new Error(`Failed to fetch complaint ${id}`);
  return res.json();
}

export async function processComplaint(id: string) {
  const res = await fetch(`${BASE_URL}/complaints/${id}/process`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
  });
  if (!res.ok) throw new Error(`Failed to run agent pipeline on ${id}`);
  return res.json();
}

export async function fetchPendingReviews() {
  const res = await fetch(`${BASE_URL}/review/pending`, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch pending reviews');
  return res.json();
}

export async function submitReviewDecision(complaintId: string, payload: {
  decision: string;
  approverUserId?: string;
  approverRole?: string;
  justification: string;
  adjustedRedress?: number;
}) {
  const res = await fetch(`${BASE_URL}/review/${complaintId}/decision`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error('Failed to submit approval decision');
  return res.json();
}

export async function fetchAuditEvents(complaintId?: string) {
  const url = complaintId ? `${BASE_URL}/audit?complaint_id=${complaintId}` : `${BASE_URL}/audit`;
  const res = await fetch(url, { cache: 'no-store' });
  if (!res.ok) throw new Error('Failed to fetch audit events');
  return res.json();
}

export async function submitNewComplaint(payload: {
  customerId: string;
  channel: string;
  narrative: string;
  accountNumber?: string;
  claimedDetrimentGbp?: number;
}) {
  const res = await fetch(`${BASE_URL}/complaints/submit`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error('Failed to lodge complaint');
  return res.json();
}
