'use client';

import React, { useEffect, useState } from 'react';
import { fetchAuditEvents } from '../../services/api';
import { AuditEvent } from '../../types';

export default function AuditTrailPage() {
  const [events, setEvents] = useState<AuditEvent[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedEvent, setSelectedEvent] = useState<AuditEvent | null>(null);
  const [filterType, setFilterType] = useState('');

  async function loadAudit() {
    setLoading(true);
    try {
      const data = await fetchAuditEvents();
      setEvents(data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadAudit();
  }, []);

  const filtered = filterType ? events.filter(e => e.event_type === filterType) : events;

  return (
    <div>
      <div className="crb-page-header">
        <div>
          <h1 className="crb-page-title">Compliance Audit Trail &amp; Regulatory Ledger</h1>
          <p className="crb-page-subtitle">Immutable chronological log of all agent executions, MCP tool queries, policy decisions, and supervisor overrides</p>
        </div>
        <div style={{ display: 'flex', gap: '8px' }}>
          <button
            onClick={() => {
              const dataStr = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(events, null, 2));
              const downloadAnchor = document.createElement('a');
              downloadAnchor.setAttribute('href', dataStr);
              downloadAnchor.setAttribute('download', 'Clearview_Audit_Package.json');
              document.body.appendChild(downloadAnchor);
              downloadAnchor.click();
              downloadAnchor.remove();
            }}
            style={{ background: '#0f172a', color: '#fff', border: 'none', padding: '8px 16px', borderRadius: '4px', cursor: 'pointer', fontWeight: 600, fontSize: '13px' }}
          >
            📥 Export Audit Package (JSON)
          </button>
        </div>
      </div>

      {/* Filter Row */}
      <div className="crb-card-panel" style={{ padding: '12px 20px', display: 'flex', gap: '14px', alignItems: 'center' }}>
        <span style={{ fontSize: '13px', fontWeight: 600, color: '#475569' }}>Filter by Event Type:</span>
        <select
          value={filterType}
          onChange={(e) => setFilterType(e.target.value)}
          style={{ padding: '6px 12px', borderRadius: '4px', border: '1px solid #cbd5e1', fontSize: '13px' }}
        >
          <option value="">All Event Types</option>
          <option value="COMPLAINT_SUBMITTED">COMPLAINT_SUBMITTED</option>
          <option value="TRIAGE_COMPLETED">TRIAGE_COMPLETED</option>
          <option value="EVIDENCE_HARVESTED">EVIDENCE_HARVESTED</option>
          <option value="POLICY_EVALUATED">POLICY_EVALUATED</option>
          <option value="DRAFT_GENERATED">DRAFT_GENERATED</option>
          <option value="GUARDRAIL_TRIGGERED">GUARDRAIL_TRIGGERED</option>
          <option value="SUPERVISOR_DECISION">SUPERVISOR_DECISION</option>
          <option value="CUSTOMER_DISPATCHED">CUSTOMER_DISPATCHED</option>
        </select>
        <span style={{ fontSize: '12px', color: '#64748b' }}>Showing {filtered.length} audit entries</span>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1.4fr 1fr', gap: '20px' }}>
        {/* Events Table */}
        <div className="crb-card-panel">
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '12px' }}>
            <thead>
              <tr style={{ borderBottom: '2px solid #e2e8f0', color: '#475569' }}>
                <th style={{ padding: '8px' }}>Timestamp</th>
                <th style={{ padding: '8px' }}>Complaint ID</th>
                <th style={{ padding: '8px' }}>Event Type</th>
                <th style={{ padding: '8px' }}>Actor</th>
                <th style={{ padding: '8px' }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {loading ? (
                <tr>
                  <td colSpan={5} style={{ padding: '24px', textAlign: 'center' }}>Loading audit records...</td>
                </tr>
              ) : (
                filtered.slice(0, 40).map((ev) => {
                  const isSelected = selectedEvent?.id === ev.id;
                  return (
                    <tr
                      key={ev.id}
                      onClick={() => setSelectedEvent(ev)}
                      style={{
                        borderBottom: '1px solid #f1f5f9',
                        background: isSelected ? '#eff6ff' : 'transparent',
                        cursor: 'pointer'
                      }}
                    >
                      <td style={{ padding: '10px 8px', color: '#64748b', fontSize: '11px' }}>
                        {new Date(ev.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' })}
                      </td>
                      <td style={{ padding: '10px 8px', fontWeight: 600 }}>{ev.complaint_id}</td>
                      <td style={{ padding: '10px 8px' }}>
                        <span style={{
                          background: ev.event_type.includes('GUARDRAIL') ? '#fee2e2' : ev.event_type.includes('SUPERVISOR') ? '#fef3c7' : '#e0e7ff',
                          color: ev.event_type.includes('GUARDRAIL') ? '#991b1b' : ev.event_type.includes('SUPERVISOR') ? '#92400e' : '#3730a3',
                          padding: '2px 6px',
                          borderRadius: '4px',
                          fontSize: '10px',
                          fontWeight: 700
                        }}>
                          {ev.event_type}
                        </span>
                      </td>
                      <td style={{ padding: '10px 8px', color: '#334155' }}>{ev.actor}</td>
                      <td style={{ padding: '10px 8px', maxWidth: '250px', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                        {ev.action_taken}
                      </td>
                    </tr>
                  );
                })
              )}
            </tbody>
          </table>
        </div>

        {/* Selected Event Cryptographic Inspector */}
        <div className="crb-card-panel">
          <h3 style={{ margin: '0 0 12px 0', fontSize: '14px', fontWeight: 600 }}>
            🔍 Cryptographic Event Inspector
          </h3>

          {selectedEvent ? (
            <div>
              <div style={{ marginBottom: '12px' }}>
                <div style={{ fontSize: '11px', color: '#64748b' }}>Event ID:</div>
                <div style={{ fontWeight: 700, fontSize: '13px' }}>{selectedEvent.id}</div>
              </div>

              <div style={{ marginBottom: '12px' }}>
                <div style={{ fontSize: '11px', color: '#64748b' }}>SHA-256 Integrity Hash:</div>
                <code style={{ fontSize: '11px', background: '#0f172a', color: '#38bdf8', padding: '4px 8px', borderRadius: '4px', display: 'block', wordBreak: 'break-all' }}>
                  {selectedEvent.integrity_hash}
                </code>
              </div>

              <div style={{ marginBottom: '12px' }}>
                <div style={{ fontSize: '11px', color: '#64748b' }}>Action Taken:</div>
                <div style={{ fontSize: '12px', background: '#f8fafc', padding: '8px', borderRadius: '4px', border: '1px solid #e2e8f0' }}>
                  {selectedEvent.action_taken}
                </div>
              </div>

              <div>
                <div style={{ fontSize: '11px', color: '#64748b', marginBottom: '4px' }}>Payload Snapshot:</div>
                <pre style={{ background: '#0f172a', color: '#4ade80', padding: '10px', borderRadius: '6px', fontSize: '11px', maxHeight: '350px', overflowY: 'auto' }}>
                  {JSON.stringify(selectedEvent.payload_snapshot, null, 2)}
                </pre>
              </div>
            </div>
          ) : (
            <div style={{ padding: '30px', textAlign: 'center', color: '#64748b', fontSize: '13px' }}>
              Select an audit event from the table on the left to inspect its cryptographic SHA-256 integrity hash and payload snapshot.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
