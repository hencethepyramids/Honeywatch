'use client';

import { useState, useEffect } from 'react';
import StatsCards from '@/components/StatsCards';
import AttackChart from '@/components/AttackChart';
import CountryChart from '@/components/CountryChart';
import RecentAttacks from '@/components/RecentAttacks';
import AttackMap from '@/components/AttackMap';
import ClientOnly from '@/components/ClientOnly';

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const STATS_API_BASE = 'http://localhost:8001';

export default function Dashboard() {
  const [refreshInterval, setRefreshInterval] = useState(30000); // 30 seconds
  const [lastUpdate, setLastUpdate] = useState<Date | null>(null);

  useEffect(() => {
    // Set initial update time
    setLastUpdate(new Date());
    
    const interval = setInterval(() => {
      setLastUpdate(new Date());
    }, refreshInterval);

    return () => clearInterval(interval);
  }, [refreshInterval]);

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center">
            <h1 className="text-3xl font-bold text-gray-900">
              🛡️ Honeypot Dashboard
            </h1>
            <div className="flex items-center space-x-4">
              <ClientOnly fallback={<span className="text-sm text-gray-500">Last updated: Loading...</span>}>
                <span className="text-sm text-gray-500">
                  Last updated: {lastUpdate ? lastUpdate.toLocaleTimeString() : 'Loading...'}
                </span>
              </ClientOnly>
              <select
                value={refreshInterval}
                onChange={(e) => setRefreshInterval(Number(e.target.value))}
                className="border border-gray-300 rounded-md px-3 py-1 text-sm text-black bg-white"
              >
                <option value={10000}>10s</option>
                <option value={30000}>30s</option>
                <option value={60000}>1m</option>
                <option value={300000}>5m</option>
              </select>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
        {/* Stats Cards */}
        <StatsCards apiBase={STATS_API_BASE} />

        {/* Charts Row */}
        <div className="mt-8 grid grid-cols-1 lg:grid-cols-2 gap-8">
          <AttackChart apiBase={API_BASE} />
          <CountryChart apiBase={STATS_API_BASE} />
        </div>

        {/* Map and Recent Attacks */}
        <div className="mt-8 grid grid-cols-1 lg:grid-cols-2 gap-8">
          <AttackMap apiBase={API_BASE} />
          <RecentAttacks apiBase={API_BASE} />
        </div>
      </div>
    </div>
  );
}