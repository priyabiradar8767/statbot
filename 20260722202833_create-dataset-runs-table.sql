-- Migration: Create dataset_runs table with sample data for InsightPilot AI

CREATE TABLE IF NOT EXISTS public.dataset_runs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    dataset_id VARCHAR(64) UNIQUE NOT NULL,
    filename VARCHAR(255) NOT NULL,
    row_count INT NOT NULL DEFAULT 0,
    column_count INT NOT NULL DEFAULT 0,
    quality_score NUMERIC(5, 2) NOT NULL DEFAULT 100.0,
    executive_overview TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Enable Row Level Security (RLS) and grant standard privileges
ALTER TABLE public.dataset_runs ENABLE ROW LEVEL SECURITY;

GRANT ALL ON public.dataset_runs TO anon, authenticated;

CREATE POLICY "Allow public read access to dataset_runs"
    ON public.dataset_runs
    FOR SELECT
    USING (true);

CREATE POLICY "Allow authenticated insert to dataset_runs"
    ON public.dataset_runs
    FOR INSERT
    WITH CHECK (true);

-- Insert initial sample analytics datasets into public.dataset_runs
INSERT INTO public.dataset_runs (dataset_id, filename, row_count, column_count, quality_score, executive_overview)
VALUES
('ds_sample_sales', 'Global_Enterprise_Sales_2026.csv', 150, 8, 100.0, 'Dataset contains 150 rows and 8 columns across Enterprise Software and AI Subscriptions.'),
('ds_sample_q1', 'Q1_Financial_Performance_2026.xlsx', 420, 12, 95.5, 'Quarterly financial metrics covering revenue, churn risk, and operating expenditure.'),
('ds_sample_churn', 'Customer_Churn_Retention_2026.csv', 890, 15, 92.0, 'Customer analytics tracking satisfaction index, renewals, and lifetime value.')
ON CONFLICT (dataset_id) DO NOTHING;
