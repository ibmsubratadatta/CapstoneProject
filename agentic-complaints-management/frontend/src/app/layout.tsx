import React from 'react';
import HeaderNav from '../components/HeaderNav';
import '../styles/globals.scss';

export const metadata = {
  title: 'Clearview Retail Bank – Agentic Complaints Management',
  description: 'Enterprise AI Agent Complaints Management Solution for Clearview Retail Bank plc',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="crb-app-container">
          <HeaderNav />
          <main className="crb-main-content">{children}</main>
        </div>
      </body>
    </html>
  );
}
