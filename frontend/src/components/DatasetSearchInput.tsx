import React, { useState } from 'react';
import { Search } from 'lucide-react';

interface DatasetSearchInputProps {
  onChange: (value: string) => void;
}

export const DatasetSearchInput: React.FC<DatasetSearchInputProps> = ({ onChange }) => {
  const [query, setQuery] = useState('');
  return (
    <div className="relative">
      <Search className="w-3.5 h-3.5 text-slate-500 absolute left-3 top-2.5" />
      <input
        type="search"
        value={query}
        onChange={(e) => {
          setQuery(e.target.value);
          onChange(e.target.value);
        }}
        placeholder="Filter datasets..."
        aria-label="Filter datasets"
        className="w-full bg-dark-bg border border-dark-border rounded-lg py-1.5 pl-8 pr-3 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-indigo-500"
      />
    </div>
  );
};
