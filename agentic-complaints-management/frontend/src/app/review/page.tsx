'use client';

import React, { useEffect, useState } from 'react';
import { fetchPendingReviews, fetchComplaintDetail, submitReviewDecision } from '../../services/api';
import { Complaint } from '../../types';

export default function HumanReviewPanel() {
  const [pendingQueue, setPendingQueue] = useState<Complaint[]>([]);
  const [selectedCase, setSelectedCase] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [justification, setJustification] = useState('');
  const [overrideRedress, setOverrideRedress] = useState<number | ''>('');
  const [actionSuccess, setActionSuccess] = useState<string | null>(null);

  async function loadPending() {
    setLoading(true);
    try {
      const data = await fetchPendingReviews();
      setPendingQueue(data);
      if (data.length > 0 && !selectedCase) {
        const detail = await fetchComplaintDetail(data[0].id);
        setSelectedCase(detail);
        setOverrideRedress(detail.recommended_redress || 0);
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadPending();
  }, []);

  async function handleSelectCase(id: string) {
    try {
      const detail = await fetchComplaintDetail(id);
      setSelectedCase(detail);
      setOverrideRedress(detail.recommended_redress || 0);
      setJustification('');
      setActionSuccess(null);
    } catch (err) {
      console.error(err);
    }
  }

  async function handleDecision(decision: string) {
    if (!selectedCase) return;
    if (!justification.trim()) {
      alert('Mandatory Justification Required: Under FCA governance and bank constitution, you must provide written justification.');
      return;
    }

    try {
      await submitReviewDecision(selectedCase.id, {
        decision: decision,
        approverUserId: 'SUP-7701',
        approverRole: 'Senior Complaints Supervisor',
        justification: justification,
        adjustedRedress: overrideRedress !== '' ? Number(overrideRedress) : undefined
      });

      setActionSuccess(`Successfully recorded decision "${decision}" for ${selectedCase.reference_number}.`);
      await loadPending();
      setSelectedCase(null);
    } catch (err) {
      console.error(err);
      alert('Error submitting decision.');
    }
  }

  return (
    <div>
      <div className="crb-page-header">
        <div>
          <h1 className="crb-page-title">Human-in-the-Loop Review &amp; Approval Panel</h1>
          <p className="crb-page-subtitle">Supervisor governance for vulnerable customers, redress &gt; £150, legal threats, and low-confidence decisions</p>
        </div>
        <div style={{ background: '#fef08a', color: '#854d0e', padding: '6px 14px', borderRadius: '4px', fontWeight: 600, fontSize: '13px', border: '1px solid #fde047' }}>
          🛡️ Mandatory Backend Guardrail Enforcement Active
        </div>
      </div>

      {actionSuccess && (
        <div style={{ background: '#dcfce7', color: '#166534', padding: '12px 16px', borderRadius: '6px', marginBottom: '16px', fontWeight: 600, border: '1px solid #86efac' }}>
          ✓ {actionSuccess}
        </div>
      )}

      <div style={{ display: 'grid', gridTemplateColumns: '350px 1fr', gap: '20px' }}>
        {/* Left: Pending Queue List */}
        <div className="crb-card-panel" style={{ padding: '16px' }}>
          <h3 style={{ margin: '0 0 12px 0', fontSize: '14px', fontWeight: 600 }}>
            Pending Human Approvals ({pendingQueue.length})
          </h3>

          {loading ? (
            <div style={{ fontSize: '13px', color: '#64748b' }}>Loading approval queue...</div>
          ) : pendingQueue.length === 0 ? (
            <div style={{ fontSize: '13px', color: '#166534', background: '#dcfce7', padding: '12px', borderRadius: '6px' }}>
              ✓ All high-risk complaints reviewed. Queue clear.
            </div>
          ) : (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', maxHeight: '650px', overflowY: 'auto' }}>
              {pendingQueue.map((item) => {
                const isSelected = selectedCase?.id === item.id;
                return (
                  <div
                    key={item.id}
                    onClick={() => handleSelectCase(item.id)}
                    style={{
                      padding: '12px',
                      borderRadius: '6px',
                      border: isSelected ? '2px solid #0f62fe' : '1px solid #e2e8f0',
                      background: isSelected ? '#eff6ff' : '#ffffff',
                      cursor: 'pointer',
                      transition: 'all 0.15s ease'
                    }}
                  >
                    <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                      <span style={{ fontWeight: 700, fontSize: '13px' }}>{item.reference_number}</span>
                      <span className={item.priority === 'P1' ? 'badge-p1' : 'badge-p2'}>{item.priority}</span>
                    </div>
                    <div style={{ fontSize: '12px', color: '#475569', marginBottom: '6px' }}>
                      {item.customer_id} | {item.category}
                    </div>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <span style={{ fontWeight: 700, color: '#0f172a', fontSize: '13px' }}>
                        £{(item.recommended_redress || 0).toFixed(2)}
                      </span>
                      {item.is_vulnerable && <span className="badge-vulnerable">⚠️ Vulnerable</span>}
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>

        {/* Right: Selected Case Review Workspace */}
        {selectedCase ? (
          <div className="crb-card-panel">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', borderBottom: '1px solid #e2e8f0', paddingBottom: '16px', marginBottom: '16px' }}>
              <div>
                <h2 style={{ margin: '0 0 4px 0', fontSize: '18px' }}>Reviewing Case {selectedCase.reference_number}</h2>
                <div style={{ fontSize: '13px', color: '#64748b' }}>Customer: <b>{selectedCase.customer_id}</b> | Channel: <b>{selectedCase.channel}</b></div>
              </div>
              <div style={{ textAlign: 'right' }}>
                <span className={selectedCase.priority === 'P1' ? 'badge-p1' : 'badge-p2'} style={{ fontSize: '12px' }}>
                  {selectedCase.priority} Priority ({selectedCase.sla_target_hours}h SLA)
                </span>
              </div>
            </div>

            {/* Guardrail Trigger Banner */}
            <div style={{ background: '#fef2f2', border: '1px solid #fecaca', padding: '14px', borderRadius: '6px', marginBottom: '20px' }}>
              <div style={{ fontWeight: 700, color: '#991b1b', fontSize: '13px', marginBottom: '4px' }}>
                🛑 Mandatory Approval Gate Activated:
              </div>
              <ul style={{ margin: '0 0 0 16px', padding: 0, fontSize: '12px', color: '#b91c1c' }}>
                {selectedCase.approval_reasons?.map((r: string, idx: number) => (
                  <li key={idx} style={{ marginBottom: '2px' }}>{r}</li>
                ))}
              </ul>
            </div>

            {/* Narrative vs Evidence vs Policy */}
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '16px', marginBottom: '20px' }}>
              <div style={{ background: '#f8fafc', padding: '12px', borderRadius: '6px', border: '1px solid #e2e8f0' }}>
                <h4 style={{ margin: '0 0 8px 0', fontSize: '13px', color: '#334155' }}>Customer Narrative</h4>
                <div style={{ fontSize: '12px', color: '#1e293b', whiteSpace: 'pre-wrap' }}>{selectedCase.narrative}</div>
              </div>

              <div style={{ background: '#f8fafc', padding: '12px', borderRadius: '6px', border: '1px solid #e2e8f0' }}>
                <h4 style={{ margin: '0 0 8px 0', fontSize: '13px', color: '#334155' }}>Evidence Summary (MCP Harvested)</h4>
                <div style={{ fontSize: '12px', color: '#1e293b' }}>
                  {selectedCase.evidence?.evidenceSummary || 'Evidence records verified.'}
                </div>
                <div style={{ marginTop: '8px', fontSize: '11px', color: '#64748b' }}>
                  Integrity Hash: <code>{selectedCase.evidence?.integrityHash?.slice(0, 24)}...</code>
                </div>
              </div>
            </div>

            {/* Policy & Redress Box */}
            <div style={{ background: '#f1f5f9', padding: '14px', borderRadius: '6px', marginBottom: '20px' }}>
              <h4 style={{ margin: '0 0 8px 0', fontSize: '13px', color: '#334155' }}>Policy Agent Recommendation</h4>
              <div style={{ fontSize: '13px', fontWeight: 600, color: '#0f172a', marginBottom: '6px' }}>
                {selectedCase.policyDecision?.liabilityOutcome}: {selectedCase.policyDecision?.liabilityRationale}
              </div>
              <div style={{ fontSize: '12px', color: '#475569' }}>
                FCA DISP Grounding: <b>{selectedCase.policyDecision?.fcaClausesCited?.join(', ')}</b>
              </div>
            </div>

            {/* Supervisor Decision Form */}
            <div style={{ background: '#ffffff', border: '2px solid #0f62fe', padding: '16px', borderRadius: '8px' }}>
              <h4 style={{ margin: '0 0 12px 0', fontSize: '14px', fontWeight: 700, color: '#0f62fe' }}>
                Supervisor Decision &amp; Redress Adjustment
              </h4>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 2fr', gap: '16px', marginBottom: '14px' }}>
                <div>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                    Adjusted Redress (£)
                  </label>
                  <input
                    type="number"
                    step="0.01"
                    value={overrideRedress}
                    onChange={(e) => setOverrideRedress(e.target.value === '' ? '' : Number(e.target.value))}
                    style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '14px', fontWeight: 700 }}
                  />
                  <div style={{ fontSize: '11px', color: '#64748b', marginTop: '2px' }}>
                    Original Recommended: £{(selectedCase.recommended_redress || 0).toFixed(2)}
                  </div>
                </div>

                <div>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                    Supervisor Justification <span style={{ color: '#dc2626' }}>* (Mandatory Audit Requirement)</span>
                  </label>
                  <textarea
                    rows={2}
                    value={justification}
                    onChange={(e) => setJustification(e.target.value)}
                    placeholder="Enter explicit factual & regulatory rationale for this decision..."
                    style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '12px', boxSizing: 'border-box' }}
                  />
                </div>
              </div>

              {/* Action Buttons */}
              <div style={{ display: 'flex', gap: '10px', justifyContent: 'flex-end', flexWrap: 'wrap' }}>
                <button
                  onClick={() => handleDecision('REQUEST_EVIDENCE')}
                  style={{ background: '#f8fafc', border: '1px solid #cbd5e1', padding: '8px 14px', borderRadius: '4px', cursor: 'pointer', fontSize: '13px' }}
                >
                  🔍 Request Re-Investigation
                </button>
                <button
                  onClick={() => handleDecision('ESCALATE')}
                  style={{ background: '#7c3aed', color: '#fff', border: 'none', padding: '8px 14px', borderRadius: '4px', cursor: 'pointer', fontSize: '13px', fontWeight: 600 }}
                >
                  ⚖️ Escalate to Legal / Executive
                </button>
                <button
                  onClick={() => handleDecision('OVERRIDE_REDRESS')}
                  style={{ background: '#0284c7', color: '#fff', border: 'none', padding: '8px 14px', borderRadius: '4px', cursor: 'pointer', fontSize: '13px', fontWeight: 600 }}
                >
                  ✏️ Override Redress &amp; Approve
                </button>
                <button
                  onClick={() => handleDecision('APPROVE')}
                  style={{ background: '#16a34a', color: '#fff', border: 'none', padding: '8px 18px', borderRadius: '4px', cursor: 'pointer', fontSize: '13px', fontWeight: 700 }}
                >
                  ✓ Approve &amp; Dispatch Resolution
                </button>
              </div>
            </div>
          </div>
        ) : (
          <div className="crb-card-panel" style={{ padding: '40px', textAlign: 'center', color: '#64748b' }}>
            Select a case from the pending approval queue on the left to inspect evidence, adjust redress, and issue a formal supervisor decision.
          </div>
        )}
      </div>
    </div>
  );
}
