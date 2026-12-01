---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/api.html
title: Nexus API Index
section: graph-nexus
prev: graph-nexus
next: graph-nexus-api-signatures
links: graph-nexus-about-accessibility, graph-nexus-about-performance, graph-nexus-api-signatures, graph-nexus-basics-chart-basics, graph-nexus-basics-combos, graph-nexus-basics-events-basics, graph-nexus-basics-layout-basics, graph-nexus-basics-loading-data, graph-nexus-basics-map-mode, graph-nexus-basics-time-bar, graph-nexus-best-practices-asynchronous-javascript, graph-nexus-best-practices-coding-and-testing-tips, graph-nexus-best-practices-cross-origin-images-cors, graph-nexus-best-practices-resizing-components, graph-nexus-best-practices-troubleshooting, graph-nexus-features-3d-view, graph-nexus-features-aggregate-links, graph-nexus-features-chart-export, graph-nexus-features-combos-concepts, graph-nexus-features-fonts-and-font-icons, graph-nexus-features-graph-centrality, graph-nexus-features-graph-engine, graph-nexus-features-node-and-combo-styling, graph-nexus-features-pdf-export, graph-nexus-features-self-links, graph-nexus-installing-using-graph-nexus-with-angular, graph-nexus-installing-using-graph-nexus-with-plain-javascript, graph-nexus-installing-using-graph-nexus-with-react, graph-nexus-installing-using-graph-nexus-with-vue, graph-nexus-integrations-angular-reference, graph-nexus-integrations-neo4j-tutorial, graph-nexus-integrations-react-reference, graph-nexus-integrations-vue-reference, graph-nexus-integrations-webgl
symbols: 
---
# Nexus API Index

Every Nexus API symbol referred to by these guides, grouped by object, with the guides that describe each one.

This index records the symbols the guides reference and where they are explained. It is not a full signature reference: parameter lists and return types are documented in the guide pages linked beside each entry.

## GraphNexus

Entry point for creating components and global helpers.

16 referenced symbols

GraphNexus.callbacks

Described in API Signatures

GraphNexus.components

Described in API Signatures

GraphNexus.coords

Described in API Signatures

GraphNexus.corsAdapter

Described in API Signatures · Cross-Origin Images (CORS)

GraphNexus.create

Described in API Signatures · Chart Basics · Loading Data · Resizing Components · Using Nexus with plain JavaScript

GraphNexus.createTimeline

Described in API Signatures

GraphNexus.dashedLineSupport

Described in API Signatures

GraphNexus.fullScreenCapable

Described in API Signatures

GraphNexus.getFontIcon

Described in API Signatures · Fonts and Font Icons

GraphNexus.getGraphEngine

Described in API Signatures · Combos Concepts · Self Links

GraphNexus.info

Described in API Signatures · Troubleshooting

GraphNexus.mode

Described in API Signatures · WebGL

GraphNexus.paths

Described in API Signatures

GraphNexus.setSize

Described in API Signatures · Resizing Components · Troubleshooting

GraphNexus.toggleFullScreen

Described in API Signatures · Resizing Components

GraphNexus.webGLSupport

Described in API Signatures · WebGL

## Chart

Methods on a chart instance returned by GraphNexus.create().

69 referenced symbols

Chart.animateProperties

Described in API Signatures · Combos · Map Mode

Chart.arrange

Described in API Signatures · Combos · Map Mode

Chart.bind

Described in API Signatures

Chart.camera

Described in 3D View · API Signatures

Chart.clear

Described in API Signatures

Chart.combo

Described in API Signatures

Chart.contains

Described in API Signatures · Combos

Chart.createLink

Described in API Signatures · Map Mode

Chart.destroy

Described in API Signatures

Chart.each

Described in API Signatures · Combos · Combos Concepts

Chart.each.options.items

Described in Combos · Combos Concepts

Chart.expand

Described in API Signatures · Combos · Layout Basics · Loading Data · Neo4j Tutorial · Troubleshooting

