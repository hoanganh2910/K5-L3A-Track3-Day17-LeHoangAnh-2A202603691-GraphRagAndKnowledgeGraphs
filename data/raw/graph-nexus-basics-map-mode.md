---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/basics/map-mode.html
title: Map Mode
section: basics
prev: graph-nexus-basics-loading-data
next: graph-nexus-basics-time-bar
links: graph-nexus-api, graph-nexus-best-practices-cross-origin-images-cors
symbols: Chart.animateProperties, Chart.arrange, Chart.createLink, Chart.export, Chart.export.options.doc.size, Chart.export.options.extents, Chart.export.options.fitTo, Chart.layout, Chart.load, Chart.merge, Chart.options, Chart.pan, Chart.setItem, Chart.setProperties, Chart.show, Chart.toDataURL.arguments.height, Chart.toDataURL.arguments.width, Chart.toDataURL.options.fit, Chart.viewOptions, Chart.zoom, Chart.zoom.options.time, ChartOptions.backColour, ChartOptions.bands, ChartOptions.gradient, ChartOptions.overview, ChartOptions.watermark, Combo.arrange, Combo.close, Combo.combine, Combo.combine.arguments.comboDefinition.open, Combo.open, Combo.transfer, ItemFormat.Node.properties.pos, ItemFormat.Node.properties.pos.lat, ItemFormat.Node.properties.pos.lng, ItemFormat.Node.properties.x, ItemFormat.Node.properties.y, Map, Map.leafletMap, Map.options, Map.show, MapOptions, MapOptions.animate, MapOptions.leaflet, MapOptions.tiles
---
# Map Mode

## Introduction

Map mode in Nexus allows you to analyse geospatial data. As long as graph data has latitude and longitude location properties, users can visualise chart items on a map.

Map mode is also compatible with any map tile provider.

### Map Tile Examples

## Nexus and Leaflet

To support map mode, you need to load Leaflet.js into the page before showing the map. We recommend using the version bundled in the ./map directory of the nexusgraph package.

You can include the graph-nexus/assets/vendor/leaflet/leaflet.js JS bundle and graph-nexus/assets/vendor/leaflet/leaflet.css stylesheet in your app as HTML tags:

```
<head>
  <link rel="stylesheet" type="text/css" href="graph-nexus/assets/vendor/leaflet/leaflet.css"/>
  <script type="text/javascript" src="graph-nexus/assets/vendor/leaflet/leaflet.js"></script>
</head>
```

Alternatively, you can include the JS bundle and stylesheet using a bundler such as Webpack.

As Leaflet controls the chart background in map mode, many of the options controlling the view do not alter the chart in map mode. See Special behaviour for more information.

If Nexus detects a Leaflet version older than 1.3.4, it'll throw an exception and the map won't be drawn.
 If a version between 1.3.4 - 1.9.0 is found, Nexus draws the map and generates a warning in the developer console.
 If a version newer than 1.9.1 is found, Nexus draws the map and generates a warning in the console. Newer versions may not have been tested but should function regardless.

## Switching to map mode

Nexus starts in network mode by default. To transition to map mode, call the show() function:

```
chart.map().show();
```

The chart places nodes according to the pos object's latitude and longitude properties. As with x and y in network mode, if nodes don't have a pos attribute, they're hidden in map mode.

```
{ id: 'a', type: 'node', pos: { lat: 52.19794, lng: 0.12822 } }
```

You can customise map mode behaviour by calling chart.map().options(). For example, to transition to map mode without an animation, set the animate property:

```
chart.map().options({ animate: false })
  .then(chart.map().show());
```

If you don't set the backColour or gradient chart options, the map will use Leaflet's default background colour (light grey) behind the tiles.

## Map Layers

Nexus integrates with Leaflet by adding its own tile, overlay and control layers. To set any options defined in the Leaflet API, use the leaflet property in chart.map().options().

To manipulate Leaflet directly, call chart.map().leafletMap(), which returns an object of type `L.map`. You can use this to listen for map events and attach them to handler functions:

```
chart.on('view-change', () => {
  const zoom = chart.map().leafletMap().getZoom();
  chart.setProperties({ id: '.', e: Math.pow(zoom / 14, 2) }, true);
});
```

Read more about `L.map` in the relevant version of the Leaflet API Reference.

### Custom map tiles

Map tiles are managed by the Leaflet library and configured by Nexus. You can use any tile provider you like, as is demonstrated in the Map tiles examples above.

To configure the tile layer, set the tiles property in chart.map().options():

```
chart.map().options({
  tiles: {
    id: 'tiles-open',
    url: 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
    attribution: '© OpenStreetMap',
    src: '/im/mapbasics/openstreetmap.png',
    noWrap: true
  }
});
```

