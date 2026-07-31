-- Migration: Add user_id column and user-scoped RLS policies to dataset_runs

-- 1. Add user_id column referencing auth.users(id)
ALTER TABLE public.dataset_runs
ADD COLUMN IF NOT EXISTS user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE;

-- 2. Create index on user_id for RLS performance
CREATE INDEX IF NOT EXISTS idx_dataset_runs_user_id ON public.dataset_runs(user_id);

-- 3. Enable RLS
ALTER TABLE public.dataset_runs ENABLE ROW LEVEL SECURITY;

-- 4. Drop existing permissive policies if present
DROP POLICY IF EXISTS "Allow public read access to dataset_runs" ON public.dataset_runs;
DROP POLICY IF EXISTS "Allow authenticated insert to dataset_runs" ON public.dataset_runs;
DROP POLICY IF EXISTS "users can view own dataset runs" ON public.dataset_runs;
DROP POLICY IF EXISTS "users can insert own dataset runs" ON public.dataset_runs;
DROP POLICY IF EXISTS "users can update own dataset runs" ON public.dataset_runs;
DROP POLICY IF EXISTS "users can delete own dataset runs" ON public.dataset_runs;

-- 5. Create user-scoped RLS policies
CREATE POLICY "users can view own dataset runs"
    ON public.dataset_runs
    FOR SELECT TO authenticated
    USING (user_id = (SELECT auth.uid()));

CREATE POLICY "users can insert own dataset runs"
    ON public.dataset_runs
    FOR INSERT TO authenticated
    WITH CHECK (user_id = (SELECT auth.uid()));

CREATE POLICY "users can update own dataset runs"
    ON public.dataset_runs
    FOR UPDATE TO authenticated
    USING (user_id = (SELECT auth.uid()))
    WITH CHECK (user_id = (SELECT auth.uid()));

CREATE POLICY "users can delete own dataset runs"
    ON public.dataset_runs
    FOR DELETE TO authenticated
    USING (user_id = (SELECT auth.uid()));

-- 6. SQL Privileges
GRANT USAGE ON SCHEMA public TO anon, authenticated;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.dataset_runs TO authenticated;
