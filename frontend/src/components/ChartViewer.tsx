import React from 'react';
import Plot from 'react-plotly.js';

interface ChartViewerProps {
  figure: any;
  height?: number;
}

export const ChartViewer: React.FC<ChartViewerProps> = ({ figure, height = 400 }) => {
  if (!figure || !figure.data) {
    return (
      <div className="flex items-center justify-center h-64 bg-dark-bg/50 rounded-xl border border-dark-border text-slate-400 text-sm">
        No visualization data available.
      </div>
    );
  }

  const updatedLayout = {
    ...figure.layout,
    autosize: true,
    height: height,
    margin: figure.layout?.margin || { l: 40, r: 40, t: 40, b: 40 },
    paper_bgcolor: 'rgba(0,0,0,0)',
    plot_bgcolor: 'rgba(0,0,0,0)',
    font: { color: '#94a3b8', family: 'Inter, sans-serif' },
  };

  return (
    <div className="w-full overflow-hidden rounded-xl border border-dark-border bg-dark-card p-4">
      <Plot
        data={figure.data}
        layout={updatedLayout}
        config={{ responsive: true, displayModeBar: true, displaylogo: false }}
        style={{ width: '100%', height: `${height}px` }}
      />
    </div>
  );
};
