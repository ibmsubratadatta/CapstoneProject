'use client';

import React, { useEffect, useState, Suspense } from 'react';
import { useSearchParams } from 'next/navigation';
import { fetchComplaintDetail, processComplaint } from '../../../services/api';

function MonitorContent() {
  const searchParams = useSearchParams();
  const complaintIdParam = searchParams.get('id') || 'CMP-DEMO-001';

  const [complaintId, setComplaintId] = useState(complaintIdParam);
  const [detail, setDetail] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);
  const [activeStep, setActiveStep] = useState(0);

  async function loadTrace(id: string) {
    setLoading(true);
    try {
      const res = await processComplaint(id);
      setDetail(res);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (complaintId) {
      loadTrace(complaintId);
    }
  }, [complaintId]);

  const demoCases = [
    { id: 'CMP-DEMO-001', label: 'Case 1: Duplicate Charges (Eleanor Vance - Straight-Through)' },
    { id: 'CMP-DEMO-002', label: 'Case 2: ATM Failure (Marcus Bennett - £265 Redress Gate)' },
    { id: 'CMP-DEMO-003', label: 'Case 3: Vulnerable Customer (Margaret Campbell - Chemo / Pension Block)' },
    { id: 'CMP-DEMO-004', label: 'Case 4: High Redress £1,650 (David Henderson - SME Commercial Loan)' },
    { id: 'CMP-DEMO-005', label: 'Case 5: Legal Threat & Day 51 SLA (Julian Sterling - Solicitor Escalation)' }
  ];

  return (
    <div>
      <div className="crb-page-header">
        <div>
          <h1 className="crb-page-title">Real-Time Agent Execution Monitor</h1>
          <p className="crb-page-subtitle">Inspect multi-agent telemetry, prompt contracts, Context Studio citations, and MCP tool payloads</p>
        </div>
        <div style={{ display: 'flex', gap: '8px' }}>
          <select
            value={complaintId}
            onChange={(e) => setComplaintId(e.target.value)}
            style={{ padding: '8px 12px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '13px', fontWeight: 600 }}
          >
            {demoCases.map((c) => (
              <option key={c.id} value={c.id}>{c.label}</option>
            ))}
          </select>
          <button
            onClick={() => loadTrace(complaintId)}
            disabled={loading}
            style={{ background: '#0f62fe', color: '#fff', border: 'none', padding: '8px 16px', borderRadius: '4px', cursor: 'pointer', fontWeight: 600 }}
          >
            {loading ? 'Executing Pipeline...' : '⚡ Replay Pipeline'}
          </button>
        </div>
      </div>

      {/* Execution Pipeline Header Summary */}
      <div className="crb-card-panel" style={{ background: '#0f172a', color: '#fff', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <div style={{ fontSize: '12px', color: '#94a3b8' }}>Complaint Reference</div>
          <div style={{ fontSize: '20px', fontWeight: 700 }}>{detail?.referenceNumber || complaintId}</div>
        </div>

        <div>
          <div style={{ fontSize: '12px', color: '#94a3b8' }}>Pipeline Status</div>
          <div style={{ fontSize: '16px', fontWeight: 700, color: detail?.overallStatus === 'RESOLVED' ? '#4ade80' : '#fbbf24' }}>
            {detail?.overallStatus || 'EXECUTING'}
          </div>
        </div>

        <div>
          <div style={{ fontSize: '12px', color: '#94a3b8' }}>Total Processing Latency</div>
          <div style={{ fontSize: '20px', fontWeight: 700, color: '#38bdf8' }}>{detail?.totalDurationMs || 0} ms</div>
        </div>

        <div>
          <div style={{ fontSize: '12px', color: '#94a3b8' }}>Human Approval Required</div>
          <div style={{ fontSize: '16px', fontWeight: 700, color: detail?.requiresHumanApproval ? '#f87171' : '#4ade80' }}>
            {detail?.requiresHumanApproval ? 'YES (Hardstop Enforced)' : 'NO (Safe Straight-Through)'}
          </div>
        </div>
      </div>

      {/* 4 Agent Stepper */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '12px', marginBottom: '24px' }}>
        {['1. Triage Agent', '2. Evidence Agent', '3. Policy Agent', '4. Draft Agent'].map((title, idx) => {
          const stepData = detail?.steps?.[idx];
          const isSelected = activeStep === idx;
          return (
            <div
              key={idx}
              onClick={() => setActiveStep(idx)}
              style={{
                background: isSelected ? '#ffffff' : '#f8fafc',
                border: isSelected ? '2px solid #0f62fe' : '1px solid #e2e8f0',
                borderRadius: '8px',
                padding: '16px',
                cursor: 'pointer',
                boxShadow: isSelected ? '0 4px 12px rgba(15, 98, 254, 0.15)' : 'none',
                transition: 'all 0.2s ease'
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                <span style={{ fontSize: '12px', fontWeight: 700, color: isSelected ? '#0f62fe' : '#475569' }}>{title}</span>
                <span style={{ background: '#dcfce7', color: '#166534', padding: '2px 6px', borderRadius: '10px', fontSize: '10px', fontWeight: 700 }}>
                  {stepData?.status || 'DONE'}
                </span>
              </div>
              <div style={{ fontSize: '12px', color: '#64748b' }}>Latency: <b>{stepData?.durationMs || 0} ms</b></div>
              <div style={{ fontSize: '12px', color: '#64748b' }}>Confidence: <b>{Math.round((stepData?.confidenceScore || 0.98) * 100)}%</b></div>
            </div>
          );
        })}
      </div>

      {/* Selected Step Telemetry Panel */}
      {detail?.steps?.[activeStep] && (
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
          {/* Left: Input Payload & Citations */}
          <div className="crb-card-panel">
            <h3 style={{ margin: '0 0 12px 0', fontSize: '15px', fontWeight: 600 }}>
              📥 {detail.steps[activeStep].agentName} – Input Payload &amp; Citations
            </h3>

            <div style={{ marginBottom: '14px' }}>
              <div style={{ fontSize: '12px', fontWeight: 600, color: '#475569', marginBottom: '4px' }}>Knowledge Grounding &amp; Policy Citations:</div>
              <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
                {detail.steps[activeStep].knowledgeCitations.map((c: string, i: number) => (
                  <span key={i} style={{ background: '#eff6ff', color: '#1e40af', padding: '3px 8px', borderRadius: '4px', fontSize: '11px', fontWeight: 600, border: '1px solid #bfdbfe' }}>
                    📖 {c}
                  </span>
                ))}
              </div>
            </div>

            <div style={{ marginBottom: '14px' }}>
              <div style={{ fontSize: '12px', fontWeight: 600, color: '#475569', marginBottom: '4px' }}>MCP Tools Invoked:</div>
              <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
                {detail.steps[activeStep].mcpToolsInvoked.map((t: string, i: number) => (
                  <span key={i} style={{ background: '#f1f5f9', color: '#0f172a', padding: '3px 8px', borderRadius: '4px', fontSize: '11px', fontWeight: 600, border: '1px solid #cbd5e1' }}>
                    ⚙️ MCP: {t}
                  </span>
                ))}
              </div>
            </div>

            <div>
              <div style={{ fontSize: '12px', fontWeight: 600, color: '#475569', marginBottom: '4px' }}>Input Snapshot JSON:</div>
              <pre style={{ background: '#0f172a', color: '#f8fafc', padding: '12px', borderRadius: '6px', fontSize: '11px', overflowX: 'auto', maxHeight: '350px' }}>
                {JSON.stringify(detail.steps[activeStep].inputData, null, 2)}
              </pre>
            </div>
          </div>

          {/* Right: Output Payload & Guardrails */}
          <div className="crb-card-panel">
            <h3 style={{ margin: '0 0 12px 0', fontSize: '15px', fontWeight: 600 }}>
              📤 Structured Agent Output &amp; Reasoning
            </h3>

            <pre style={{ background: '#0f172a', color: '#4ade80', padding: '12px', borderRadius: '6px', fontSize: '11px', overflowX: 'auto', maxHeight: '430px' }}>
              {JSON.stringify(detail.steps[activeStep].outputData, null, 2)}
            </pre>
          </div>
        </div>
      )}
    </div>
  );
}

export default function AgentMonitorPage() {
  return (
    <Suspense fallback={<div style={{ padding: '40px', textAlign: 'center' }}>Loading Agent Execution Monitor...</div>}>
      <MonitorContent />
    </Suspense>
  );
}
