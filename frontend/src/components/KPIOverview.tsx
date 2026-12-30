import React from 'react';
import { DollarSign, TrendingUp, ShoppingBag, Award, ShieldCheck } from 'lucide-react';
import type { DatasetProfile } from '../types';

interface KPIOverviewProps {
  profile: DatasetProfile | null;
}

export const KPIOverview: React.FC<KPIOverviewProps> = ({ profile }) => {
  if (!profile) return null;

  const stats = profile.summary_stats || {};
  const revKey = ['revenue', 'sales', 'total_amount', 'amount'].find((k) => stats[k]);
  const revStats = revKey ? stats[revKey] : undefined;
  const profitStats = stats['profit'];

  const totalRevenue =
    revStats && typeof revStats['sum'] === 'number' ? revStats['sum'] : null;
  const totalProfit =
    profitStats && typeof profitStats['sum'] === 'number' ? profitStats['sum'] : null;
  const avgOrderVal =
    revStats && typeof revStats['mean'] === 'number' ? revStats['mean'] : null;

  const formatCurrency = (val: number | null) =>
    val === null
      ? 'N/A'
      : `$${val.toLocaleString(undefined, { maximumFractionDigits: 2 })}`;

  const marginRate =
    totalRevenue && totalRevenue > 0 && totalProfit !== null
      ? `${((totalProfit / totalRevenue) * 100).toFixed(1)}% Margin`
      : 'No profit column';

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mb-6">
      <div className="bg-dark-card border border-dark-border p-4 rounded-xl shadow-lg relative overflow-hidden">
        <div className="flex items-center justify-between">
          <span className="text-xs font-medium text-slate-400">
            {revKey ? `Total ${revKey}` : 'Total Revenue'}
          </span>
          <div className="p-2 rounded-lg bg-indigo-950/60 text-indigo-400 border border-indigo-500/20">
            <DollarSign className="w-4 h-4" />
          </div>
        </div>
        <div className="mt-3 font-bold text-2xl text-slate-100">
          {formatCurrency(totalRevenue)}
        </div>
        <div className="mt-1 text-[11px] text-emerald-400 font-medium">
          {totalRevenue !== null ? `Exact sum (${profile.row_count} rows)` : 'Requires numeric sum'}
        </div>
      </div>

      <div className="bg-dark-card border border-dark-border p-4 rounded-xl shadow-lg relative overflow-hidden">
        <div className="flex items-center justify-between">
          <span className="text-xs font-medium text-slate-400">Total Profit</span>
          <div className="p-2 rounded-lg bg-emerald-950/60 text-emerald-400 border border-emerald-500/20">
            <TrendingUp className="w-4 h-4" />
          </div>
        </div>
        <div className="mt-3 font-bold text-2xl text-slate-100">
          {formatCurrency(totalProfit)}
        </div>
        <div className="mt-1 text-[11px] text-emerald-400 font-medium">{marginRate}</div>
      </div>

      <div className="bg-dark-card border border-dark-border p-4 rounded-xl shadow-lg relative overflow-hidden">
        <div className="flex items-center justify-between">
          <span className="text-xs font-medium text-slate-400">Total Records / Orders</span>
          <div className="p-2 rounded-lg bg-sky-950/60 text-sky-400 border border-sky-500/20">
            <ShoppingBag className="w-4 h-4" />
          </div>
        </div>
        <div className="mt-3 font-bold text-2xl text-slate-100">
          {profile.row_count.toLocaleString()}
        </div>
        <div className="mt-1 text-[11px] text-slate-400 font-medium">
          {profile.column_count} columns
        </div>
      </div>

      <div className="bg-dark-card border border-dark-border p-4 rounded-xl shadow-lg relative overflow-hidden">
        <div className="flex items-center justify-between">
          <span className="text-xs font-medium text-slate-400">Avg Transaction Value</span>
          <div className="p-2 rounded-lg bg-amber-950/60 text-amber-400 border border-amber-500/20">
            <Award className="w-4 h-4" />
          </div>
        </div>
        <div className="mt-3 font-bold text-2xl text-slate-100">
          {formatCurrency(avgOrderVal)}
        </div>
        <div className="mt-1 text-[11px] text-amber-400 font-medium">
          {avgOrderVal !== null ? 'Computed column mean' : 'No revenue column'}
        </div>
      </div>

      <div className="bg-dark-card border border-dark-border p-4 rounded-xl shadow-lg relative overflow-hidden">
        <div className="flex items-center justify-between">
          <span className="text-xs font-medium text-slate-400">Data Quality Score</span>
          <div className="p-2 rounded-lg bg-purple-950/60 text-purple-400 border border-purple-500/20">
            <ShieldCheck className="w-4 h-4" />
          </div>
        </div>
        <div className="mt-3 font-bold text-2xl text-slate-100">
          {profile.data_quality_score}/100
        </div>
        <div className="mt-1 text-[11px] text-purple-400 font-medium">
          {profile.quality_issues.length} audit issues
        </div>
      </div>
    </div>
  );
};