Chart.expand.options

Described in Loading Data

Chart.expand.options.arrange.name

Described in Combos

Chart.expand.options.layout.fix

fix: 'adaptive'

Described in Layout Basics

Chart.export

Described in API Signatures · Chart Export · Cross-Origin Images (CORS) · Map Mode · PDF Export

Chart.export.options.doc.size

Described in Map Mode

Chart.export.options.extents

Described in Chart Export · Map Mode

Chart.export.options.fitTo

Described in Chart Export · Map Mode

Chart.export.options.fonts

Described in Chart Export

Chart.filter

Described in API Signatures · Aggregate Links · Combos · Combos Concepts · Performance

Chart.filter.options.items

Described in Combos Concepts

Chart.foreground

Described in API Signatures · Aggregate Links · Combos · Combos Concepts · Using Nexus with Angular · Using Nexus with React · Using Nexus with Vue · Using Nexus with plain JavaScript

Chart.foreground.options.foregroundOpenCombos

Described in Combos Concepts

Chart.getAggregateInfo

Described in API Signatures · Aggregate Links

Chart.getAggregateInfo.options

aggregation information

Described in Aggregate Links

Chart.getItem

Described in API Signatures · Using Nexus with Angular · Using Nexus with React · Using Nexus with Vue · Using Nexus with plain JavaScript

Chart.getItemInfoAt

Described in API Signatures · Coding and Testing Tips

Chart.graph

Described in API Signatures

Chart.hide

Described in API Signatures · Combos · Combos Concepts

Chart.labelPosition

Described in API Signatures

Chart.layout

Described in API Signatures · Accessibility · Angular Reference · Combos · Layout Basics · Map Mode · React Reference · Troubleshooting · Using Nexus with plain JavaScript · Vue Reference

Chart.layout.options

layout options API

Described in Layout Basics

Chart.layout.options.consistent

consistent: true

Described in Layout Basics

Chart.layout.options.fixed

Described in Layout Basics

Chart.layout.options.level

Described in Layout Basics

Chart.layout.options.mode

mode: 'adaptive'

Described in Layout Basics

Chart.layout.options.orderBy

Described in Layout Basics

Chart.layout.options.orderBy.property

Described in Layout Basics

Chart.layout.options.packing

packing: 'adaptive'

Described in Layout Basics

Chart.layout.options.stacking

Described in Layout Basics

Chart.layout.options.stacking.arrange

Described in Layout Basics

Chart.layout.options.top

Described in Layout Basics

Chart.load

Described in API Signatures · Angular Reference · Asynchronous JavaScript · Chart Basics · Combos · Loading Data · Map Mode · React Reference · Using Nexus with Angular · Using Nexus with React · Using Nexus with Vue · Vue Reference

Chart.lock

Described in API Signatures

Chart.map

Described in API Signatures

Chart.merge

Described in API Signatures · Asynchronous JavaScript · Combos · Loading Data · Map Mode · Troubleshooting

Chart.off

Described in API Signatures · Events Basics

Chart.on

Described in API Signatures · Aggregate Links · Events Basics

Chart.options

Described in API Signatures · Angular Reference · Asynchronous JavaScript · Map Mode · React Reference · Vue Reference

Chart.pan

Described in API Signatures · Map Mode

Chart.ping

ping function

Described in API Signatures · Accessibility · Combos

Chart.removeItem

Described in API Signatures · Combos

Chart.selection

Described in API Signatures · Combos

Chart.serialize

Described in API Signatures · Accessibility · Aggregate Links · Combos · Combos Concepts

Chart.setContainer

Described in API Signatures

Chart.setItem

Described in API Signatures · Asynchronous JavaScript · Map Mode

Chart.setProperties

Described in API Signatures · Aggregate Links · Asynchronous JavaScript · Combos · Combos Concepts · Map Mode

Chart.show

Described in API Signatures · Combos · Combos Concepts · Layout Basics · Map Mode

Chart.toDataURL

