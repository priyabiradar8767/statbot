'use client';

import React from 'react';

interface GlassCardProps {
  children: React.ReactNode;
  className?: string;
  glow?: boolean;
}

export default function GlassCard({ children, className = '', glow = false }: GlassCardProps) {
  return (
    <div
      className={`glass-card p-5 rounded-2xl ${glow ? 'emerald-glow' : ''} ${className}`}
    >
      {children}
    </div>
  );
}
