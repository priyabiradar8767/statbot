'use client';

import React, { createContext, useContext, useEffect, useState } from 'react';
import { insforge } from '@/lib/insforge';

export interface AuthUser {
  id: string;
  email: string;
  name?: string;
  avatar_url?: string;
  profile?: Record<string, any>;
}

interface AuthContextType {
  user: AuthUser | null;
  loading: boolean;
  signInWithEmail: (email: string, password: string) => Promise<void>;
  signUpWithEmail: (email: string, password: string, name: string) => Promise<any>;
  verifyEmailCode: (email: string, otp: string) => Promise<any>;
  signInWithGoogle: () => Promise<void>;
  signOut: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType>({
  user: null,
  loading: true,
  signInWithEmail: async () => {},
  signUpWithEmail: async () => {},
  verifyEmailCode: async () => {},
  signInWithGoogle: async () => {},
  signOut: async () => {},
});

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<AuthUser | null>(null);
  const [loading, setLoading] = useState(true);

  const checkUser = async () => {
    try {
      const { data, error } = await insforge.auth.getCurrentUser();
      if (!error && data?.user) {
        setUser({
          id: data.user.id,
          email: data.user.email || '',
          name: data.user.profile?.name || data.user.email?.split('@')[0] || 'User',
          avatar_url: data.user.profile?.avatar_url,
          profile: data.user.profile || undefined,
        });
      } else {
        setUser(null);
      }
    } catch (e) {
      setUser(null);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void checkUser();
  }, []);

  const signInWithEmail = async (email: string, password: string) => {
    const { data, error } = await insforge.auth.signInWithPassword({ email, password });
    if (error) {
      throw new Error(error.message || 'Sign in failed');
    }
    if (data?.user) {
      setUser({
        id: data.user.id,
        email: data.user.email || '',
        name: data.user.profile?.name || data.user.email?.split('@')[0] || 'User',
        avatar_url: data.user.profile?.avatar_url,
        profile: data.user.profile || undefined,
      });
    }
  };

  const signUpWithEmail = async (email: string, password: string, name: string) => {
    const { data, error } = await insforge.auth.signUp({
      email,
      password,
      name,
      redirectTo: typeof window !== 'undefined' ? `${window.location.origin}/dashboard` : undefined,
    });
    if (error) {
      throw new Error(error.message || 'Sign up failed');
    }
    if (data?.accessToken && data?.user) {
      setUser({
        id: data.user.id,
        email: data.user.email || '',
        name: data.user.profile?.name || name || 'User',
        avatar_url: data.user.profile?.avatar_url,
        profile: data.user.profile || undefined,
      });
    }
    return data;
  };

  const verifyEmailCode = async (email: string, otp: string) => {
    const { data, error } = await insforge.auth.verifyEmail({ email, otp });
    if (error) {
      throw new Error(error.message || 'Verification failed');
    }
    if (data?.user) {
      setUser({
        id: data.user.id,
        email: data.user.email || '',
        name: data.user.profile?.name || email.split('@')[0] || 'User',
        avatar_url: data.user.profile?.avatar_url,
        profile: data.user.profile || undefined,
      });
    }
    return data;
  };

  const signInWithGoogle = async () => {
    const redirectUrl = typeof window !== 'undefined' ? `${window.location.origin}/dashboard` : 'http://localhost:3000/dashboard';
    const { error } = await insforge.auth.signInWithOAuth('google', {
      redirectTo: redirectUrl,
    });
    if (error) {
      throw new Error(error.message || 'Google sign in failed');
    }
  };

  const signOut = async () => {
    await insforge.auth.signOut();
    setUser(null);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        signInWithEmail,
        signUpWithEmail,
        verifyEmailCode,
        signInWithGoogle,
        signOut,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}
