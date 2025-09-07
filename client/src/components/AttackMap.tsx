'use client';

import { useState, useEffect } from 'react';
import dynamic from 'next/dynamic';
import useSWR from 'swr';

// Dynamically import the map components to avoid SSR issues
const MapContainer = dynamic(() => import('react-leaflet').then(mod => mod.MapContainer), { ssr: false });
const TileLayer = dynamic(() => import('react-leaflet').then(mod => mod.TileLayer), { ssr: false });
const Marker = dynamic(() => import('react-leaflet').then(mod => mod.Marker), { ssr: false });
const Popup = dynamic(() => import('react-leaflet').then(mod => mod.Popup), { ssr: false });

interface Attack {
  id: number;
  timestamp: string;
  ip: string;
  protocol: string;
  attack_type: string;
  username?: string;
  country?: string;
  city?: string;
  latitude?: number;
  longitude?: number;
}

interface AttackMapProps {
  apiBase: string;
}

const fetcher = (url: string) => fetch(url).then((res) => res.json());

export default function AttackMap({ apiBase }: AttackMapProps) {
  const [isClient, setIsClient] = useState(false);
  const [attackIcon, setAttackIcon] = useState<any>(null);
  
  const { data, error, isLoading } = useSWR<Attack[]>(
    `${apiBase}/attacks?limit=100`,
    fetcher,
    { refreshInterval: 30000 }
  );

  useEffect(() => {
    setIsClient(true);
    // Create the icon when component mounts on client side
    if (typeof window !== 'undefined') {
      const { Icon } = require('leaflet');
      setAttackIcon(new Icon({
        iconUrl: 'data:image/svg+xml;base64,' + btoa(`
          <svg width="25" height="41" viewBox="0 0 25 41" xmlns="http://www.w3.org/2000/svg">
            <path d="M12.5 0C5.6 0 0 5.6 0 12.5c0 12.5 12.5 28.5 12.5 28.5s12.5-16 12.5-28.5C25 5.6 19.4 0 12.5 0z" fill="#ef4444"/>
            <circle cx="12.5" cy="12.5" r="6" fill="white"/>
          </svg>
        `),
        iconSize: [25, 41],
        iconAnchor: [12, 41],
        popupAnchor: [1, -34],
      }));
    }
  }, []);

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
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Attack Origins Map</h3>
        <div className="bg-red-50 border border-red-200 rounded-lg p-4">
          <p className="text-red-600">Error loading map data</p>
        </div>
      </div>
    );
  }

  // Filter attacks with valid coordinates
  const attacksWithCoords = data?.filter(attack => 
    attack.latitude && attack.longitude && 
    attack.latitude !== 0 && attack.longitude !== 0
  ) || [];

  if (!isClient || !attackIcon) {
    return (
      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Attack Origins Map</h3>
        <div className="flex items-center justify-center h-64 text-gray-500">
          <p>Loading map...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white p-6 rounded-lg shadow">
      <h3 className="text-lg font-semibold text-gray-900 mb-4">
        Attack Origins Map ({attacksWithCoords.length} locations)
      </h3>
      
      <div className="h-64 rounded-lg overflow-hidden">
        <MapContainer
          center={[20, 0]}
          zoom={2}
          style={{ height: '100%', width: '100%' }}
        >
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />
          
          {attacksWithCoords.map((attack) => (
            <Marker
              key={attack.id}
              position={[attack.latitude!, attack.longitude!]}
              icon={attackIcon}
            >
              <Popup>
                <div className="p-2">
                  <div className="font-semibold text-gray-900 mb-2">
                    {getProtocolIcon(attack.protocol)} {attack.ip}
                  </div>
                  <div className="text-sm space-y-1">
                    <div><strong>Protocol:</strong> {attack.protocol.toUpperCase()}</div>
                    <div><strong>Type:</strong> {attack.attack_type.replace('_', ' ')}</div>
                    <div><strong>Location:</strong> {attack.city && attack.country ? `${attack.city}, ${attack.country}` : attack.country || 'Unknown'}</div>
                    {attack.username && (
                      <div><strong>Username:</strong> {attack.username}</div>
                    )}
                    <div><strong>Time:</strong> {formatTimestamp(attack.timestamp)}</div>
                  </div>
                </div>
              </Popup>
            </Marker>
          ))}
        </MapContainer>
      </div>
      
      {attacksWithCoords.length === 0 && (
        <div className="flex items-center justify-center h-64 text-gray-500">
          <p>No attack locations available</p>
        </div>
      )}
    </div>
  );
}
