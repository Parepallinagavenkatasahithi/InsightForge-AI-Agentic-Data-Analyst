import React, { useState, useEffect } from 'react';
import { Sidebar } from './components/Sidebar';
import { KPIOverview } from './components/KPIOverview';
import { SuggestedQuestions } from './components/SuggestedQuestions';
import { AIAnalystPanel } from './components/AIAnalystPanel';
import { UploadModal } from './components/UploadModal';
import { DataQualityModal } from './components/DataQualityModal';
import { AnomalyModal } from './components/AnomalyModal';
import type { DatasetMeta, DatasetProfile, AnalysisResponse } from './types';
import { api } from './services/api';

export const App: React.FC = () => {
  const [datasets, setDatasets] = useState<DatasetMeta[]>([]);
  const [selectedDatasetIds, setSelectedDatasetIds] = useState<string[]>([]);
  const [activeProfile, setActiveProfile] = useState<DatasetProfile | null>(null);

  const [analysisResponse, setAnalysisResponse] = useState<AnalysisResponse | null>(null);
  const [analyzing, setAnalyzing] = useState(false);
  const [lastQuery, setLastQuery] = useState('');

  // Modals
  const [isUploadOpen, setIsUploadOpen] = useState(false);
  const [isQualityOpen, setIsQualityOpen] = useState(false);
  const [isAnomalyOpen, setIsAnomalyOpen] = useState(false);

  useEffect(() => {
    loadDatasets();
  }, []);

  const loadDatasets = async () => {
    try {
      const list = await api.listDatasets();
      setDatasets(list);
      if (list.length > 0 && selectedDatasetIds.length === 0) {
        setSelectedDatasetIds([list[0].dataset_id]);
        fetchProfile(list[0].dataset_id);
      }
    } catch (err) {
      console.error('Failed to load datasets:', err);
    }
  };

  const fetchProfile = async (id: string) => {
    try {
      const prof = await api.getProfile(id);
      setActiveProfile(prof);
    } catch (err) {
      console.error(err);
    }
  };

  const handleToggleDataset = (id: string) => {
    if (selectedDatasetIds.includes(id)) {
      if (selectedDatasetIds.length > 1) {
        const updated = selectedDatasetIds.filter((d) => d !== id);
        setSelectedDatasetIds(updated);
        fetchProfile(updated[0]);
      }
    } else {
      const updated = [...selectedDatasetIds, id];
      setSelectedDatasetIds(updated);
      fetchProfile(id);
    }
  };

  const handleAnalyze = async (query: string) => {
    if (selectedDatasetIds.length === 0) return;
    setAnalyzing(true);
    setLastQuery(query);
    try {
      const res = await api.analyze(query, selectedDatasetIds);
      setAnalysisResponse(res);
    } catch (err: any) {
      console.error(err);
      alert(`Analysis error: ${err.message}`);
    } finally {
      setAnalyzing(false);
    }
  };

  const handleDownloadReport = async () => {
    if (!analysisResponse || selectedDatasetIds.length === 0) return;
    try {
      await api.downloadReport(selectedDatasetIds[0], lastQuery, analysisResponse);
    } catch (err: any) {
      alert(`Report download error: ${err.message}`);
    }
  };

  return (
    <div className="flex h-screen bg-dark-bg text-slate-100 overflow-hidden font-sans">
      {/* Sidebar Navigation */}
      <Sidebar
        datasets={datasets}
        selectedDatasetIds={selectedDatasetIds}
        activeProfile={activeProfile}
        onToggleDataset={handleToggleDataset}
        onOpenUpload={() => setIsUploadOpen(true)}
        onOpenQualityModal={() => setIsQualityOpen(true)}
        onOpenAnomalyModal={() => setIsAnomalyOpen(true)}
      />

      {/* Main Content Area */}
      <main className="flex-1 overflow-y-auto p-8">
        <div className="max-w-7xl mx-auto space-y-6">
          {/* Header Bar */}
          <div className="flex items-center justify-between border-b border-dark-border pb-5">
            <div>
              <h1 className="text-2xl font-extrabold text-slate-100 tracking-tight">Analytics Dashboard</h1>
              <p className="text-xs text-slate-400 mt-1">
                Active Selection: {selectedDatasetIds.length} Dataset(s) • Agentic Natural Language Engine
              </p>
            </div>
          </div>

          {/* KPI Cards Overview */}
          <KPIOverview profile={activeProfile} />

          {/* Suggested Prompts */}
          <SuggestedQuestions onSelect={handleAnalyze} />

          {/* Main AI Analyst Query Panel */}
          <AIAnalystPanel
            onAnalyze={handleAnalyze}
            analysisResponse={analysisResponse}
            loading={analyzing}
            onDownloadReport={handleDownloadReport}
          />
        </div>
      </main>

      {/* Modals */}
      <UploadModal
        isOpen={isUploadOpen}
        onClose={() => setIsUploadOpen(false)}
        onSuccess={loadDatasets}
      />
      <DataQualityModal
        isOpen={isQualityOpen}
        onClose={() => setIsQualityOpen(false)}
        profile={activeProfile}
      />
      <AnomalyModal
        isOpen={isAnomalyOpen}
        onClose={() => setIsAnomalyOpen(false)}
        datasetId={selectedDatasetIds[0] || null}
      />
    </div>
  );
};

export default App;
