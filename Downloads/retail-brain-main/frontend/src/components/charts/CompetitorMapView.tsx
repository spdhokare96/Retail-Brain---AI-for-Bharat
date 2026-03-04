import React, { useEffect } from 'react'
import { MapContainer, TileLayer, Marker, Popup, CircleMarker, useMap } from 'react-leaflet'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

interface StoreLocation {
  name: string
  lat: number
  lng: number
  city: string
  brand?: string
  type: string
}

interface CompetitorMapViewProps {
  ownStores: StoreLocation[]
  competitorStores: StoreLocation[]
}

function ownStoreIcon() {
  return L.divIcon({
    className: '',
    html: `<div style="
      width: 26px; height: 26px; border-radius: 50%;
      background: #F5A623; border: 2px solid #FFD580;
      display: flex; align-items: center; justify-content: center;
      font-size: 11px; font-weight: 700; color: #07080D;
      box-shadow: 0 0 12px #F5A62380;
    ">★</div>`,
    iconSize: [26, 26],
    iconAnchor: [13, 13],
    popupAnchor: [0, -15],
  })
}

function competitorIcon(brand: string) {
  const colors: Record<string, string> = {
    'Reliance Trends': '#FF5F5F',
    'Shoppers Stop': '#9B6FFF',
    'Lifestyle': '#00D4FF',
    'Westside': '#FF8C42',
    'Max Fashion': '#00E5A0',
    'Zara': '#FF69B4',
    'H&M': '#FFD700',
  }
  const color = colors[brand] || '#FF5F5F'
  return L.divIcon({
    className: '',
    html: `<div style="
      width: 20px; height: 20px; border-radius: 4px;
      background: ${color}; border: 2px solid ${color}80;
      display: flex; align-items: center; justify-content: center;
      font-size: 9px; font-weight: 700; color: #fff;
      box-shadow: 0 0 8px ${color}60;
    ">C</div>`,
    iconSize: [20, 20],
    iconAnchor: [10, 10],
    popupAnchor: [0, -12],
  })
}

function FitBounds({ ownStores, competitorStores }: CompetitorMapViewProps) {
  const map = useMap()
  useEffect(() => {
    const allPoints: [number, number][] = []
    ownStores.forEach(s => { if (s.lat && s.lng) allPoints.push([s.lat, s.lng]) })
    competitorStores.forEach(s => { if (s.lat && s.lng) allPoints.push([s.lat, s.lng]) })
    if (allPoints.length > 1) {
      map.fitBounds(L.latLngBounds(allPoints), { padding: [40, 40] })
    }
  }, [map, ownStores, competitorStores])
  return null
}

export default function CompetitorMapView({ ownStores, competitorStores }: CompetitorMapViewProps) {
  return (
    <MapContainer
      center={[20.5937, 78.9629]}
      zoom={5}
      style={{ height: '100%', width: '100%', borderRadius: 14, minHeight: 400 }}
      className="z-0"
    >
      <TileLayer
        attribution='&copy; <a href="https://carto.com">CARTO</a>'
        url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
      />
      <FitBounds ownStores={ownStores} competitorStores={competitorStores} />

      {/* Competitor proximity radius */}
      {ownStores.map((store, i) => (
        store.lat && store.lng ? (
          <CircleMarker
            key={`radius-${i}`}
            center={[store.lat, store.lng]}
            radius={30}
            pathOptions={{ color: '#F5A62330', fillColor: '#F5A62310', fillOpacity: 0.1, weight: 1 }}
          />
        ) : null
      ))}

      {/* Own stores */}
      {ownStores.map((store, i) => (
        store.lat && store.lng ? (
          <Marker key={`own-${i}`} position={[store.lat, store.lng]} icon={ownStoreIcon()}>
            <Popup>
              <div style={{ color: '#07080D', fontFamily: 'Plus Jakarta Sans, sans-serif', fontSize: 12 }}>
                <strong>{store.name}</strong><br />{store.city}<br />
                <span style={{ color: '#F5A623' }}>Our Store</span>
              </div>
            </Popup>
          </Marker>
        ) : null
      ))}

      {/* Competitor stores */}
      {competitorStores.map((store, i) => (
        store.lat && store.lng ? (
          <Marker key={`comp-${i}`} position={[store.lat, store.lng]} icon={competitorIcon(store.brand || '')}>
            <Popup>
              <div style={{ color: '#07080D', fontFamily: 'Plus Jakarta Sans, sans-serif', fontSize: 12 }}>
                <strong>{store.name}</strong><br />{store.city}<br />
                <span style={{ color: '#FF5F5F' }}>{store.brand}</span>
              </div>
            </Popup>
          </Marker>
        ) : null
      ))}
    </MapContainer>
  )
}
