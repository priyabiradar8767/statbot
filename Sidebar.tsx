'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { LayoutDashboard, Database, Bot, FileText, History, Settings, Scale, Sparkles } from 'lucide-react';
import { useAppStore } from '@/store/useStore';

export default function Sidebar() {
  const pathname = usePathname();
  const { activeDataset } = useAppStore();

  const navItems = [
    { name: 'Dashboard', href: '/dashboard', icon: LayoutDashboard },
    { name: 'Workspace', href: '/workspace', icon: Database, badge: activeDataset ? 'Active' : undefined },
    { name: 'AI Assistant', href: '/chat', icon: Bot },
    { name: 'Compare Data', href: '/compare', icon: Scale },
    { name: 'Executive Reports', href: '/reports', icon: FileText },
    { name: 'History Archive', href: '/history', icon: History },
    { name: 'Settings', href: '/settings', icon: Settings },
  ];

  return (
    <aside className="w-64 glass-panel border-r border-emerald-500/10 min-h-[calc(100vh-61px)] p-4 flex flex-col justify-between hidden md:flex">
      <div className="space-y-1.5">
        <p className="px-3 text-[10px] font-bold text-slate-500 uppercase tracking-wider mb-2">Navigation</p>
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center justify-between px-3.5 py-2.5 rounded-xl text-xs font-semibold transition-all ${
                isActive
                  ? 'bg-gradient-to-r from-emerald-500/20 to-teal-500/10 border border-emerald-500/30 text-emerald-300 shadow-sm'
                  : 'text-slate-400 hover:text-white hover:bg-slate-900/60'
              }`}
            >
              <div className="flex items-center gap-3">
                <Icon className={`w-4 h-4 ${isActive ? 'text-emerald-400' : 'text-slate-400'}`} />
                <span>{item.name}</span>
              </div>
              {item.badge && (
                <span className="text-[10px] bg-emerald-500/20 text-emerald-300 font-bold px-1.5 py-0.5 rounded-full border border-emerald-500/30">
                  {item.badge}
                </span>
              )}
            </Link>
          );
        })}
      </div>

      <div className="p-3.5 rounded-2xl glass-card border border-emerald-500/20 space-y-2">
        <div className="flex items-center gap-2 text-emerald-400 font-bold text-xs">
          <Sparkles className="w-4 h-4" />
          <span>InsightPilot Pro</span>
        </div>
        <p className="text-[11px] text-slate-400 leading-relaxed">
          AI Profiling, Outlier Z-score engine & Plotly chart export enabled.
        </p>
      </div>
    </aside>
  );
}