Described in API Signatures · Cross-Origin Images (CORS) · Fonts and Font Icons

Chart.toDataURL.arguments.height

Described in Map Mode

Chart.toDataURL.arguments.width

Described in Map Mode

Chart.toDataURL.options.fit

Described in Map Mode

Chart.unbind

Described in API Signatures

Chart.viewCoordinates

Described in 3D View · API Signatures · Coding and Testing Tips

Chart.viewOptions

Described in API Signatures · Asynchronous JavaScript · Map Mode

Chart.worldCoordinates

Described in 3D View · API Signatures · Coding and Testing Tips

Chart.zoom

Described in API Signatures · Map Mode

Chart.zoom.options.time

Described in Map Mode

## ChartOptions

Options that control chart appearance and behaviour.

18 referenced symbols

ChartOptions

chart options API Reference

Described in Chart Basics

ChartOptions.aggregateLinks

Described in Aggregate Links

ChartOptions.aggregateLinks.aggregateByDirection

Described in Aggregate Links

ChartOptions.backColour

background colour

Described in Chart Basics · Map Mode

ChartOptions.bands

Described in Map Mode

ChartOptions.combos.shape

Described in Combos

ChartOptions.controlTheme

dark theme

Described in Chart Basics

ChartOptions.defaultStyles

Described in Combos

ChartOptions.drag.links

Described in Self Links

ChartOptions.fontFamily

Described in Fonts and Font Icons

ChartOptions.gradient

background gradient

Described in Chart Basics · Map Mode

ChartOptions.iconFontFamily

Described in Fonts and Font Icons

ChartOptions.logo

Described in Chart Basics

ChartOptions.navigation

navigation controls

Described in Chart Basics

ChartOptions.overview

overview window

Described in Chart Basics · Map Mode

ChartOptions.selectedNode.re

Described in Combos

ChartOptions.watermark

Described in Chart Basics · Map Mode

ChartOptions.zoom.adaptiveStyling

Described in Chart Export

## ChartEvents

Events a chart raises, subscribed to with chart.on().

24 referenced symbols

ChartEvents

Described in Angular Reference · Events Basics · React Reference · Vue Reference

ChartEvents.all

Described in Events Basics

ChartEvents.click

Described in Events Basics

ChartEvents.context-menu

Described in Events Basics

ChartEvents.double-click

Described in Combos · Events Basics

ChartEvents.drag-end

Described in Events Basics

ChartEvents.drag-move

Described in Events Basics

ChartEvents.drag-over

Described in Events Basics

ChartEvents.drag-start

Described in Combos · Events Basics

ChartEvents.hover

hover events

Described in Accessibility · Events Basics

ChartEvents.key-down

Described in Accessibility · Events Basics

ChartEvents.key-up

Described in Events Basics

ChartEvents.link-aggregation

Described in Aggregate Links

ChartEvents.link-aggregation.returns.change

Described in Aggregate Links

ChartEvents.map

Described in Events Basics

ChartEvents.pointer-down

Described in Events Basics

ChartEvents.pointer-move

Described in Events Basics

ChartEvents.pointer-up

Described in Events Basics

ChartEvents.prechange

Described in Events Basics

ChartEvents.progress

Described in Events Basics

ChartEvents.selection-change

Described in Events Basics · Time Bar

ChartEvents.setDragOptions

Described in Events Basics

ChartEvents.view-change

Described in Events Basics

ChartEvents.wheel

Described in Events Basics

## ItemFormat

The shape of node, link, glyph and label objects you load.

66 referenced symbols

ItemFormat

Described in Using Nexus with plain JavaScript

ItemFormat.Donut

donuts

Described in Chart Basics

ItemFormat.FontIcon

font icons

Described in Cross-Origin Images (CORS)

ItemFormat.FontIcon.properties.t

Described in Fonts and Font Icons

ItemFormat.Glyph

glyphs

Described in Chart Basics

ItemFormat.Halo

halos

Described in Chart Basics

ItemFormat.Link.properties.a1

arrows

