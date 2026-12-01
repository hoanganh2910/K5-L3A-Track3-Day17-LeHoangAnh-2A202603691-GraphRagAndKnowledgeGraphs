---
url: https://dark-kazansky.github.io/graph-nexus-docs/examples/Centrality/index.html
title: Transaction network analysis
section: examples
prev: 
next: 
links: 
symbols: 
---
-
-
-
-
-

# Transaction network analysis

A quarter of bank transfers between the accounts of a fictional bank’s customers: people, employers, merchants and suppliers. Click an account to see who it pays and who pays it.

Select an account to see its direct transfers here.

## Size by

 Same Degree Closeness Betweenness PageRank EigenCentrality

## Count transfers

 Sent Received All

## Transfer volumes

 Off On

## Dataset

 Small Large (10k)

## View

 2D 3D   About centrality

Centrality algorithms score each account by its place in the network. The chart sizes and colours accounts by that score.

Degree counts the accounts each account sends money to or receives money from.

Closeness measures how few transfers separate each account from every other. It finds accounts that money reaches quickly.

Betweenness counts the shortest paths that run through each account. It finds the accounts that money flows through, such as clearing accounts.

PageRank weights incoming transfers by the score of the sender. It finds accounts that collect money from well connected payers.

EigenCentrality rewards links to accounts that are themselves well connected.

Transfer volumes draws each link wider the more transfers it carries.

3D view lays the network out in depth. Drag to rotate, right drag to pan, scroll to zoom, and click an account to bring it to the centre.
