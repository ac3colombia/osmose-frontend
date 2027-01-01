<template>
  <div id="map"></div>
</template>

<script lang="ts">
import MaplibreGeocoder from '@maplibre/maplibre-gl-geocoder'
import {
  GeolocateControl,
  LngLatBounds,
  Map,
  Marker,
  NavigationControl,
  ScaleControl,
} from 'maplibre-gl'
import Vue from 'vue'

import ControlLayers from '../../../static/map/ControlLayers'
import {
  mapBases,
  mapOverlay,
  glStyle,
  AC3_BASE,
  AC3_STYLE_URL,
  withAc3Base,
} from '../../../static/map/layers'

import '../../../static/map/ControlLayers.css'
import 'maplibre-gl/dist/maplibre-gl.css'
import '@maplibre/maplibre-gl-geocoder/dist/maplibre-gl-geocoder.css'

export default Vue.extend({
  props: {
    itemState: {
      type: Object,
      required: true,
    },
    mapState: {
      type: Object,
      required: true,
    },
  },

  data(): {
    map: Map | null
  } {
    return {
      map: null,
    }
  },

  watch: {
    itemState: {
      deep: true,
      handler(): void {
        this.updateLayer()
      },
    },
  },

  async mounted(): Promise<void> {
    // AC3: base vectorial de AC3; si no carga en 5 s, queda la raster de OSM
    let style = glStyle
    let bases = mapBases
    try {
      const controller = new AbortController()
      const timer = setTimeout(() => controller.abort(), 5000)
      const response = await fetch(AC3_STYLE_URL, {
        signal: controller.signal,
      })
      clearTimeout(timer)
      style = withAc3Base(glStyle, await response.json())
    } catch (e) {
      console.error(`AC3: no cargó el estilo vectorial: ${e}`)
      bases = Object.fromEntries(
        Object.entries(mapBases).filter(([k]) => k !== AC3_BASE)
      )
    }

    // Map
    const map = (this.map = new Map({
      container: 'map',
      center: [this.mapState.lon, this.mapState.lat],
      zoom: this.mapState.zoom,
      style: style,
      hash: 'loc',
    }))
    this.$emit('set-map', map)
    map.addControl(new NavigationControl(), 'top-left')
    map.addControl(new ScaleControl())
    map.addControl(
      new GeolocateControl({
        positionOptions: {
          enableHighAccuracy: true,
        },
      }),
      'top-left'
    )

    const geocoderApi = {
      forwardGeocode: async (config) => {
        // Hack to add missing properties for maplibre-gl-geocoder@1.5.0
        this.map.LngLatBounds = LngLatBounds
        this.map.Marker = Marker

        const features = []
        try {
          const request = `https://nominatim.openstreetmap.org/search?q=${config.query}&format=geojson&polygon_geojson=1&addressdetails=1`
          const response = await fetch(request)
          const geojson = await response.json()
          for (const feature of geojson.features) {
            const center = [
              feature.bbox[0] + (feature.bbox[2] - feature.bbox[0]) / 2,
              feature.bbox[1] + (feature.bbox[3] - feature.bbox[1]) / 2,
            ]
            const point = {
              type: 'Feature',
              geometry: {
                type: 'Point',
                coordinates: center,
              },
              place_name: feature.properties.display_name,
              properties: feature.properties,
              text: feature.properties.display_name,
              place_type: ['place'],
              center,
            }
            features.push(point)
          }
        } catch (e) {
          console.error(`Failed to forwardGeocode with error: ${e}`)
        }

        return {
          features,
        }
      },
    }
    map.addControl(
      new MaplibreGeocoder(geocoderApi, {
        maplibregl: map,
        collapsed: true,
      }),
      'top-left'
    )

    // map.addControl(
    //   L.Control.loading({
    //     separate: true,
    //   })
    // )

    // Control Layer
    map.addControl(new ControlLayers(bases, mapOverlay), 'top-right')

    map.on('load', () => {
      this.updateLayer()
    })

    map.on('moveend', function () {
      const zoom = Math.round(map.getZoom())
      if (zoom !== map.getZoom()) {
        map.setZoom(zoom)
      }
    })

    map.scrollZoom.setWheelZoomRate(1)
  },

  methods: {
    updateLayer(): void {
      const state = Object.assign({}, this.itemState)

      const query = Object.entries(state)
        .filter(([, v]) => v !== undefined && v != null)
        .map(([k, v]) => encodeURIComponent(k) + '=' + encodeURIComponent(v))
        .join('&')

      this.map
        .getSource('markers')
        .setTiles([API_URL + `/api/0.3/issues/{z}/{x}/{y}.mvt?${query}`])
      this.map
        .getSource('heatmap')
        .setTiles([API_URL + `/api/0.3/issues/{z}/{x}/{y}.heat.mvt?${query}`])
    },
  },
})
</script>

<style>
.severity-level-1 {
  background: url('~../../../static/images/levels.png') no-repeat;
  background-position: 0px 0px;
  min-width: 16px;
  min-height: 16px;
}
.severity-level-2 {
  background: url('~../../../static/images/levels.png') no-repeat;
  background-position: -16px 0px;
  min-width: 16px;
  min-height: 16px;
}
.severity-level-3 {
  background: url('~../../../static/images/levels.png') no-repeat;
  background-position: -32px 0px;
  min-width: 16px;
  min-height: 16px;
}
.severity-level-1.disabled {
  background: url('~../../../static/images/levels.png') no-repeat;
  background-position: 0px -16px;
  min-width: 16px;
  min-height: 16px;
}
.severity-level-2.disabled {
  background: url('~../../../static/images/levels.png') no-repeat;
  background-position: -16px -16px;
  min-width: 16px;
  min-height: 16px;
}
.severity-level-3.disabled {
  background: url('~../../../static/images/levels.png') no-repeat;
  background-position: -32px -16px;
  min-width: 16px;
  min-height: 16px;
}
</style>
