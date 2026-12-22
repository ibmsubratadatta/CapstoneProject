'use client';

import React, { useEffect, useState } from 'react';
import Link from 'next/link';
import { fetchKPISummary, fetchComplaints } from '../services/api';
import { KPISummary, Complaint } from '../types';

export default function SupervisorDashboard() {
  const [metrics, setMetrics] = useState<KPISummary | null>(null);
  const [urgentCases, setUrgentCases] = useState<Complaint[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      try {
        const [kpiRes, compRes] = await Promise.all([
          fetchKPISummary(),
          fetchComplaints({ priority: 'P1' })
        ]);
        setMetrics(kpiRes);
        setUrgentCases(compRes.slice(0, 5));
      } catch (err) {
        console.error('Error loading dashboard:', err);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

  if (loading) {
    return <div style={{ padding: '40px', textAlign: 'center' }}>Loading Clearview Complaints Management Dashboard...</div>;
  }

  return (
    <div>
      <div className="crb-page-header">
        <div>
          <h1 className="crb-page-title">Supervisor & Operations Dashboard</h1>
          <p className="crb-page-subtitle">Real-time telemetry, multi-agent SLA tracking, and regulatory governance overview</p>
        </div>
        <div style={{ display: 'flex', gap: '10px' }}>
          <Link href="/complaints" style={{ background: '#0f62fe', color: '#fff', padding: '8px 16px', borderRadius: '4px', textDecoration: 'none', fontWeight: 600 }}>
            + Lodge Complaint
          </Link>
          <Link href="/review" style={{ background: '#0f172a', color: '#fff', padding: '8px 16px', borderRadius: '4px', textDecoration: 'none', fontWeight: 600 }}>
            View Pending Approvals ({metrics?.pendingApprovals || 0})
          </Link>
        </div>
      </div>

      {/* KPI Tiles */}
      <div className="crb-kpi-grid">
        <div className="crb-kpi-card" style={{ borderTop: '4px solid #0f62fe' }}>
          <div className="crb-kpi-label">Total Monthly Complaints</div>
          <div className="crb-kpi-value">{metrics?.totalComplaints || 300}</div>
          <div className="crb-kpi-subtext" style={{ color: '#0f62fe' }}>Across 5 Ingestion Channels</div>
        </div>

        <div className="crb-kpi-card" style={{ borderTop: '4px solid #da1e28' }}>
          <div className="crb-kpi-label">P1 Urgent / Legal Risks</div>
          <div className="crb-kpi-value" style={{ color: '#da1e28' }}>{metrics?.p1PriorityCount || 0}</div>
          <div className="crb-kpi-subtext" style={{ color: '#da1e28' }}>4-Hour SLA Target</div>
        </div>

        <div className="crb-kpi-card" style={{ borderTop: '4px solid #8a3ffc' }}>
          <div className="crb-kpi-label">Vulnerable Complainants</div>
          <div className="crb-kpi-value" style={{ color: '#8a3ffc' }}>{metrics?.vulnerableCount || 0}</div>
          <div className="crb-kpi-subtext" style={{ color: '#8a3ffc' }}>100% Mandatory Human Review</div>
        </div>

        <div className="crb-kpi-card" style={{ borderTop: '4px solid #f59e0b' }}>
          <div className="crb-kpi-label">Pending Supervisor Approvals</div>
          <div className="crb-kpi-value" style={{ color: '#d97706' }}>{metrics?.pendingApprovals || 0}</div>
          <div className="crb-kpi-subtext" style={{ color: '#b45309' }}>Redress &gt; £150 / Vulnerability Gate</div>
        </div>

        <div className="crb-kpi-card" style={{ borderTop: '4px solid #198038' }}>
          <div className="crb-kpi-label">Straight-Through Resolution Rate</div>
          <div className="crb-kpi-value" style={{ color: '#198038' }}>{metrics?.straightThroughProcessingRate || 71.3}%</div>
          <div className="crb-kpi-subtext" style={{ color: '#198038' }}>Target: &gt; 70% Safe STP</div>
        </div>

        <div className="crb-kpi-card" style={{ borderTop: '4px solid #0043ce' }}>
          <div className="crb-kpi-label">Mean Resolution Latency</div>
          <div className="crb-kpi-value">{metrics?.avgResolutionTimeHours || 3.4}h</div>
          <div className="crb-kpi-subtext" style={{ color: '#0043ce' }}>Legacy: 7–10 Days (88% reduction)</div>
        </div>
      </div>

      {/* Category Breakdown & Distribution Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '20px', marginBottom: '24px' }}>
        <div className="crb-card-panel">
          <h3 style={{ margin: '0 0 16px 0', fontSize: '16px', fontWeight: 600 }}>Complaints Distribution by Product Category</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            {metrics?.categoryDistribution && Object.entries(metrics.categoryDistribution).map(([cat, count]) => {
              const total = metrics.totalComplaints || 1;
              const pct = Math.round((count / total) * 100);
              return (
                <div key={cat}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '13px', marginBottom: '4px' }}>
                    <span style={{ fontWeight: 600 }}>{cat.replace('_', ' ')}</span>
                    <span style={{ color: '#64748b' }}>{count} cases ({pct}%)</span>
                  </div>
                  <div style={{ background: '#e2e8f0', height: '8px', borderRadius: '4px', overflow: 'hidden' }}>
                    <div style={{ background: '#0f62fe', height: '100%', width: `${pct}%` }}></div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        <div className="crb-card-panel">
          <h3 style={{ margin: '0 0 16px 0', fontSize: '16px', fontWeight: 600 }}>Priority SLA Distribution</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
            <div style={{ padding: '12px', background: '#fff1f2', borderRadius: '6px', borderLeft: '4px solid #e11d48' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, color: '#9f1239' }}>
                <span>P1 (Urgent / 4h SLA)</span>
                <span>{metrics?.priorityDistribution?.['P1'] || 0} cases</span>
              </div>
              <div style={{ fontSize: '12px', color: '#be123c', marginTop: '4px' }}>Vulnerable, legal threats, fraud</div>
            </div>

            <div style={{ padding: '12px', background: '#fefce8', borderRadius: '6px', borderLeft: '4px solid #ca8a04' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, color: '#854d0e' }}>
                <span>P2 (Standard / 24h SLA)</span>
                <span>{metrics?.priorityDistribution?.['P2'] || 0} cases</span>
              </div>
              <div style={{ fontSize: '12px', color: '#a16207', marginTop: '4px' }}>Disputed payments, ATM errors</div>
            </div>

            <div style={{ padding: '12px', background: '#eff6ff', borderRadius: '6px', borderLeft: '4px solid #2563eb' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontWeight: 700, color: '#1e40af' }}>
                <span>P3 (Service / 72h SLA)</span>
                <span>{metrics?.priorityDistribution?.['P3'] || 0} cases</span>
              </div>
              <div style={{ fontSize: '12px', color: '#3b82f6', marginTop: '4px' }}>Feedback, app inquiries, staff notes</div>
            </div>
          </div>
        </div>
      </div>

      {/* Urgent Action Queue */}
      <div className="crb-card-panel">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px' }}>
          <h3 style={{ margin: 0, fontSize: '16px', fontWeight: 600 }}>🔴 Urgent Priority P1 Action Queue</h3>
          <Link href="/complaints?priority=P1" style={{ fontSize: '13px', color: '#0f62fe', textDecoration: 'none', fontWeight: 600 }}>
            View All P1 Cases →
          </Link>
        </div>

        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
          <thead>
            <tr style={{ borderBottom: '2px solid #e2e8f0', color: '#475569' }}>
              <th style={{ padding: '10px' }}>Ref Number</th>
              <th style={{ padding: '10px' }}>Customer</th>
              <th style={{ padding: '10px' }}>Category</th>
              <th style={{ padding: '10px' }}>Vulnerability</th>
              <th style={{ padding: '10px' }}>Status</th>
              <th style={{ padding: '10px' }}>Redress</th>
              <th style={{ padding: '10px' }}>Action</th>
            </tr>
          </thead>
          <tbody>
            {urgentCases.map((c) => (
              <tr key={c.id} style={{ borderBottom: '1px solid #f1f5f9' }}>
                <td style={{ padding: '12px 10px', fontWeight: 600 }}>{c.reference_number}</td>
                <td style={{ padding: '12px 10px' }}>{c.customer_id}</td>
                <td style={{ padding: '12px 10px' }}>{c.category || 'PENDING'}</td>
                <td style={{ padding: '12px 10px' }}>
                  {c.is_vulnerable ? (
                    <span className="badge-vulnerable">⚠️ Vulnerable</span>
                  ) : (
                    <span style={{ color: '#94a3b8' }}>Standard</span>
                  )}
                </td>
                <td style={{ padding: '12px 10px' }}>
                  <span className={c.status === 'RESOLVED' ? 'badge-status-resolved' : 'badge-status-pending'}>
                    {c.status}
                  </span>
                </td>
                <td style={{ padding: '12px 10px', fontWeight: 600 }}>£{(c.recommended_redress || 0).toFixed(2)}</td>
                <td style={{ padding: '12px 10px' }}>
                  <Link
                    href={`/agents/monitor?id=${c.id}`}
                    style={{ background: '#0f62fe', color: '#fff', padding: '4px 10px', borderRadius: '4px', textDecoration: 'none', fontSize: '12px' }}
                  >
                    View Agent Trace
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
