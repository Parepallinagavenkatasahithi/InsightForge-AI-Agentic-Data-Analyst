import type { DatasetMeta, DatasetProfile, AnalysisResponse, AnomalyResponse, ForecastResponse } from '../types';

const API_BASE = '/api';

async function parseErrorMessage(res: Response, fallback: string): Promise<string> {
  try {
    const contentType = res.headers.get('content-type') || '';
    if (contentType.includes('application/json')) {
      const data = await res.json();
      if (data && typeof data.detail === 'string') return data.detail;
    }
    const text = await res.text();
    if (text) return text.slice(0, 200);
  } catch {
    // Fall back to default message
  }
  return fallback;
}

export const api = {
  async listDatasets(): Promise<DatasetMeta[]> {
    const res = await fetch(`${API_BASE}/datasets`);
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Failed to fetch datasets'));
    return res.json();
  },

  async uploadDataset(file: File): Promise<{ dataset_id: string; profile: DatasetProfile; message: string }> {
    const formData = new FormData();
    formData.append('file', file);
    const res = await fetch(`${API_BASE}/datasets/upload`, { method: 'POST', body: formData });
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Upload failed'));
    return res.json();
  },

  async getProfile(datasetId: string): Promise<DatasetProfile> {
    const res = await fetch(`${API_BASE}/datasets/${datasetId}/profile`);
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Failed to fetch dataset profile'));
    return res.json();
  },

  async analyze(query: string, datasetIds: string[], conversationId: string = 'default'): Promise<AnalysisResponse> {
    const res = await fetch(`${API_BASE}/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query, dataset_ids: datasetIds, conversation_id: conversationId }),
    });
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Analysis request failed'));
    return res.json();
  },

  async detectAnomalies(datasetId: string, method: string = 'iqr'): Promise<AnomalyResponse> {
    const res = await fetch(`${API_BASE}/anomalies`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ dataset_id: datasetId, method }),
    });
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Failed to detect anomalies'));
    return res.json();
  },

  async generateForecast(datasetId: string, targetCol: string, dateCol: string): Promise<ForecastResponse> {
    const res = await fetch(`${API_BASE}/forecast`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ dataset_id: datasetId, target_column: targetCol, date_column: dateCol, periods: 6 }),
    });
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Forecasting failed'));
    return res.json();
  },

  async downloadReport(datasetId: string, query: string, responseData: AnalysisResponse): Promise<void> {
    const res = await fetch(`${API_BASE}/report`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ dataset_id: datasetId, query, response_data: responseData }),
    });
    if (!res.ok) throw new Error(await parseErrorMessage(res, 'Report generation failed'));
    const htmlText = await res.text();
    const blob = new Blob([htmlText], { type: 'text/html' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `InsightForge_Report_${datasetId}.html`;
    a.click();
    URL.revokeObjectURL(url);
  },
};
