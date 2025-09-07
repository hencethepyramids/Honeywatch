'use client';

import { useState, useEffect } from 'react';
import useSWR from 'swr';

interface Attack {
  id: number;
  timestamp: string;
  ip: string;
  protocol: string;
  attack_type: string;
  username?: string;
  country?: string;
  city?: string;
}

interface RecentAttacksProps {
  apiBase: string;
}

const fetcher = (url: string) => fetch(url).then((res) => res.json());

export default function RecentAttacks({ apiBase }: RecentAttacksProps) {
  const { data, error, isLoading } = useSWR<Attack[]>(
    `${apiBase}/attacks?limit=10`,
    fetcher,
    { refreshInterval: 30000 }
  );

  const formatTimestamp = (timestamp: string) => {
    const date = new Date(timestamp);
    return date.toLocaleString();
  };

  const getProtocolIcon = (protocol: string) => {
    switch (protocol.toLowerCase()) {
      case 'ssh':
        return '🔐';
      case 'http':
        return '🌐';
      case 'ftp':
        return '📁';
      case 'telnet':
        return '📞';
      default:
        return '🔌';
    }
  };

  const getAttackTypeColor = (attackType: string) => {
    switch (attackType.toLowerCase()) {
      case 'login_attempt':
        return 'bg-yellow-100 text-yellow-800';
      case 'brute_force':
        return 'bg-red-100 text-red-800';
      case 'scan':
        return 'bg-blue-100 text-blue-800';
      case 'exploit':
        return 'bg-purple-100 text-purple-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  if (isLoading) {
    return (
      <div className="bg-white p-6 rounded-lg shadow">
        <div className="h-4 bg-gray-200 rounded w-1/3 mb-4"></div>
        <div className="space-y-3">
          {[...Array(5)].map((_, i) => (
            <div key={i} className="h-16 bg-gray-200 rounded"></div>
          ))}
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Attacks</h3>
        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
          <p className="text-red-600">Error loading recent attacks</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Attacks</h3>
      
      <div className="space-y-3">
        {data && data.length > 0 ? (
          data.map((attack) => (
            <div
              key={attack.id}
              className="border border-gray-200 rounded-lg p-4 hover:bg-gray-50 transition-colors"
            >
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <span className="text-lg">{getProtocolIcon(attack.protocol)}</span>
                  <div>
                    <div className="flex items-center space-x-2">
                      <span className="font-medium text-gray-900">{attack.ip}</span>
                      <span className={`px-2 py-1 rounded-full text-xs font-medium ${getAttackTypeColor(attack.attack_type)}`}>
                        {attack.attack_type.replace('_', ' ')}
                      </span>
                    </div>
                    <div className="text-sm text-gray-500">
                      {attack.country && attack.city 
                        ? `${attack.city}, ${attack.country}` 
                        : attack.country || 'Unknown location'
                      }
                      {attack.username && (
                        <span className="ml-2">• User: {attack.username}</span>
                      )}
                    </div>
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-sm text-gray-500">
                    {formatTimestamp(attack.timestamp)}
                  </div>
                  <div className="text-xs text-gray-400">
                    {attack.protocol.toUpperCase()}
                  </div>
                </div>
              </div>
            </div>
          ))
        ) : (
          <div className="text-center py-8 text-gray-500">
            <p>No recent attacks detected</p>
          </div>
        )}
      </div>
    </div>
  );
}
