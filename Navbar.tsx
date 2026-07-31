'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { Compass, Sparkles, Database, Sun, Moon, ArrowRight, LogOut, User, LogIn } from 'lucide-react';
import { useAppStore } from '@/store/useStore';
import { useAuth } from '@/context/AuthContext';
import { fetchSampleDataset } from '@/lib/api';
import AuthModal from '@/components/AuthModal';

export default function Navbar() {
  const { activeDataset, setActiveDataset, theme, toggleTheme, setIsUploading } = useAppStore();
  const { user, signOut, loading } = useAuth();
  const [authModalOpen, setAuthModalOpen] = useState(false);
  const [authTab, setAuthTab] = useState<'signin' | 'signup'>('signin');

  const handleDemoClick = async () => {
    try {
      setIsUploading(true);
      const demoData = await fetchSampleDataset();
      setActiveDataset(demoData);
    } catch (e) {
      console.error(e);
    } finally {
      setIsUploading(false);
    }
  };

  const openSignIn = () => {
    setAuthTab('signin');
    setAuthModalOpen(true);
  };

  const openSignUp = () => {
    setAuthTab('signup');
    setAuthModalOpen(true);
  };

  return (
    <>
      <header className="sticky top-0 z-50 w-full glass-panel border-b border-emerald-500/10 px-6 py-3.5 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <Link href="/" className="flex items-center gap-2.5 group">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-emerald-600 to-teal-400 flex items-center justify-center shadow-lg shadow-emerald-500/20 group-hover:scale-105 transition-transform">
              <Compass className="w-5 h-5 text-slate-950 font-bold" />
            </div>
            <div>
              <span className="text-lg font-bold tracking-tight text-white flex items-center gap-1.5">
                InsightPilot <span className="text-emerald-400 font-extrabold text-sm uppercase tracking-widest bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">AI</span>
              </span>
            </div>
          </Link>

          {activeDataset && (
            <div className="hidden md:flex items-center gap-2 bg-slate-900/80 border border-emerald-500/20 px-3 py-1 rounded-full text-xs text-slate-300">
              <Database className="w-3.5 h-3.5 text-emerald-400" />
              <span className="font-medium text-emerald-300 truncate max-w-[140px]">{activeDataset.filename}</span>
              <span className="text-slate-500">({activeDataset.row_count.toLocaleString()} rows)</span>
            </div>
          )}
        </div>

        <div className="flex items-center gap-3">
          <button
            onClick={handleDemoClick}
            className="hidden sm:flex items-center gap-2 bg-emerald-500/10 hover:bg-emerald-500/20 border border-emerald-500/30 text-emerald-300 px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all"
          >
            <Sparkles className="w-3.5 h-3.5 text-emerald-400 animate-pulse" />
            Load Demo Dataset
          </button>

          <button
            onClick={toggleTheme}
            className="p-2 rounded-lg bg-slate-900/60 hover:bg-slate-800 border border-slate-800 text-slate-400 hover:text-white transition-colors"
            title="Toggle Theme"
          >
            {theme === 'dark' ? <Sun className="w-4 h-4 text-amber-400" /> : <Moon className="w-4 h-4 text-emerald-400" />}
          </button>

          {loading ? (
            <div className="w-8 h-8 rounded-xl bg-slate-800 animate-pulse" />
          ) : user ? (
            <div className="flex items-center gap-2">
              <div className="flex items-center gap-2 bg-slate-900/80 border border-emerald-500/20 px-3 py-1.5 rounded-xl">
                <div className="w-6 h-6 rounded-lg bg-emerald-500/20 text-emerald-400 font-bold flex items-center justify-center text-xs border border-emerald-500/30">
                  {user.name?.[0]?.toUpperCase() || <User className="w-3.5 h-3.5" />}
                </div>
                <span className="text-xs font-semibold text-white max-w-[100px] truncate">{user.name}</span>
              </div>

              <button
                onClick={signOut}
                className="p-2 rounded-xl bg-slate-900/60 hover:bg-rose-500/20 border border-slate-800 hover:border-rose-500/30 text-slate-400 hover:text-rose-400 transition-colors"
                title="Sign Out"
              >
                <LogOut className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <div className="flex items-center gap-2">
              <button
                onClick={openSignIn}
                className="flex items-center gap-1.5 bg-slate-900/80 hover:bg-slate-800 border border-slate-700 text-slate-200 px-3 py-1.5 rounded-xl text-xs font-bold transition-all"
              >
                <LogIn className="w-3.5 h-3.5 text-emerald-400" />
                Sign In
              </button>

              <button
                onClick={openSignUp}
                className="hidden sm:flex items-center gap-1.5 bg-emerald-500 hover:bg-emerald-400 text-slate-950 px-3.5 py-1.5 rounded-xl text-xs font-extrabold shadow-md shadow-emerald-500/20 transition-all"
              >
                Sign Up
              </button>
            </div>
          )}

          <Link
            href="/workspace"
            className="flex items-center gap-2 bg-emerald-500 hover:bg-emerald-400 text-slate-950 px-4 py-1.5 rounded-lg text-xs font-bold shadow-md shadow-emerald-500/20 transition-all hover:scale-102"
          >
            Upload Data
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>
      </header>

      <AuthModal
        isOpen={authModalOpen}
        onClose={() => setAuthModalOpen(false)}
        defaultTab={authTab}
      />
    </>
  );
}