If you don't specify a template in the url property, Nexus will use OpenStreetMap as a default tile provider. If you don't want to create a tile layer, set tiles to null.

Since Nexus 5.0, map tiles wrap around the world by default. This means you won't display the edges of the map tiles, so you can see Asia to the west of Europe if you pan far enough. To disable the wrapping of map tiles, set noWrap to true.

If you reference a map tile URL or object that's on a different domain to Nexus, your browser will display it, but Nexus won't be able to render it to a data URL. See Cross-Origin Images (CORS) for more info.

### View Changes

You can limit pan boundaries and zoom levels using the `maxBounds`, `minZoom` and ` maxZoom` Leaflet properties on the Leaflet object. For example, to restrict the view to a particular area and prevent zooming in or out too far, use:

```
const southwest = [42.2, -71.3];
const northeast = [42.5, -70.9];
chart.map().options({
  leaflet: {
    maxBounds: [southwest, northeast],
    maxZoom: 18,
    minZoom: 10
  }
});
```

Leaflet will snap the zoom to the nearest integer - but note that this can be restrictive if you have limited the viewport.

Read more about `maxBounds`, `minZoom`, `maxZoom` and `zoomSnap` in the relevant version of the `L.map` options documentation in the Leaflet API Reference.

Leaflet supports additional functionality through plugins which you can add directly to the Leaflet map. Note that map mode is not tested against third party Leaflet plugins.

### Map mode events

Nexus, Leaflet and any map overlays you add all have their own events systems. Usually, the Nexus events will fire first, then the overlays and finally the Leaflet events.

Most interaction behaviour will require you to combine the information from all these events to work out how the user has interacted with the chart, so it's usually a good idea to use the Leaflet events to trigger your functions, storing any data from Nexus or overlay events to use once all the events have returned.

## Converting latitude and longitude to view coordinates

You can convert latitude and longitude coordinates to view coordinates by accessing the `L.latLng` Leaflet API:

```
const latLng = L.latLng(lat, lng);
chart.map().leafletMap().getBounds().contains(latLng);
```

Read more about `L.latLng` in the relevant version of the Leaflet API Reference.

## Special behaviour

Some functionality in map mode is different to network mode:

- You can't drag nodes from their geographic position.
- You can't open combos in map mode. Open combos in network mode are closed during the transition to map mode.
- When the map is shown, the chart is automatically put into hand mode.
- If you drag the map with hand mode enabled, returning from the drag handlers won't affect the drag action.
- By default, Leaflet will zoom the chart in on a double-click (or double-tap). To disable this, set this in Leaflet directly:

```
chart.map().leafletMap().doubleClickZoom.disable()
```

Be aware of the following restrictions on chart API functions while the map is shown:

 | arrange() | Do not call.
 | combo().combine() | Setting the open property in the combo definition has no effect.
 | combo().open() | combo().close() | Do not call. Open combos are closed when transitioning to map mode and will be reopened when returning to network mode.
 | combo().transfer() | combo().arrange() | The arrangement of the items inside the combo may not be optimal when returning to network mode.
 | createLink() | Do not call.
 | export() |

- The extents option is ignored and Nexus always generates the on-screen view of the chart.
- The fitTo option is ignored and the output size always corresponds to the size of the on-screen view.
- For PDF export, if the on-screen view is larger than the size of the generated PDF, it is scaled to fit the size of the PDF.
- The image may not include items from some custom Leaflet layers, including markers and shadows.
 | load() | Loading chart data after calling chart.map().show() clears any existing map and reverts to network mode. Load the chart data before moving to map mode or use merge() to load the data.
 | layout() | Do not call.
 | options() | Do not change bands, overview or watermark.
 | pan() | Do not call. Pan the chart by accessing the `flyTo` method for `L.map` directly. See the relevant version of the Leaflet API Reference.
 | merge() | setItem() | Do not use to set x or y properties.
 | setProperties() | animateProperties() | Do not use to set x or y properties, or use regular expressions to set lat or lng properties.
 | show() | Should only be used to show nodes that have a pos object with lat and lng properties.
 | toDataURL() |

- The fit option is ignored and Nexus always generates the on-screen view of the chart.
- The width and height parameters are ignored.
- The image may not include items from some custom Leaflet layers, including markers and shadows.
 | viewOptions() | Do not call with arguments to update the view settings. See View Changes for more details.
 | zoom() | Do not specify the time option. Customise the animation time by accessing the `flyTo` method for `L.map` directly. See the relevant version of the Leaflet API Reference.

## See also

Every map mode function and option is documented in the API Reference.