Described in Chart Basics

ItemFormat.Link.properties.bg

Described in Aggregate Links

ItemFormat.Link.properties.d

Described in Aggregate Links

ItemFormat.Link.properties.hi

marked as hidden

Described in Aggregate Links

ItemFormat.Link.properties.t

labels

Described in Chart Basics

ItemFormat.Node

Node API Reference

Described in Node and Combo Styling

ItemFormat.Node.Label

labels

Described in Chart Basics

ItemFormat.Node.Label.properties.b

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.borderRadius

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.bw

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.fb

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.fbc

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.fc

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.ff

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.fi

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.fs

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.margin

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.maxHeight

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.maxWidth

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.minHeight

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.minWidth

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.padding

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.position

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.position.horizontal

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.position.vertical

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.t

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.textAlignment

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.textAlignment.horizontal

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.textAlignment.vertical

Described in Node and Combo Styling

ItemFormat.Node.Label.properties.textWrap

Described in Node and Combo Styling

ItemFormat.Node.properties.bg

Described in Combos Concepts

ItemFormat.Node.properties.borderRadius

Described in Node and Combo Styling

ItemFormat.Node.properties.d

Described in Layout Basics

ItemFormat.Node.properties.e

Described in Node and Combo Styling

ItemFormat.Node.properties.ff

Described in Fonts and Font Icons

ItemFormat.Node.properties.fi

Described in Fonts and Font Icons

ItemFormat.Node.properties.h

Described in Node and Combo Styling

ItemFormat.Node.properties.hi

Described in Combos Concepts

ItemFormat.Node.properties.minHeight

Described in Node and Combo Styling

ItemFormat.Node.properties.minWidth

Described in Node and Combo Styling

ItemFormat.Node.properties.oc

Described in Combos

ItemFormat.Node.properties.oc.borderRadius

Described in Node and Combo Styling

ItemFormat.Node.properties.oc.g

custom glyphs

Described in Node and Combo Styling

ItemFormat.Node.properties.oc.h

Described in Combos

ItemFormat.Node.properties.oc.w

Described in Combos

ItemFormat.Node.properties.parentId

Described in Combos

ItemFormat.Node.properties.pos

Described in Map Mode

ItemFormat.Node.properties.pos.lat

Described in Map Mode

ItemFormat.Node.properties.pos.lng

Described in Map Mode

ItemFormat.Node.properties.sh

Described in Node and Combo Styling

ItemFormat.Node.properties.t

Described in Node and Combo Styling

ItemFormat.Node.properties.w

Described in Node and Combo Styling

ItemFormat.Node.properties.x

Described in Map Mode

ItemFormat.Node.properties.y

Described in Map Mode

ItemFormat.Time.Bar.Item

time bar

Described in Time Bar

ItemFormat.Time.Bar.Item.properties.dt

Described in Time Bar

ItemFormat.Time.Bar.Item.properties.v

Described in Time Bar

ItemFormat.TimePeriod

Described in Time Bar

ItemFormat.TimePeriod.properties.dt1

Described in Time Bar

ItemFormat.TimePeriod.properties.dt2

Described in Time Bar

## Combo

Methods for grouping, nesting and expanding combos.

19 referenced symbols

Combo

Combo Functions

Described in Combos

Combo.arrange

chart.combo().arrange()

Described in API Signatures · Combos · Map Mode

Combo.arrange.options.gridShape

Described in Layout Basics

Combo.arrange.options.name

Described in Combos

Combo.close

Described in API Signatures · Combos · Map Mode

Combo.combine

Described in API Signatures · Combos · Map Mode

Combo.combine.arguments.comboDefinition

Described in Combos

Combo.combine.arguments.comboDefinition.open

Described in Combos · Map Mode

Combo.combine.arguments.comboDefinition.style

Described in Combos

Combo.combine.options.arrange

Described in Combos · Layout Basics

Combo.find

chart.combo().find()

Described in API Signatures · Combos

Combo.info

Described in API Signatures · Combos

