---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/api-signatures.html
title: API Signatures
section: graph-nexus
prev: graph-nexus-api
next: graph-nexus-installing-installing-graph-nexus
links: graph-nexus-api
symbols: Chart.animateProperties, Chart.arrange, Chart.bind, Chart.camera, Chart.clear, Chart.combo, Chart.contains, Chart.createLink, Chart.destroy, Chart.each, Chart.expand, Chart.export, Chart.filter, Chart.foreground, Chart.getAggregateInfo, Chart.getItem, Chart.getItemInfoAt, Chart.graph, Chart.hide, Chart.labelPosition, Chart.layout, Chart.load, Chart.lock, Chart.map, Chart.merge, Chart.off, Chart.on, Chart.options, Chart.pan, Chart.ping, Chart.removeItem, Chart.selection, Chart.serialize, Chart.setContainer, Chart.setItem, Chart.setProperties, Chart.show, Chart.toDataURL, Chart.unbind, Chart.viewCoordinates, Chart.viewOptions, Chart.worldCoordinates, Chart.zoom, Combo.arrange, Combo.close, Combo.combine, Combo.find, Combo.info, Combo.isCombo, Combo.isOpen, Combo.open, Combo.reveal, Combo.transfer, Combo.uncombine, Graph.betweenness, Graph.clear, Graph.closeness, Graph.clusters, Graph.components, Graph.degrees, Graph.distances, Graph.eigenCentrality, Graph.kCores, Graph.load, Graph.neighbours, Graph.pageRank, Graph.shortestPaths, GraphNexus.callbacks, GraphNexus.components, GraphNexus.coords, GraphNexus.corsAdapter, GraphNexus.create, GraphNexus.createTimeline, GraphNexus.dashedLineSupport, GraphNexus.fullScreenCapable, GraphNexus.getFontIcon, GraphNexus.getGraphEngine, GraphNexus.info, GraphNexus.mode, GraphNexus.paths, GraphNexus.setSize, GraphNexus.toggleFullScreen, GraphNexus.webGLSupport, Map.hide, Map.isShown, Map.leafletMap, Map.mapCoordinates, Map.options, Map.show, Map.viewCoordinates, TimeBar.bind, TimeBar.clear, TimeBar.destroy, TimeBar.getIds, TimeBar.inRange, TimeBar.load, TimeBar.mark, TimeBar.merge, TimeBar.off, TimeBar.on, TimeBar.options, TimeBar.pan, TimeBar.pause, TimeBar.play, TimeBar.range, TimeBar.removeItem, TimeBar.selection, TimeBar.setContainer, TimeBar.unbind, TimeBar.zoom
---
# API Signatures

Every public method and property, with its TypeScript signature from `graph-nexus.d.ts` (shipped in the package). Option and item shapes are in the typings and on the API Index.

Methods that return a `Promise` also accept a trailing callback, for example `chart.layout('organic', {}, () => {})`.

## GraphNexus

The `GraphNexus` object: creates components and holds global settings.

### GraphNexus.create

```
create(target: string | HTMLElement): Promise<Chart>
create(def: ComponentDefinition & { type?: 'chart'; options?: ChartOptions }): Promise<Chart>
create(def: ComponentDefinition & { type: 'timebar'; options?: TimeBarOptions }): Promise<TimeBar>
create(def: TimelineComponentDefinition): Promise<Timeline>
create(defs: ComponentDefinition[]): Promise<(Chart | TimeBar | Timeline)[]>
create(def: ComponentDefinition): Promise<Chart | TimeBar | Timeline>
```

### GraphNexus.createTimeline

```
createTimeline(definition: string | HTMLElement | Omit<TimelineComponentDefinition, 'type'>): Timeline
```

### GraphNexus.components

```
components: IdMap<Chart | TimeBar | Timeline>
```

### GraphNexus.callbacks

```
callbacks(): GraphNexusStatic
```

### GraphNexus.coords

```
coords(evt: Event): { x: number; y: number }
```

### GraphNexus.corsAdapter

```
corsAdapter(adapter: ((url: string) => string) | null): void
```

### GraphNexus.dashedLineSupport

```
dashedLineSupport(): boolean
```

### GraphNexus.fullScreenCapable

```
fullScreenCapable(): boolean
```

### GraphNexus.getFontIcon

```
getFontIcon(classes: string): number
```

### GraphNexus.getGraphEngine

```
getGraphEngine(opts?: { selfLinks?: boolean }): Graph
```

### GraphNexus.info

`wasm`: true when layouts and graph measures run in the WebAssembly core.

```
info(): { version: string; mode: string; webgl: boolean; wasm: boolean }
```

