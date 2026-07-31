'use client';

import React from 'react';
import { LucideIcon } from 'lucide-react';

interface MetricCardProps {
  title: string;
  value: string | number;
  change?: string;
  isPositive?: boolean;
  icon: LucideIcon;
  subtitle?: string;
}

export default function MetricCard({ title, value, change, isPositive = true, icon: Icon, subtitle }: MetricCardProps) {
  return (
    <div className="glass-card p-4 rounded-2xl border border-emerald-500/15 flex items-center justify-between">
      <div className="space-y-1">
        <p className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">{title}</p>
        <div className="flex items-baseline gap-2">
          <span className="text-2xl font-extrabold text-white tracking-tight">{value}</span>
          {change && (
            <span className={`text-xs font-bold px-1.5 py-0.5 rounded-full ${isPositive ? 'bg-emerald-500/20 text-emerald-400' : 'bg-rose-500/20 text-rose-400'}`}>
              {change}
            </span>
          )}
        </div>
        {subtitle && <p className="text-[10px] text-slate-500">{subtitle}</p>}
      </div>
      <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-emerald-500/20 to-teal-500/10 border border-emerald-500/20 flex items-center justify-center text-emerald-400">
        <Icon className="w-5 h-5" />
      </div>
    </div>
  );
}
