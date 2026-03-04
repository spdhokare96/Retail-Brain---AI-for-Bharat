import React, { useEffect } from 'react'
import { MapContainer, TileLayer, Marker, Polyline, Popup, useMap } from 'react-leaflet'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

interface Waypoint {
  store_id: string
  store_name: string
  city: string
  lat: number
  lng: number
  order: number
}

interface RouteData {
  route_id: number
  vehicle: string
  waypoints: Waypoint[]
  color: string
}

interface RouteMapProps {
  routes: RouteData[]
  warehouse?: { lat: number; lng: number; name: string }
}

function createCircleIcon(color: string, label: string) {
  return L.divIcon({
    className: '',
    html: `<div style="
      width: 24px; height: 24px; border-radius: 50%;
      background: ${color}; border: 2px solid #fff;
      display: flex; align-items: center; justify-content: center;
      font-size: 10px; font-weight: 700; color: #07080D;
      font-family: 'Azeret Mono', monospace;
      box-shadow: 0 0 10px ${color}80;
    ">${label}</div>`,
    iconSize: [24, 24],
    iconAnchor: [12, 12],
    popupAnchor: [0, -14],
  })
}

function warehouseIcon() {
  return L.divIcon({
    className: '',
    html: `<div style="
      width: 32px; height: 32px; border-radius: 6px;
      background: #F5A623; border: 2px solid #FFD580;
      display: flex; align-items: center; justify-content: center;
      font-size: 14px; box-shadow: 0 0 20px #F5A62380;
    ">&#9874;</div>`,
    iconSize: [32, 32],
    iconAnchor: [16, 16],
    popupAnchor: [0, -18],
  })
}

function FitBounds({ routes, warehouse }: RouteMapProps) {
  const map = useMap()

  useEffect(() => {
    const allPoints: [number, number][] = []
    if (warehouse) allPoints.push([warehouse.lat, warehouse.lng])
    routes.forEach(r =>
      r.waypoints.forEach(wp => {
        if (wp.lat !== 0 && wp.lng !== 0) allPoints.push([wp.lat, wp.lng])
      })
    )
    if (allPoints.length > 1) {
      map.fitBounds(L.latLngBounds(allPoints), { padding: [40, 40] })
    }
  }, [map, routes, warehouse])

  return null
}

export default function RouteMap({ routes, warehouse }: RouteMapProps) {
  const center: [number, number] = warehouse
    ? [warehouse.lat, warehouse.lng]
    : [39.8283, -98.5795]

  return (
    <MapContainer
      center={center}
      zoom={4}
      style={{ height: '100%', width: '100%', borderRadius: 14, minHeight: 400 }}
      className="z-0"
    >
      <TileLayer
        attribution='&copy; <a href="https://carto.com">CARTO</a>'
        url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
      />
      <FitBounds routes={routes} warehouse={warehouse} />

      {/* Warehouse marker */}
      {warehouse && (
        <Marker position={[warehouse.lat, warehouse.lng]} icon={warehouseIcon()}>
          <Popup>
            <div style={{ color: '#07080D', fontFamily: 'Plus Jakarta Sans, sans-serif' }}>
              <strong>{warehouse.name}</strong>
              <br />Central Distribution Hub
            </div>
          </Popup>
        </Marker>
      )}

      {/* Route lines + store markers */}
      {routes.map((route) => {
        const positions: [number, number][] = []
        if (warehouse) positions.push([warehouse.lat, warehouse.lng])
        route.waypoints.forEach(wp => {
          if (wp.lat !== 0 && wp.lng !== 0) positions.push([wp.lat, wp.lng])
        })

        return (
          <React.Fragment key={route.route_id}>
            <Polyline
              positions={positions}
              pathOptions={{
                color: route.color || '#F5A623',
                weight: 3,
                opacity: 0.8,
                dashArray: '8 4',
              }}
            />
            {route.waypoints.map((wp) =>
              wp.lat !== 0 && wp.lng !== 0 ? (
                <Marker
                  key={`${route.route_id}-${wp.store_id}`}
                  position={[wp.lat, wp.lng]}
                  icon={createCircleIcon(route.color || '#F5A623', String(wp.order))}
                >
                  <Popup>
                    <div style={{ color: '#07080D', fontFamily: 'Plus Jakarta Sans, sans-serif', fontSize: 12 }}>
                      <strong>{wp.store_name}</strong>
                      <br />{wp.city}
                      <br />
                      <span style={{ color: '#5A607A' }}>
                        {route.vehicle} &middot; Stop #{wp.order}
                      </span>
                    </div>
                  </Popup>
                </Marker>
              ) : null
            )}
          </React.Fragment>
        )
      })}
    </MapContainer>
  )
}