### GraphNexus.mode

```
mode(value?: 'auto' | 'webgl' | 'canvas'): string
```

### GraphNexus.paths

images: base for node image URLs; assets: base URL of the assets/ folder (bundled Leaflet) for dist builds.

```
paths(value?: { images?: string; assets?: string }): { images?: string; assets?: string }
```

### GraphNexus.setSize

```
setSize(target: string | HTMLElement, width: number, height: number): void
```

### GraphNexus.toggleFullScreen

```
toggleFullScreen(element: string | HTMLElement, handler?: (isFull: boolean) => void): void
```

### GraphNexus.webGLSupport

```
webGLSupport(): boolean
```

## Chart

A chart, returned by `GraphNexus.create()`.

### Chart.load

```
load(data: ChartData | Item[]): Promise<void>
```

### Chart.merge

```
merge(items: ChartData | Item[]): Promise<void>
```

### Chart.expand

```
expand(items: ChartData | Item[], opts?: ExpandOptions): Promise<void>
```

### Chart.setItem

```
setItem(item: Item): Promise<void>
```

### Chart.removeItem

```
removeItem(ids: string | string[]): void
```

### Chart.getItem

```
getItem(id: string): Item | null
getItem(ids: string[]): (Item | null)[]
```

### Chart.clear

```
clear(): void
```

### Chart.serialize

```
serialize(): ChartData
```

### Chart.each

```
each(opts: { type?: 'node' | 'link' | 'all'; items?: 'underlying' | 'toplevel' | 'all' }, fn: (item: Item) => void): void
```

### Chart.selection

```
selection(): string[]
selection(ids: string[]): string[]
```

### Chart.setProperties

```
setProperties(props: Partial<Item> & { id: string } | (Partial<Item> & { id: string })[], useRegEx?: boolean): Promise<void>
```

### Chart.animateProperties

```
animateProperties(props: Partial<Item> & { id: string } | (Partial<Item> & { id: string })[], opts?: { time?: number; easing?: 'linear' | 'cubic'; queue?: boolean }): Promise<void>
```

### Chart.hide

```
hide(ids: string | string[], opts?: { animate?: boolean; time?: number }): Promise<void>
```

### Chart.show

```
show(ids: string | string[], showLinks?: boolean, opts?: { animate?: boolean; time?: number }): Promise<void>
```

### Chart.filter

```
filter(fn: (item: Item) => boolean, opts?: { type?: 'node' | 'link' | 'all'; hideSingletons?: boolean; animate?: boolean; time?: number }): Promise<{ shown: { nodes: string[]; links: string[] }; hidden: { nodes: string[]; links: string[] }; combos: { nodes: any[]; links: any[] } }>
```

### Chart.foreground

```
foreground(fn: (item: Item) => boolean, opts?: { type?: 'node' | 'link' | 'all' }): Promise<{ foreground: { nodes: string[]; links: string[] }; background: { nodes: string[]; links: string[] } }>
```

### Chart.ping

```
ping(ids: string | string[], opts?: { c?: string; r?: number; w?: number; lw?: number; time?: number; repeat?: number }): Promise<void>
```

### Chart.layout

```
layout(name?: LayoutName, opts?: LayoutOptions): Promise<void>
```

### Chart.arrange

```
arrange(name: 'grid' | 'circle' | 'radial' | 'concentric' | 'lens' | 'sequential', ids: string[], opts?: { animate?: boolean; fit?: boolean; position?: 'absolute' | 'average' | 'tidy'; tightness?: number; time?: number; x?: number; y?: number; gridShape?: ComboArrangement['gridShape'] }): Promise<void>
```

### Chart.zoom

```
zoom(how: 'in' | 'out' | 'one' | 'fit' | 'height' | 'selection', opts?: { animate?: boolean; time?: number; ids?: string | string[] }): Promise<void>
```

### Chart.pan

```
pan(direction: 'up' | 'down' | 'left' | 'right' | 'selection', opts?: { animate?: boolean; time?: number }): Promise<void>
```

### Chart.viewOptions

```
viewOptions(): { zoom: number; offsetX: number; offsetY: number; width: number; height: number }
viewOptions(val: { zoom?: number; offsetX?: number; offsetY?: number }, transition?: { animate?: boolean; time?: number }): Promise<void>
```

### Chart.camera

3D camera: angles in radians, focal (perspective) and orbit pivot in world units.

```
camera(next?: Partial<Camera3D>, opts?: { animate?: boolean; time?: number }): Camera3D
```

### Chart.viewCoordinates

In 3D, z is the world depth; returns null for a point behind the camera.

```
viewCoordinates(x: number, y: number, z?: number): { x: number; y: number } | null
```