Combo.isCombo

Described in API Signatures · Combos

Combo.isOpen

Described in API Signatures

Combo.open

Described in API Signatures · Combos · Map Mode

Combo.reveal

Described in API Signatures · Combos Concepts

Combo.transfer

chart.combo().transfer()

Described in API Signatures · Combos · Map Mode

Combo.transfer.options.arrange

Described in Combos

Combo.uncombine

Described in API Signatures · Combos

## Graph

The chart-independent graph engine used for analysis.

18 referenced symbols

Graph

chart.graph()

Described in Combos · Combos Concepts · Graph Engine

Graph.betweenness

Described in API Signatures

Graph.betweenness.options.directed

directed:true

Described in Graph Centrality

Graph.clear

Described in API Signatures

Graph.closeness

Described in API Signatures

Graph.closeness.options.direction

direction:'any'

Described in Graph Centrality

Graph.clusters

Described in API Signatures

Graph.components

Described in API Signatures · Aggregate Links

Graph.degrees

Described in API Signatures

Graph.degrees.options.direction

direction:'any'

Described in Graph Centrality

Graph.distances

Described in API Signatures · Aggregate Links

Graph.eigenCentrality

Described in API Signatures

Graph.kCores

Described in API Signatures

Graph.load

Described in API Signatures

Graph.neighbours

chart.graph().neighbours()

Described in API Signatures · Aggregate Links · Using Nexus with Angular · Using Nexus with React · Using Nexus with Vue · Using Nexus with plain JavaScript

Graph.pageRank

Described in API Signatures

Graph.pageRank.options.directed

directed:true

Described in Graph Centrality

Graph.shortestPaths

Described in API Signatures · Aggregate Links

## TimeBar

Methods on a time bar instance.

21 referenced symbols

TimeBar

function

Described in Time Bar

TimeBar.bind

Described in API Signatures

TimeBar.clear

Described in API Signatures

TimeBar.destroy

Described in API Signatures

TimeBar.getIds

Described in API Signatures

TimeBar.inRange

Described in API Signatures

TimeBar.load

Described in API Signatures

TimeBar.mark

Described in API Signatures

TimeBar.merge

Described in API Signatures

TimeBar.off

Described in API Signatures · Events Basics

TimeBar.on

Described in API Signatures · Events Basics

TimeBar.options

Described in API Signatures · Asynchronous JavaScript

TimeBar.pan

Described in API Signatures

TimeBar.pause

Described in API Signatures

TimeBar.play

Described in API Signatures

TimeBar.range

Described in API Signatures · Asynchronous JavaScript

TimeBar.removeItem

Described in API Signatures

TimeBar.selection

Described in API Signatures

TimeBar.setContainer

Described in API Signatures

TimeBar.unbind

Described in API Signatures

TimeBar.zoom

Described in API Signatures

## TimeBarOptions

Options that control time bar appearance and behaviour.

1 referenced symbol

TimeBarOptions

option

Described in Time Bar

## TimeBarEvents

Events raised by the time bar.

2 referenced symbols

TimeBarEvents

Described in Angular Reference · Events Basics · React Reference · Time Bar · Vue Reference

TimeBarEvents.change

Described in Time Bar

## Map

Methods available in map mode.

8 referenced symbols

Map

function

Described in Map Mode

Map.hide

Described in API Signatures

Map.isShown

Described in API Signatures

Map.leafletMap

Described in API Signatures · Map Mode

Map.mapCoordinates

Described in API Signatures

Map.options

chart.map().options()

Described in API Signatures · Asynchronous JavaScript · Map Mode

Map.show

Described in API Signatures · Map Mode

Map.viewCoordinates

Described in API Signatures

## MapOptions

Options that control map mode.

4 referenced symbols

MapOptions

chart.map().options()

Described in Map Mode

MapOptions.animate

Described in Map Mode

MapOptions.leaflet

Described in Map Mode

MapOptions.tiles

Described in Cross-Origin Images (CORS) · Map Mode
