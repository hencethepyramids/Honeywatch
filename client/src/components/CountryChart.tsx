'use client';

import { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import useSWR from 'swr';

interface StatsData {
  attacks_by_country: Record<string, number>;
}

interface CountryChartProps {
  apiBase: string;
}

const fetcher = (url: string) => fetch(url).then((res) => res.json());

export default function CountryChart({ apiBase }: CountryChartProps) {
  const { data, error, isLoading } = useSWR<StatsData>(
    `${apiBase}/stats`,
    fetcher,
    { refreshInterval: 30000 }
  );

  const chartData = data?.attacks_by_country 
    ? Object.entries(data.attacks_by_country)
        .sort(([,a], [,b]) => b - a)
        .slice(0, 10)
        .map(([country, count]) => ({ country, count }))
    : [];

  if (isLoading) {
    return (
      <div className="bg-white p-6 rounded-lg shadow">
        <div className="h-4 bg-gray-200 rounded w-1/3 mb-4"></div>
        <div className="h-64 bg-gray-200 rounded"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Top Attacking Countries</h3>
        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
          <p className="text-red-600">Error loading chart data</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">Top Attacking Countries</h3>
      
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData} layout="horizontal">
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis type="number" tick={{ fontSize: 12 }} />
            <YAxis 
              type="category" 
              dataKey="country" 
              tick={{ fontSize: 12 }}
              width={100}
            />
            <Tooltip 
              formatter={(value: number) => [value, 'Attacks']}
              labelFormatter={(label) => `Country: ${label}`}
            />
            <Bar 
              dataKey="count" 
              fill="#3b82f6"
              radius={[0, 4, 4, 0]}
            />
          </BarChart>
        </ResponsiveContainer>
      </div>
      
      {chartData.length === 0 && (
        <div className="flex items-center justify-center h-64 text-gray-500">
          <p>No attack data available</p>
        </div>
      )}
    </div>
  );
}
