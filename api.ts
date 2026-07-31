import { DatasetProfile, ChatMessage, Report, HistoryItem } from '@/types';

const API_BASE = process.env.NEXT_PUBLIC_API_URL || '/api';

function getAuthHeaders(userId?: string): Record<string, string> {
  const headers: Record<string, string> = {};
  if (userId) {
    headers['X-User-Id'] = userId;
  }
  return headers;
}

export async function uploadDataset(file: File, userId?: string): Promise<DatasetProfile> {
  const formData = new FormData();
  formData.append('file', file);

  const res = await fetch(`${API_BASE}/upload`, {
    method: 'POST',
    headers: getAuthHeaders(userId),
    body: formData,
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Failed to upload dataset' }));
    throw new Error(err.detail || 'Upload failed');
  }

  return res.json();
}

export async function fetchSampleDataset(userId?: string): Promise<DatasetProfile> {
  const res = await fetch(`${API_BASE}/sample-dataset`, {
    headers: getAuthHeaders(userId),
  });
  if (!res.ok) throw new Error('Failed to load sample dataset');
  return res.json();
}

export async function fetchDatasetProfile(datasetId: string): Promise<DatasetProfile> {
  const res = await fetch(`${API_BASE}/profile/${datasetId}`);
  if (!res.ok) throw new Error('Failed to fetch dataset profile');
  return res.json();
}

export async function fetchCorrelations(datasetId: string) {
  const res = await fetch(`${API_BASE}/analyze/correlation/${datasetId}`);
  if (!res.ok) throw new Error('Failed to fetch correlations');
  return res.json();
}

export async function fetchOutliers(datasetId: string) {
  const res = await fetch(`${API_BASE}/analyze/outliers/${datasetId}`);
  if (!res.ok) throw new Error('Failed to fetch outliers');
  return res.json();
}

export async function queryAiAssistant(datasetId: string, question: string) {
  const res = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ dataset_id: datasetId, question }),
  });
  if (!res.ok) throw new Error('Failed to communicate with AI Assistant');
  return res.json();
}

export async function generateReport(datasetId: string, title?: string): Promise<Report> {
  const res = await fetch(`${API_BASE}/reports/generate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ dataset_id: datasetId, title }),
  });
  if (!res.ok) throw new Error('Failed to generate executive report');
  return res.json();
}

export async function fetchHistory(userId?: string): Promise<HistoryItem[]> {
  const url = userId ? `${API_BASE}/history?user_id=${encodeURIComponent(userId)}` : `${API_BASE}/history`;
  const res = await fetch(url, {
    headers: getAuthHeaders(userId),
  });
  if (!res.ok) return [];
  return res.json();
}

export async function fetchComparison(datasetIdA: string, datasetIdB: string) {
  const res = await fetch(`${API_BASE}/compare`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ dataset_id_a: datasetIdA, dataset_id_b: datasetIdB }),
  });
  if (!res.ok) throw new Error('Failed to compare datasets');
  return res.json();
}
