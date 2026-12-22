'use client';

import React, { useEffect, useState } from 'react';
import Link from 'next/link';
import { fetchComplaints, fetchComplaintDetail, processComplaint, submitNewComplaint } from '../../services/api';
import { Complaint } from '../../types';

export default function ComplaintsRegistry() {
  const [complaints, setComplaints] = useState<Complaint[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('');
  const [priorityFilter, setPriorityFilter] = useState('');
  const [selectedComplaint, setSelectedComplaint] = useState<any | null>(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const [showModal, setShowModal] = useState(false);

  // New complaint form state
  const [newCustId, setNewCustId] = useState('CUST-10482');
  const [newChannel, setNewChannel] = useState('MOBILE_APP');
  const [newNarrative, setNewNarrative] = useState('');
  const [newDetriment, setNewDetriment] = useState<number>(0);

  async function loadData() {
    setLoading(true);
    try {
      const data = await fetchComplaints({
        status: statusFilter || undefined,
        priority: priorityFilter || undefined,
        search: search || undefined
      });
      setComplaints(data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
  }, [statusFilter, priorityFilter]);

  async function handleOpenDetail(id: string) {
    try {
      const detail = await fetchComplaintDetail(id);
      setSelectedComplaint(detail);
    } catch (err) {
      console.error(err);
    }
  }

  async function handleRunPipeline(id: string) {
    setIsProcessing(true);
    try {
      await processComplaint(id);
      await loadData();
      await handleOpenDetail(id);
    } catch (err) {
      console.error(err);
    } finally {
      setIsProcessing(false);
    }
  }

  async function handleCreateComplaint(e: React.FormEvent) {
    e.preventDefault();
    try {
      const created = await submitNewComplaint({
        customerId: newCustId,
        channel: newChannel,
        narrative: newNarrative,
        claimedDetrimentGbp: Number(newDetriment)
      });
      setShowModal(false);
      setNewNarrative('');
      await loadData();
      // Auto run pipeline
      await handleRunPipeline(created.id);
    } catch (err) {
      console.error(err);
    }
  }

  return (
    <div>
      <div className="crb-page-header">
        <div>
          <h1 className="crb-page-title">Complaint Management Registry</h1>
          <p className="crb-page-subtitle">Search, filter, inspect and initiate agentic investigations</p>
        </div>
        <button
          onClick={() => setShowModal(true)}
          style={{ background: '#0f62fe', color: '#fff', border: 'none', padding: '10px 18px', borderRadius: '4px', cursor: 'pointer', fontWeight: 600 }}
        >
          + Submit New Complaint
        </button>
      </div>

      {/* Filter Toolbar */}
      <div className="crb-card-panel" style={{ padding: '14px 20px', display: 'flex', gap: '16px', alignItems: 'center', flexWrap: 'wrap' }}>
        <input
          type="text"
          placeholder="Search by Reference, Customer ID, or keyword..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && loadData()}
          style={{ flex: 1, minWidth: '280px', padding: '8px 12px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '13px' }}
        />

        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
          style={{ padding: '8px 12px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '13px' }}
        >
          <option value="">All Statuses</option>
          <option value="NEW">NEW</option>
          <option value="PENDING_APPROVAL">PENDING_APPROVAL</option>
          <option value="RESOLVED">RESOLVED</option>
          <option value="ESCALATED">ESCALATED</option>
        </select>

        <select
          value={priorityFilter}
          onChange={(e) => setPriorityFilter(e.target.value)}
          style={{ padding: '8px 12px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '13px' }}
        >
          <option value="">All Priorities</option>
          <option value="P1">P1 (4 Hours)</option>
          <option value="P2">P2 (24 Hours)</option>
          <option value="P3">P3 (72 Hours)</option>
        </select>

        <button
          onClick={loadData}
          style={{ background: '#0f172a', color: '#fff', border: 'none', padding: '8px 16px', borderRadius: '4px', cursor: 'pointer', fontSize: '13px' }}
        >
          Apply Filter
        </button>
      </div>

      {/* Complaints Table */}
      <div className="crb-card-panel">
        <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
          <thead>
            <tr style={{ borderBottom: '2px solid #e2e8f0', color: '#475569' }}>
              <th style={{ padding: '10px' }}>Reference</th>
              <th style={{ padding: '10px' }}>Customer</th>
              <th style={{ padding: '10px' }}>Channel</th>
              <th style={{ padding: '10px' }}>Category</th>
              <th style={{ padding: '10px' }}>Priority</th>
              <th style={{ padding: '10px' }}>Vulnerability</th>
              <th style={{ padding: '10px' }}>Status</th>
              <th style={{ padding: '10px' }}>Redress</th>
              <th style={{ padding: '10px' }}>Actions</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr>
                <td colSpan={9} style={{ padding: '30px', textAlign: 'center' }}>Loading complaints...</td>
              </tr>
            ) : complaints.length === 0 ? (
              <tr>
                <td colSpan={9} style={{ padding: '30px', textAlign: 'center' }}>No complaints found matching criteria.</td>
              </tr>
            ) : (
              complaints.slice(0, 50).map((c) => (
                <tr key={c.id} style={{ borderBottom: '1px solid #f1f5f9' }}>
                  <td style={{ padding: '12px 10px', fontWeight: 600 }}>{c.reference_number}</td>
                  <td style={{ padding: '12px 10px' }}>{c.customer_id}</td>
                  <td style={{ padding: '12px 10px', fontSize: '12px', color: '#64748b' }}>{c.channel}</td>
                  <td style={{ padding: '12px 10px' }}>{c.category || 'PENDING'}</td>
                  <td style={{ padding: '12px 10px' }}>
                    <span className={c.priority === 'P1' ? 'badge-p1' : c.priority === 'P2' ? 'badge-p2' : 'badge-p3'}>
                      {c.priority || 'P2'}
                    </span>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    {c.is_vulnerable ? (
                      <span className="badge-vulnerable">⚠️ Vulnerable</span>
                    ) : (
                      <span style={{ color: '#94a3b8' }}>No</span>
                    )}
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <span className={c.status === 'RESOLVED' ? 'badge-status-resolved' : 'badge-status-pending'}>
                      {c.status}
                    </span>
                  </td>
                  <td style={{ padding: '12px 10px', fontWeight: 600 }}>£{(c.recommended_redress || 0).toFixed(2)}</td>
                  <td style={{ padding: '12px 10px', display: 'flex', gap: '6px' }}>
                    <button
                      onClick={() => handleOpenDetail(c.id)}
                      style={{ background: '#f1f5f9', border: '1px solid #cbd5e1', padding: '4px 8px', borderRadius: '4px', cursor: 'pointer', fontSize: '12px' }}
                    >
                      Inspect
                    </button>
                    <Link
                      href={`/agents/monitor?id=${c.id}`}
                      style={{ background: '#0f62fe', color: '#fff', padding: '4px 8px', borderRadius: '4px', textDecoration: 'none', fontSize: '12px' }}
                    >
                      Agent Trace
                    </Link>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      {/* Detail Modal / Drawer */}
      {selectedComplaint && (
        <div style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, background: 'rgba(0,0,0,0.5)', display: 'flex', justifyContent: 'flex-end', zIndex: 2000 }}>
          <div style={{ width: '650px', background: '#fff', height: '100%', overflowY: 'auto', padding: '24px', boxSizing: 'border-box', boxShadow: '-4px 0 12px rgba(0,0,0,0.15)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid #e2e8f0', paddingBottom: '12px', marginBottom: '16px' }}>
              <div>
                <h2 style={{ margin: 0, fontSize: '18px' }}>Complaint {selectedComplaint.reference_number}</h2>
                <div style={{ fontSize: '12px', color: '#64748b' }}>Customer ID: {selectedComplaint.customer_id} | Status: <b>{selectedComplaint.status}</b></div>
              </div>
              <button
                onClick={() => setSelectedComplaint(null)}
                style={{ background: 'transparent', border: 'none', fontSize: '20px', cursor: 'pointer' }}
              >
                ✕
              </button>
            </div>

            <div style={{ marginBottom: '16px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '13px', color: '#475569' }}>Customer Narrative</h4>
              <div style={{ background: '#f8fafc', padding: '12px', borderRadius: '6px', fontSize: '13px', border: '1px solid #e2e8f0' }}>
                {selectedComplaint.narrative}
              </div>
            </div>

            {selectedComplaint.is_vulnerable && (
              <div style={{ background: '#fdf4ff', border: '1px solid #f0abfc', padding: '12px', borderRadius: '6px', marginBottom: '16px' }}>
                <div style={{ fontWeight: 700, color: '#86198f', fontSize: '13px' }}>⚠️ Vulnerable Customer Protocol Active</div>
                <ul style={{ margin: '6px 0 0 16px', padding: 0, fontSize: '12px', color: '#a21caf' }}>
                  {selectedComplaint.vulnerability_reasons?.map((r: string, idx: number) => (
                    <li key={idx}>{r}</li>
                  ))}
                </ul>
              </div>
            )}

            {/* Redress & Guardrails */}
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginBottom: '16px' }}>
              <div style={{ background: '#f1f5f9', padding: '10px', borderRadius: '6px' }}>
                <div style={{ fontSize: '11px', color: '#64748b' }}>Recommended Redress</div>
                <div style={{ fontSize: '20px', fontWeight: 700, color: '#0f172a' }}>£{(selectedComplaint.recommended_redress || 0).toFixed(2)}</div>
              </div>
              <div style={{ background: '#f1f5f9', padding: '10px', borderRadius: '6px' }}>
                <div style={{ fontSize: '11px', color: '#64748b' }}>Priority & SLA</div>
                <div style={{ fontSize: '14px', fontWeight: 700, color: '#0f62fe' }}>{selectedComplaint.priority} ({selectedComplaint.sla_target_hours}h SLA)</div>
              </div>
            </div>

            {/* Generated Customer Letter */}
            {selectedComplaint.customer_letter_text && (
              <div style={{ marginBottom: '16px' }}>
                <h4 style={{ margin: '0 0 6px 0', fontSize: '13px', color: '#475569' }}>Drafted Customer Resolution Letter</h4>
                <pre style={{ background: '#f8fafc', border: '1px solid #cbd5e1', padding: '12px', borderRadius: '6px', fontSize: '11px', whiteSpace: 'pre-wrap', maxHeight: '200px', overflowY: 'auto' }}>
                  {selectedComplaint.customer_letter_text}
                </pre>
              </div>
            )}

            <div style={{ display: 'flex', gap: '10px', marginTop: '20px' }}>
              <button
                onClick={() => handleRunPipeline(selectedComplaint.id)}
                disabled={isProcessing}
                style={{ flex: 1, background: '#0f62fe', color: '#fff', border: 'none', padding: '10px', borderRadius: '4px', cursor: 'pointer', fontWeight: 600 }}
              >
                {isProcessing ? 'Executing 4 Agents...' : '⚡ Re-Run Agent Pipeline'}
              </button>
              <Link
                href={`/agents/monitor?id=${selectedComplaint.id}`}
                style={{ background: '#0f172a', color: '#fff', padding: '10px 16px', borderRadius: '4px', textDecoration: 'none', fontWeight: 600, fontSize: '13px', display: 'flex', alignItems: 'center' }}
              >
                Inspect Telemetry
              </Link>
            </div>
          </div>
        </div>
      )}

      {/* Submit New Complaint Modal */}
      {showModal && (
        <div style={{ position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, background: 'rgba(0,0,0,0.5)', display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 2000 }}>
          <div style={{ width: '500px', background: '#fff', padding: '24px', borderRadius: '8px', boxShadow: '0 4px 20px rgba(0,0,0,0.2)' }}>
            <h2 style={{ margin: '0 0 16px 0', fontSize: '18px' }}>Lodge New Customer Complaint</h2>
            <form onSubmit={handleCreateComplaint}>
              <div style={{ marginBottom: '12px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>Customer ID</label>
                <input
                  type="text"
                  value={newCustId}
                  onChange={(e) => setNewCustId(e.target.value)}
                  style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #cbd5e1', boxSizing: 'border-box' }}
                  required
                />
              </div>

              <div style={{ marginBottom: '12px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>Intake Channel</label>
                <select
                  value={newChannel}
                  onChange={(e) => setNewChannel(e.target.value)}
                  style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #cbd5e1', boxSizing: 'border-box' }}
                >
                  <option value="MOBILE_APP">Mobile App</option>
                  <option value="CALL_CENTRE">Call Centre</option>
                  <option value="BRANCH">Branch</option>
                  <option value="EMAIL">Email</option>
                  <option value="SOCIAL_MEDIA">Social Media</option>
                </select>
              </div>

              <div style={{ marginBottom: '12px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>Customer Narrative</label>
                <textarea
                  rows={4}
                  value={newNarrative}
                  onChange={(e) => setNewNarrative(e.target.value)}
                  placeholder="Describe customer complaint details..."
                  style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #cbd5e1', boxSizing: 'border-box' }}
                  required
                />
              </div>

              <div style={{ marginBottom: '16px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>Claimed Detriment (£)</label>
                <input
                  type="number"
                  step="0.01"
                  value={newDetriment}
                  onChange={(e) => setNewDetriment(Number(e.target.value))}
                  style={{ width: '100%', padding: '8px', borderRadius: '4px', border: '1px solid #cbd5e1', boxSizing: 'border-box' }}
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
                <button
                  type="button"
                  onClick={() => setShowModal(false)}
                  style={{ background: '#f1f5f9', border: '1px solid #cbd5e1', padding: '8px 16px', borderRadius: '4px', cursor: 'pointer' }}
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  style={{ background: '#0f62fe', color: '#fff', border: 'none', padding: '8px 16px', borderRadius: '4px', cursor: 'pointer', fontWeight: 600 }}
                >
                  Lodge & Initiate Agents
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}