### Chart.worldCoordinates

In 3D, the point on the camera-facing plane through the orbit pivot (z included).

```
worldCoordinates(x: number, y: number): { x: number; y: number; z?: number }
```

### Chart.getItemInfoAt

```
getItemInfoAt(x: number, y: number): { id: string; subItem: object } | undefined
```

### Chart.contains

```
contains(shape: { x: number; y: number; w: number; h: number; sh?: 'box' | 'circle' }): string[]
```

### Chart.labelPosition

```
labelPosition(id: string): { x1: number; x2: number; y1: number; y2: number; fs: number } | null
```

### Chart.lock

```
lock(val?: boolean): boolean
```

### Chart.createLink

```
createLink(id: string, linkId: string, opts?: { style?: LinkStyle }): Promise<string | null>
```

### Chart.getAggregateInfo

```
getAggregateInfo(id: string): { isAggregate?: boolean; aggregateChildren?: string[]; parentAggregate?: string; aggregateDirection?: string } | null
getAggregateInfo(ids: string[]): ({ isAggregate?: boolean; aggregateChildren?: string[]; parentAggregate?: string } | null)[]
```

### Chart.toDataURL

```
toDataURL(width?: number, height?: number, opts?: { fit?: 'view' | 'chart' | 'exact' | 'oneToOne'; selection?: boolean; logo?: boolean; watermark?: boolean }): Promise<string>
```

### Chart.export

```
export(opts: ExportOptions): Promise<{ url: string; blob: Blob; warnings: { type: string; message: string }[] }>
```

### Chart.options

```
options(): ChartOptions
options(val: ChartOptions): Promise<void>
```

### Chart.graph

```
graph(): Graph
```

### Chart.combo

```
combo(): Combo
```

### Chart.map

```
map(): GraphMap
```

### Chart.setContainer

```
setContainer(element: string | HTMLElement | null): void
```

### Chart.destroy

```
destroy(): void
```

### Chart.on

```
on<K extends keyof ChartEvents>(name: K, handler: (props: ChartEvents[K]) => void): void
on(name: 'all', handler: (e: { name: string; event: any }) => void): void
```

### Chart.off

```
off(name?: string, handler?: Function): void
```

### Chart.bind

```
bind(name: string, handler: (...args: any[]) => any): void
```

### Chart.unbind

```
unbind(name?: string, handler?: Function): void
```

## Graph

Graph analysis, from `chart.graph()` or `GraphNexus.getGraphEngine()`.

### Graph.load

```
load(data: ChartData): void
```

### Graph.clear

```
clear(): void
```

### Graph.degrees

```
degrees(opts?: { direction?: 'from' | 'to' | 'any'; value?: string; all?: boolean }): IdMap<number>
```

### Graph.pageRank

```
pageRank(opts?: { directed?: boolean; value?: string; all?: boolean }): IdMap<number>
```

### Graph.eigenCentrality

```
eigenCentrality(opts?: { value?: string; all?: boolean }): IdMap<number>
```

### Graph.closeness

```
closeness(opts?: { direction?: 'from' | 'to' | 'any'; normalization?: 'unnormalized' | 'chart' | 'component'; value?: string; weights?: boolean; all?: boolean; onProgress?: (p: number) => void }): Promise<IdMap<number>>
```

### Graph.betweenness

```
betweenness(opts?: { directed?: boolean; normalization?: 'unnormalized' | 'chart' | 'component'; value?: string; weights?: boolean; all?: boolean; onProgress?: (p: number) => void }): Promise<IdMap<number>>
```

### Graph.distances

```
distances(id: string, opts?: { direction?: 'from' | 'to' | 'any'; value?: string; weights?: boolean; all?: boolean }): IdMap<number>
```

### Graph.shortestPaths

```
shortestPaths(id1: string, id2: string, opts?: { direction?: 'from' | 'to' | 'any'; value?: string; weights?: boolean; all?: boolean }): { onePath: string[]; one: string[]; items: string[]; distance: number }
```

### Graph.neighbours

```
neighbours(ids: string | string[], opts?: { direction?: 'from' | 'to' | 'any'; hops?: number; all?: boolean }): { nodes: string[]; links: string[] }
```

### Graph.components

```
components(opts?: { all?: boolean }): { nodes: string[]; links: string[] }[]
```

### Graph.clusters

```
clusters(opts?: { value?: string; factor?: number; consistent?: boolean; all?: boolean }): string[][]
```

### Graph.kCores

```
kCores(opts?: { all?: boolean }): { maximumK: number; values: IdMap<number> }
```

## Combo

Combo operations, from `chart.combo()`.

