'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

export default function HeaderNav() {
  const pathname = usePathname();

  const navItems = [
    { label: '📊 Dashboard', href: '/' },
    { label: '📁 Complaints Registry', href: '/complaints' },
    { label: '🤖 Agent Monitor', href: '/agents/monitor' },
    { label: '👤 Human Review (HITL)', href: '/review' },
    { label: '📜 Audit Trail', href: '/audit' },
  ];

  return (
    <header className="crb-navbar">
      <div className="crb-brand">
        <span style={{ fontSize: '20px' }}>🏛️</span>
        <span>Clearview Retail Bank</span>
        <span className="crb-brand-badge">Agentic AI Platform</span>
      </div>

      <nav className="crb-nav-links">
        {navItems.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`crb-nav-link ${isActive ? 'active' : ''}`}
            >
              {item.label}
            </Link>
          );
        })}
      </nav>

      <div style={{ display: 'flex', alignItems: 'center', gap: '16px', fontSize: '13px' }}>
        <span style={{ color: '#94a3b8' }}>UK FCA DISP Regulated</span>
        <span style={{ background: '#334155', padding: '4px 10px', borderRadius: '14px', color: '#f8fafc', fontWeight: 600 }}>
          Supervisor: SUP-7701
        </span>
      </div>
    </header>
  );
}
