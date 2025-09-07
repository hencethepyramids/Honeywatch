'use client';

import { useState, useEffect } from 'react';
import useSWR from 'swr';

interface StatsData {
  total_attacks: number;
  unique_ips: number;
  attacks_by_protocol: Record<string, number>;
  attacks_by_country: Record<string, number>;
}

interface StatsCardsProps {
  apiBase: string;
}

const fetcher = (url: string) => fetch(url).then((res) => res.json());

export default function StatsCards({ apiBase }: StatsCardsProps) {
  const { data, error, isLoading } = useSWR<StatsData>(
    `${apiBase}/stats`,
    fetcher,
    { refreshInterval: 30000 }
  );

  if (isLoading) {
    return (
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {[...Array(4)].map((_, i) => (
          <div key={i} className="bg-white p-6 rounded-lg shadow animate-pulse">
            <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
            <div className="h-8 bg-gray-200 rounded w-1/2"></div>
          </div>
        ))}
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-lg p-4">
        <p className="text-red-600">Error loading statistics</p>
      </div>
    );
  }

  const stats = [
    {
      title: 'Total Attacks',
      value: data?.total_attacks || 0,
      icon: '🚨',
      color: 'text-red-600',
      bgColor: 'bg-red-50',
    },
    {
      title: 'Unique IPs',
      value: data?.unique_ips || 0,
      icon: '🌐',
      color: 'text-blue-600',
      bgColor: 'bg-blue-50',
    },
    {
      title: 'Protocols',
      value: Object.keys(data?.attacks_by_protocol || {}).length,
      icon: '🔌',
      color: 'text-green-600',
      bgColor: 'bg-green-50',
    },
    {
      title: 'Countries',
      value: Object.keys(data?.attacks_by_country || {}).length,
      icon: '🗺️',
      color: 'text-purple-600',
      bgColor: 'bg-purple-50',
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {stats.map((stat, index) => (
        <div
          key={index}
          className={`${stat.bgColor} p-6 rounded-lg shadow-sm border border-gray-200`}
        >
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <span className="text-2xl">{stat.icon}</span>
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">{stat.title}</p>
              <p className={`text-2xl font-bold ${stat.color}`}>
                {stat.value.toLocaleString()}
              </p>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
}