### Combo.combine

```
combine(defs: ComboDefinition | ComboDefinition[], opts?: { arrange?: ComboArrangement['name'] | ComboArrangement; select?: boolean; animate?: boolean; time?: number }): Promise<string[]>
```

### Combo.uncombine

```
uncombine(ids: string | string[], opts?: { full?: boolean; select?: boolean; animate?: boolean; time?: number }): Promise<void>
```

### Combo.open

```
open(ids: string | string[], opts?: { animate?: boolean; time?: number }): Promise<void>
```

### Combo.close

```
close(ids: string | string[], opts?: { animate?: boolean; time?: number }): Promise<void>
```

### Combo.isOpen

```
isOpen(id: string): boolean
```

### Combo.isCombo

```
isCombo(ids: string | string[], opts?: { type?: 'node' | 'link' | 'all' }): boolean
```

### Combo.find

```
find(id: string, opts?: { parent?: 'top' | 'first' }): string | null
find(ids: string[], opts?: { parent?: 'top' | 'first' }): (string | null)[]
```

### Combo.info

```
info(id: string): { nodes: Node[]; links: Link[] } | null
```

### Combo.reveal

```
reveal(ids?: string | string[]): string[]
```

### Combo.transfer

```
transfer(ids: string | string[], comboId: string | null, opts?: { arrange?: ComboArrangement['name'] | ComboArrangement }): Promise<void>
```

### Combo.arrange

```
arrange(ids: string | string[], opts?: ComboArrangement & { animate?: boolean; time?: number }): Promise<void>
```

## Map

Map mode, from `chart.map()`.

### Map.show

```
show(): Promise<void>
```

### Map.hide

```
hide(): Promise<void>
```

### Map.isShown

```
isShown(): boolean
```

### Map.options

```
options(): { animate?: boolean; leaflet?: any; padding?: number; tiles?: object | string | null; time?: number; transition?: string }
options(val: { animate?: boolean; leaflet?: any; padding?: number; tiles?: object | string | null; time?: number; transition?: string }): Promise<void>
```

### Map.leafletMap

```
leafletMap(): any
```

### Map.mapCoordinates

```
mapCoordinates(x: number, y: number): { lat: number; lng: number } | null
```

### Map.viewCoordinates

```
viewCoordinates(lat: number, lng: number): { x: number; y: number } | null
```

## TimeBar

A time bar, returned by `GraphNexus.create({ type: 'timebar' })`.

### TimeBar.load

```
load(data: { items: TimeBarItem[] }): Promise<void>
```

### TimeBar.merge

```
merge(items: TimeBarItem[] | { items: TimeBarItem[] }): Promise<void>
```

### TimeBar.removeItem

```
removeItem(ids: string | string[]): void
```

### TimeBar.clear

```
clear(): void
```

### TimeBar.range

```
range(): { dt1: Date; dt2: Date }
range(dt1: Date | number, dt2: Date | number, opts?: { animate?: boolean; time?: number }): Promise<void>
```

### TimeBar.getIds

```
getIds(dt1: Date | number, dt2: Date | number): string[]
```

### TimeBar.inRange

```
inRange(item: string | TimeBarItem): boolean
```

### TimeBar.zoom

```
zoom(how?: 'in' | 'out' | 'fit', opts?: { animate?: boolean; time?: number; id?: string | string[] }): Promise<void>
```

### TimeBar.pan

```
pan(direction?: 'back' | 'forward', opts?: { animate?: boolean; time?: number }): Promise<void>
```

### TimeBar.play

```
play(opts?: { extend?: boolean }): void
```

### TimeBar.pause

```
pause(): void
```

### TimeBar.mark

```
mark(): (Date | { dt1: Date; dt2: Date })[]
mark(marks: (Date | number | { dt1?: Date | number; dt2?: Date | number })[]): number
```

### TimeBar.selection

```
selection(): (string[] | null)[]
selection(lines: { id?: string | string[]; index?: number; c?: string } | { id?: string | string[]; index?: number; c?: string }[]): (string[] | null)[]
```

### TimeBar.options

```
options(): TimeBarOptions
options(val: TimeBarOptions): Promise<void>
```

### TimeBar.setContainer

```
setContainer(element: string | HTMLElement | null): void
```

### TimeBar.destroy

```
destroy(): void
```

### TimeBar.on

```
on(name: string, handler: (props: any) => void): void
```

### TimeBar.off

```
off(name?: string, handler?: Function): void
```

### TimeBar.bind

```
bind(name: string, handler: (...args: any[]) => any): void
```

### TimeBar.unbind

```
unbind(name?: string, handler?: Function): void
```
