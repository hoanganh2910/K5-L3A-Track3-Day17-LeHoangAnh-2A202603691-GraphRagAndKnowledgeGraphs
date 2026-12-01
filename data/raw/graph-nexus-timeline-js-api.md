---
url: https://dark-kazansky.github.io/graph-nexus-docs/graph-nexus/timeline/js/api.html
title: Nexus Timeline API Reference
section: timeline-js
prev: graph-nexus-timeline-js-docs
next: graph-nexus-timeline-js-getting-started
links: graph-nexus-timeline-js-scales, graph-nexus-timeline-react-api
symbols: 
---
Plain JSReact

# Nexus Timeline API Reference

## Creating a Timeline

createTimeline(componentDefinition)

Creates a Nexus Timeline timeline in your web page within the specified DOM element. The timeline sets its height and width to equal the size of its parent element, or 100px if the parent does not have these. We recommend styling the parent of the timeline, not the timeline itself.

Parameters
componentDefinitionobject | stringrequired

Specifies values for the timeline to be created, or the id of the container element in which to create the timeline.
containerHTMLElement | stringrequired

The mounted DOM element in which to insert the component, or its id.
optionsTimelineOptions

Options for the new component.
ReturnsTimeline

The created Timeline object. When new or updated data is passed in, it will redraw with the new items.

## Timeline Methods

destroy()

Destroys the current instance of the timeline, freeing any allocated resources.

Parameters none
Returnsvoid

export(options) async

Exports a static image of the timeline. The exported image is encoded in a blob URL.

Parameters
optionsExportOptionsrequired

Options related to producing an export of the current view.
type'png'required

The file type of the output.
ReturnsPromise<ExportResult>

A promise that will resolve with an object containing the blob URL of the exported image or reject with an error.

fit()

Fits all the events and time series chart data points into the viewport. If Scale Wrapping is used, fits the wrapped time range into the viewport.

Parameters none
Returnsvoid

focus(focusIds)

Sets the timeline focus to the specified entities or events. When the timeline is focused, only focused items and their connections are shown. Focused events will keep the entities they are linked to in focus. Focusing does not affect time series charts.

Parameters
focusIdsstring | string[]required

The id or ids of the entities or events to focus on.
Returnsstring[]

The ids of the focused items.

focus()

Gets the ids of the focused entities or events. When focus items are set, only those items and their connections are shown.

Parameters none
Returnsstring[]

The ids of the focused items.

getEntity(entityId)

Returns a copy of the entity with the specified id.

Parameters
entityIdstringrequired

The id of the entity.
Returnsobject | null

A copy of the Entity object, or null if there is no entity with the specified id.

getEntityPosition(entityId) beta

Gets an object describing the position of an entity.

Parameters
entityIdstringrequired

The id of the entity.
ReturnsEntityPosition | null

An EntityPosition object, or null if the entity is not shown in the timeline.

getEvent(eventId)

Returns a copy of the event with the specified id.

Parameters
eventIdstringrequired

The id of the event to be retrieved.
Returnsobject | null

A copy of the Event object, or null if there is no event with the specified id.

getEventPosition(eventId) beta

Gets an object describing the position of an event.

Parameters
eventIdstringrequired

The id of the event.
ReturnsEventPosition | null

An EventPosition object, or null if the event is not in the current timeline range.

getInRangeItems(options)

Returns an object detailing the ids of events and entities that are in the current range.

Parameters
optionsobject

Specifies which items are included.
focusbooleandefault: true

If there is an entity that is focused, then this option defines whether to include just the focused entity and its neighbors. Otherwise all events and entities in the current range are included.
Returns{ entities: Object, events: Object }

Objects whose keys are the ids of entities and events in the current range.

getPinnedEntityIds()

Returns the ids of entities that are pinned.

Parameters none
Returnsstring[]

getRowEntityIds(rowId)

Returns the ids of the entities in the specified row.

Parameters
rowIdstringrequired

The id of the row.
Returnsstring[] | null

An array of the entity ids, or null if there is no entity row with the specified id.

highlight()

Gets the ids of highlighted rows and entities.

Parameters none
Returnsstring[]

The ids of highlighted rows and entities.

highlight(highlightIds)

Sets the highlighted rows and entities. Highlighted rows and entities are drawn with a distinct `highlightColor`.

Parameters
highlightIdsstring | string[]required

The ids of the highlighted rows and entities.
Returnsstring[]

The ids of the highlighted rows and entities.

inRange(item, nanoseconds)

Determines whether a time or event is within the timeline's visible range.

Parameters
itemDate | number | TimeRange | stringrequired

A Date in local time, a millisecond number in UTC, a TimeRange object, or the id of an event.
nanosecondsnumber

The number of nanoseconds to add to the Date or number.
Returnsboolean

Whether the specified item is within the timeline's visible range.

labelAreaWidth()

Gets the mode of calculation for the width of the label area and the width.

Parameters none
ReturnsLabelAreaWidth

An object containing the mode of calculation for the width of the label area and the width.

labelAreaWidth(mode, width)

Sets the mode of calculation for the width of the label area and the width, if the mode is fixed.

Parameters
mode'auto' | 'fixed'required

The mode of calculation for the width of the label area:

- 'auto' - The width is calculated automatically based on the visible entities.
- 'fixed' - The width is fixed, but draggable.
widthnumber

The width of the label area.
ReturnsLabelAreaWidth

An object containing the mode of calculation for the width of the label area and the width.

lens()

Gets the id of the entity at the center of the lens.

Parameters none
Returnsstring | null

lens(entityId)

Sets the id of the entity to be centered in the lens.

Parameters
entityIdstring | nullrequired

The id of the entity to be centered in the lens.
Returnsstring | null

The id of the entity at the center of the lens, or null if the lens is not shown.

markers()

Gets the current markers.

Parameters none
ReturnsMarker[]

A copy of the current markers.

markers(markers)

Sets the timeline markers.

Parameters
markersMarker[]required

An array of markers to add.
ReturnsMarker[]

A copy of the current markers.

off(name, handler)

Detaches an event handler from an event fired by the timeline. See Handling Events.

Parameters
namestringrequired

The name of the event.
handlerFunctionrequired

The handler for the event.
Returnsvoid

on(name, handler)

Attaches an event handler to an event fired by the timeline. See Handling Events.

Parameters
namestringrequired

The name of the event.
handlerFunctionrequired

The handler for the event.
Returnsvoid

options()

Gets the current timeline options.

Parameters none
ReturnsTimelineOptions

The currently specified options.

options(options)

Sets the timeline options.

Parameters
optionsTimelineOptionsrequired

Specifies the options to set.
ReturnsTimelineOptions

The currently specified options.

pan(direction, amount)

Pans the timeline in the manner specified. The panning range is limited and depends on the timeline data.

Parameters
direction'left' | 'right'required

Specifies the direction to pan the timeline in.
amountnumberdefault: 0.3

How far to pan the timeline. The distance is measured as a multiple of the current timeline range.
Returnsvoid

pin(entityId, pinned)

Pins or unpins the specified entities. Pinned entities are always shown separately from entity groups.

Parameters
entityIdstring | string[]required

The id or ids of the entities to set the pin state for.
pinnedbooleandefault: true

Controls if the entities should be pinned or unpinned.
Returnsvoid

ping(id, options)

Plays an animated pulse effect on the specified events.

Parameters
idstring | string[]required

The id or ids of the events to ping.
optionsobject

Options to control the animation.
colorstringdefault: '#909090'

The color to use for the animated effect.
mode'individual' | 'grouped'default: 'individual'

Whether the specified events should each have their own ping animation, or all events have a single outer ping animation.
repeatnumberdefault: 1

The number of times the animation should be repeated.
spreadnumberdefault: 42

The distance between the start and the end of the ping stroke, in pixels.
strokeWidthnumberdefault: 12

The width of the ping stroke at the end of the animation, in pixels.
timenumberdefault: 800

The time the animation should take, in milliseconds.
Returnsvoid

range()

Gets the range of time currently shown in the timeline. When the scale is wrapped, this is relative to the base range - see Scale Wrapping.

Parameters none
Returnsobject

An object containing the range of visible times:

- start the start of the visible time range, as a Date object.
- end the end of the visible time range, as a Date object.
- startNanoseconds the number of nanoseconds to add to start.
- endNanoseconds the number of nanoseconds to add to end.

range(start, end, startNanoseconds, endNanoseconds)

Sets the range of times currently shown by the timeline. When the scale is wrapped, this is relative to the base range - see Scale Wrapping. There are limits to the range that can be set, which depend on the timeline data.

Parameters
startDate | numberrequired

The start of the range as a Date in local time, or a millisecond number in UTC.
endDate | numberrequired

The end of the range as a Date in local time, or a millisecond number in UTC.
startNanosecondsnumber

The number of nanoseconds to add to start.
endNanosecondsnumber

The number of nanoseconds to add to end.
Returnsobject

An object containing the range of visible times, with the same shape as the getter above.

reveal()

Gets the event ids of all revealed events.

Parameters none
Returnsstring[]

reveal(revealIds)

Sets the underlying events to be revealed when the heatmap view is shown.

Parameters
revealIdsstring | string[]required

The event ids to reveal.
Returnsstring[]

The ids of the revealed events.

set(data)

Replaces the timeline data with the new data specified. Any existing items in the timeline will be removed. See Data Formats.

Parameters
dataTimelineDatarequired

The data to load into the timeline.
Returnsvoid

setContainer(element)

Sets the location of the timeline in the DOM. Set to null to temporarily remove the timeline.

Parameters
elementstring | HTMLElement | null

The DOM element that the chart should be appended to, or null to detach it.
Returnsvoid

setOrdering(orderingName)

Sets the type of entity ordering to use in the timeline.

Parameters
orderingName'firstevent' | 'lastevent' | 'keyorder' | 'alphabetical' | 'shorteneventlines'required

The name of the ordering to use.
Returnsvoid

zoom(direction)

Zoom the timeline in the manner specified. The zooming range is limited and depends on the timeline data.

Parameters
direction'in' | 'out'required

Specifies how to zoom the timeline.
Returnsvoid

## Handling Events

Nexus Timeline lets you respond to various events fired by the timeline, which can be triggered either by user interaction or by items changing in the timeline.

Use the `on()` function to attach an event handler to an event. To detach it, use the `off()` function.

When an event fires, any attached event handlers are passed a single object containing all the details of the event. To override the default behavior of an event, call the `preventDefault()` function in the event handler.

Most pointer events (click, context-menu, double-click, drag-*, hover, pointer-*, wheel) share a common shape: `button`, `defaultPrevented`, `endNanoseconds`, `endTime`, `eventIds`, `id`, `label`, `modifierKeys`, `pointerId`, `pointerType`, `preventDefault()`, `startNanoseconds`, `startTime`, `subItem`, `targetType`, `time`, `timeNanoseconds`, `x`, `y`. Fields specific to an event, or event types with additional behavior, are called out below.

click

Fires when the user clicks or taps on the timeline.

Default actions:

- Focus control - Focuses or unfocuses the entity row.
- Pin control - Pins or unpins the entity row.
targetType'cell' | 'entity' | 'entityGroup' | 'entityRun' | 'event' | 'eventSummary' | 'focus' | 'fold' | 'glyph' | 'labelAreaBorder' | 'lensControl' | 'lensScrollbar' | 'pin' | 'scale' | 'timeSeriesChart' | null

The type of the targeted item.

context-menu

Fires on a right click or a long press on the timeline.

Default action:

- Suppresses the click event.

double-click

Fires on a double click or a double tap on the timeline.

Default actions:

- On the background - Unfocuses any focused entity rows.
- On an entity row - Focuses or unfocuses the entity row.
- On the scale - Sets the timeline range to the `startTime` and `endTime` properties of the selected scale item.

drag-start

Fires when a drag is started. Use `setDragOptions` to set the dragging behavior.

Default actions:

- On the background - Pans the timeline.
- On the scale - Draws a marquee range. On `drag-end`, the default action is to zoom into the selected range.
- On the label area border - Adjusts the label area width.
dragType'lensScrollbar' | 'pan' | 'marqueeRange' | 'labelAreaWidth' | null

The type of drag.

setDragOptions(options)

Controls the dragging behavior.

Parameters
optionsDraggerOptions

Options to control the dragging behavior.
Returnsvoid

drag-move

Fires continuously as the cursor moves during a drag.
dragType'lensScrollbar' | 'pan' | 'marqueeRange' | 'labelAreaWidth' | null

The type of drag.

drag-end

Fires when the drag is finished and pointer is released, or when the drag is canceled. On touch devices this fires when the finger or pointing device is lifted.

Default action:

- On `MarqueeRange` drag type - the timeline will zoom into the selected range.
dragType'lensScrollbar' | 'pan' | 'marqueeRange' | 'labelAreaWidth' | null

The type of drag.

draw beta

Fires each time the timeline is drawn. The handler for this event is not passed any arguments.

focus

Fires when the list of focused items changes.
focusstring[]

The ids of items that are in focus.
whyChangeReason

The reason this event was fired:

- 'auto' - The event was triggered by internal Nexus Timeline state.
- 'user' - The event was triggered by user action.

highlight

Fires when the list of highlighted items changes.
highlightstring[]

The ids of the highlighted rows and entities.
whyChangeReason

The reason this event was fired:

- 'auto' - The event was triggered by internal Nexus Timeline state.
- 'user' - The event was triggered by user action.

hover

Fires when the user hovers over the timeline. Pass the `hover` property to the options() function to configure the hover delay.

key-down

Fires when the user presses a key.

Default actions:

- Escape key - Cancels an active drag.
- Shift key - Draws a marquee range when dragging.
keyCodenumber

The keyCode of the key pressed.

key-up

Fires when the user releases a key.
keyCodenumber

The keyCode of the key pressed.

lens

Fires when the user scrolls through the lens, changing the entity at the center of the lens. Is null when the lens is not visible.
lensstring | null

The id of the entity in the center of the lens or null if the lens is not shown.
whyChangeReason

The reason this event was fired: 'auto' or 'user'.

pin

Fires when an entity is pinned or unpinned.
pinstring[]

The ids of entities that are pinned.
whyChangeReason

The reason this event was fired: 'auto' or 'user'.

pointer-down

Fires when a pointer presses down on the timeline.

pointer-move

Fires continuously as the pointer moves on the timeline, or the timeline moves beneath the pointer.

Default action:

- On a time series chart - Highlights the nearest data point.

pointer-up

Fires when the pointer is released.

range

Fires when the time range shown in the timeline changes.
startDate

The time at the start of the timeline after the range has changed as a Date in local time. When the scale is wrapped, this is relative to the base range - see Scale Wrapping.
startNanosecondsnumber
endDate

The time at the end of the timeline after the range has changed as a Date in local time.
endNanosecondsnumber
whyChangeReason

The reason this event was fired: 'auto' or 'user'.

wheel

Fires continuously while the user is vertically or horizontally scrolling.

Default actions:

- Vertical scrolling on the background - Zooms the timeline.
- Vertical scrolling on the lens - Scrolls the lens up or down.
- Horizontal scrolling - Pans the timeline.
deltaModenumber

The unit of measurement for the delta value.
deltaXnumber
deltaYnumber

The number of units that the wheel scrolled in the y direction.

## Timeline Options

You can set various options and defaults on the timeline by passing an object to the `options()` function.

The `options()` function accepts an object with the following properties:
backgroundColorstringdefault: '#242c32'

The color of the timeline background.
controlsobject

Options relating to row controls.
focusobject

Options for the focus control on entity rows.
showbooleandefault: true

Whether to show the control.
pinobject

Options for the pin control on entity rows.
showbooleandefault: true

Whether to show the control.
entitiesobject

Options relating to entities.
glyphPosition'left' | 'right'default: 'left'

The position of the glyph.
labelBackgroundColorstring | nulldefault: null

The color to use for the background of entity labels. If null, backgroundColor is used.
showCirclesbooleandefault: falseDEPRECATED

Whether to show circles at the start of entity lines.
showLines'always' | 'individualEvents' | 'never'default: 'individualEvents'

Controls when to show entity lines:

- 'always' - Always show entity lines.
- 'individualEvents' - Show entity lines with individual events only, not with the heatmap.
- 'never' - Never show entity lines.
standardRowHeightnumberdefault: 24

Standard height of entity rows in px, with a minimum value of 14.
truncateLabelsAtnumberdefault: 40

The number of characters to truncate entity labels at. Set to 0 to disable truncation. Only applies when the label area width mode is set to auto.
eventsobject

Options relating to events.
heatmapColornull | string | string[] | HeatmapColorStep[] | HeatmapEventTypePriority[]default: null

Controls how heatmap cell colors are chosen:

- null - The default color scheme is used, based on the event or entity color and an alpha applied based on the cell's value.
- string - All cells will use the color specified, with an alpha applied based on the cell's value.
- string[] - The array of colors specified will be used to assign colors based on each cell's value within the distribution of the cells in the visible range.
- heatmapColorStep[] - Colors are assigned to cells based on the step values provided.
- heatmapEventTypePriority[] - Colors are assigned to cells if they include an event of the specified event type. Event types are prioritised by the index values of the array; the first index is given the highest priority.
heatmapDirection'any' | 'from' | 'to'default: 'any'

The direction of the joins at each entity row for the underlying events that the heatmap will show:

- 'any' - Shows a heatmap for all underlying event directions.
- 'from' - Only shows a heatmap for entity rows that are the source of their underlying events.
- 'to' - Only shows a heatmap for entity rows that are the target of their underlying events.
heatmapPaddingbooleandefault: true

Whether to apply padding to heatmap cells.
heatmapThresholdnumberdefault: 100

The number of visible events when the heatmap starts fading in.
heatmapValuestring | nulldefault: null

If a string, the value of the corresponding property on the event's data object is used for the heatmap. If null, the underlying event count is used.
joinStyle'auto' | 'horizontal'default: 'auto'

Controls how events are drawn:

- 'auto' - Automatically chooses the clearest way of drawing each event. Multi-directional events are drawn as a vertical line with horizontal arrowheads indicating the source/target role of each entity row, whereas uni-directional events are drawn as a single vertical arrow.
- 'horizontal' - All events are drawn as a vertical line with horizontal arrowheads indicating the source/target role of each entity row.
revealHeatmapAlphanumberdefault: 1

Alpha applied to fade out rows that have no revealed events.
showEventFoldsbooleandefault: true

Whether to show openable folds for events that occur at the same time. See the Event Folds docs for details.
showLines'all' | 'focus'default: 'all'

Controls when to show event lines:

- 'all' - Show event lines for all individual events.
- 'focus' - Only show event lines for focused entities.
focusobject

Options relating to focus behavior.
backgroundColorstringdefault: '#8b041b'

The background color to use for focused items.
reorderbooleandefault: true

Whether to reorder the entities on focus when the ordering is set to 'shorteneventlines'.
showEventsOnNeighborsbooleandefault: false

Controls if all events on neighbors of focused entities should be shown. For example, if entity A is focused and is linked to entity B via an event, this option controls if all events involving entity B should be shown.
fontFamilystringdefault: 'sans-serif'

The name of the font family to use across the timeline.
highlightColorstringdefault: '#515f6c'

The color to use for the background of highlighted entities, highlighted scale intervals and the marquee drag area. A translucent version of this color will be applied.
hovernumberdefault: 150

The number of milliseconds delay before the hover event is triggered.
labelAreaWidthLabelAreaWidth

Sets the mode of calculation for the width of the label area and the width, if the mode is fixed.
scaleGuideobject

Options relating to the scale guide.
lineColorstringdefault: '#e5e8eb'

The color of the line.
textColorstringdefault: '#e5e8eb'

The color of the text.
textFormatstringdefault: 'auto'

The date and time format. Set to auto to have the scale precision adapt to the current visible range. See Scale Localization for more details.
widthnumberdefault: 1

The width of the line in pixels.
snapDistancenumberdefault: 10

The distance in pixels to snap the line to events. Set to 0 to disable snapping.
showAtBottombooleandefault: false

Controls if the bottom time readout and scale guide line is shown.
showAtTopbooleandefault: false

Controls if the top time readout and scale guide line is shown.
scalesobject

Options relating to the timeline scales.
backgroundColorstring | nulldefault: null

If null, backgroundColor is used.
borderColorstring | nulldefault: '#e5e8eb'

The color of the scale borders. If null, backgroundColor is used.
dateOrder'dmy' | 'mdy'default: 'mdy'

The order of dates: 'dmy' for day-month-year, 'mdy' for month-day-year.
dateTimeFormatsobject

Specifies the formats for displaying dates and times in the scale. See Localization for more details. Available keys: `centiseconds`, `date`, `dateNoYear`, `dateNoYearTime`, `dateNoYearTimeSeconds`, `dateTimeSeconds`, `dayOfMonth`, `dayOfMonthTime`, `dayOfMonthTimeSeconds`, `fullDayOfWeek`, `fullDayOfWeekTime`, `fullDayOfWeekTimeSeconds`, `fullMonth`, `fullMonthYear`, `hundredMicroseconds`, `hundredNanoseconds`, `microseconds`, `milliseconds`, `nanoseconds`, `shortDayOfWeek`, `shortMonth`, `tenMicroseconds`, `tenNanoseconds`, `time`, `timeSeconds`, `timeSecondsTenths`, `timeMilliseconds`, `timeMicroseconds`, `timeNanoseconds`, `year`. Each is a string of formatting codes and/or literal characters, e.g. one property might be set as `'yyyy-MM-dd'`.
dateTimeNamesobject

Specifies names to use when displaying dates and times in the scale. See Localization for more details.
ampmNamesstring[]

The names of the AM and PM symbols.
fullDayOfWeekNamesstring[]

The full names of days of the week, starting with Sunday.
fullMonthNamesstring[]

The full names of months, starting with January.
fullMonthNamesInDatestring[]

The full names of months as part of a date, starting with January.
shortDayOfWeekNamesstring[]

The short names of days of the week, starting with Sunday.
shortMonthNamesstring[]

The short names of months, starting with January.
panLimit'auto' | 'off'default: 'auto'

Controls how far the user can pan: 'auto' limits the range the user can pan so data is always in view; 'off' allows the user to pan to anywhere on the timeline (use for lazy loading content).
showAtBottombooleandefault: true

Controls if the scale at the bottom of the timeline is shown.
showAtTopbooleandefault: true

Controls if the scale at the top of the timeline is shown.
textColorstringdefault: '#e5e8eb'

The color of the scale's text. Also changes the color of the markers and their labels.
textSizenumberdefault: 14

The text size of the scale.
twelveHourClockbooleandefault: true

Whether a 12-hour clock should be used. False specifies a 24-hour clock.
wrapping'off' | 'day' | 'week' | 'month' | 'year'default: 'off'

Controls Scale Wrapping, i.e. the way time is wrapped in the scale.
zoomOutLimit'auto' | objectdefault: 'auto'

Sets a limit for how far a user can zoom out. 'auto' - the limit is set by Nexus Timeline. Use the parameters to specify the limit - can be used for lazy loading content to improve performance and loading times for large datasets.
unit'year' | 'month' | 'week' | 'day' | 'hour' | 'minute' | 'second' | 'millisecond' | 'microsecond' | 'nanosecond'required

Sets the time interval of the limit.
valuenumberdefault: 1

Sets the multiple of the time interval.
showLensHighlightbooleandefault: true

Controls whether the lens highlight is shown.
showWarningsbooleandefault: true

Controls if timeline warning messages are displayed in the console.
timeSeriesChartsobject

Options relating to time series charts.
position'top' | 'bottom'default: 'top'

Position of time series charts in relation to the timeline.
sizePercentnumberdefault: 25

Percentage of the view height allocated to time series charts.

## Data Formats

Items in Nexus Timeline such as entities, events or time series charts are described as plain JavaScript objects whose properties configure the appearance of each item. Events also describe their relationship to other entities. The formats below describe the data structures used to define items in the timeline.

DraggerOptions

Options to set the drag.
type'lensScrollbar' | 'pan' | 'marqueeRange' | 'labelAreaWidth' | nullrequired

The type of drag:

- 'lensScrollbar' - Scrolls the lens.
- 'pan' - Pans the timeline.
- 'marqueeRange' - Draws a marquee range. On drag-end, the default action is to zoom into the selected range.
- 'labelAreaWidth' - Changes the width of the label area.
- null - No dragging behavior.

Entity

Defines an entity, an item drawn horizontally along the timeline.
colorstring

The color of the entity. If not specified, the value in the entity's type is used.
dataany

Property for storing custom data for the entity.
fadeOutsideRangeboolean

Controls if the entity line outside range of events should be faded.
fontIconFontIconDEPRECATED

Options to define the entity's font icon.
glyphboolean | Glyph

The glyph drawn for the entity's label. If false or not specified, no glyph is drawn.
labelstring

The text for the label of the entity. If not specified, the entity's id is used.
labelColorstring

The color of the entity labels. If not specified, the value in the entity's type is used.
lineWidthnumber

The line width in pixels. If not specified, the value in the entity's type is used.
typestringdefault: 'default'

The type of the entity as declared in the entityTypes object. If not specified, the 'default' type is used.

EntityPosition beta

An object describing the entity position in view coordinates, which are measured in pixels relative to the top left corner of the timeline.
x1number

The x position at the left edge of the row containing the entity.
x2number

The x value at the right edge of the row containing the entity.
y1number

The y value at the top of the row containing the entity.
y2number

The y value at the bottom of the row containing the entity.

EntityType

Specifies the appearance and behavior of types of entities.
baseTypestringdefault: 'default'

The name of the entity type that this type inherits any unspecified properties from. The default type cannot have a baseType.
colorstringdefault: '#3ebd93'

The color of entities of this type.
fadeOutsideRangebooleandefault: false

Controls if entity lines outside their range of associated events are faded.
fontIconFontIconDEPRECATED

Options to define the font icon for entities of this type.
glyphboolean | Glyph

The glyph drawn for the label of entities of this type. If false or not specified, no glyph is drawn.
groupBystring[]

An array specifying the names of properties on the entity's data object used for grouping entities of this type, innermost first. For example: ['city', 'state', 'country'] will group by city, then state, then country.
labelColorstringdefault: '#e5e8eb'

The label color for entities of this type.
lineWidthnumberdefault: 1

The line width in pixels for entities of this type.
ordernumber

A number specifying the display order for entities of this type. Entity types with lower values are placed higher. Entities with no specified order appear at the bottom.
prioritynumberDEPRECATED

Previously specified the priority for grouping entities of this type. Now has no effect.
typeGlyphboolean | Glyph

The glyph drawn for the type's label. If false or not specified, no glyph is drawn.
typeLabelstring | false

The label used for a group of the entities of this type. If false, no label is shown. If not specified, the type name is used.

Event

Defines an event, an item drawn on or between entities at a particular time.
colorstring | 'from' | 'to' | 'entity' | 'inverse'

The color of the event. Can be either a single color or one of the following values. Also applies to events with more than 2 entities. If not specified, the value in the event's type is used.

- 'from' - Event takes its color from its first 'from' entity.
- 'to' - Event takes its color from its first 'to' entity.
- 'entity' - Event has a color gradient matching the color of each entity it joins with.
- 'inverse' - Event has a color gradient with each end matching the opposite entity's color. For events with more than 2 entities, the color gradient follows the 'from' coloring behavior.
dataany

Property for storing custom data for the event.
entityIdsstring[] | { from: string | string[]; to?: string | string[] }required

The ids of entities connected to the event. An event must have at least one connected entity. entityIds may be provided as:

- An array of entity ids, where the event is directed from the first entity to the rest of the entities.
- An object with from and to properties which determine the event direction in relation to each entity. These properties can be either a single string entity id, or an array of entity ids.
fontIconFontIcon

Options to define the event's font icon.
lineWidthnumber | stringdefault: 1.5

The width of the event line. If a number, used directly as the line width in px units. If a string, the value of the corresponding property on the event's data object is used instead, and an adjustment is applied to even the distribution of line widths throughout the dataset. If not specified, the value in the event's type is used.
showArrowsboolean

Controls if arrows on the event are shown. If not specified, the value in the event's type is used.
timeDate | number | TimeRangerequired

Either a Date in local time, a millisecond number in UTC, or a TimeRange object.
timeNanosecondsnumber

The number of nanoseconds to add to the time value.
typestring

The type of the event as declared in the eventTypes object. If not specified, the 'default' type is used.

EventModifierKeys

A dictionary detailing which modifier keys were pressed when the event occurred.
altboolean

If an alt key was held down when the event occurred.
consistentCtrlboolean

If a consistent control key was held down when the event occurred. cmd key on MacOS, ctrl key on other OSs.
ctrlboolean

If a control key was held down when the event occurred.
metaboolean

If the meta key was held down when the event occurred.
shiftboolean

If a shift key was held down when the event occurred.

EventPosition beta

An object describing the event position in view coordinates, which are measured in pixels relative to the top left corner of the timeline.
x1number

The x position corresponding to the start time of the event.
x2number

The x position corresponding to the end time of the event.
y1number

The y value of the top of the event.
y2number

The y value of the bottom of the event.
wrappedSegments{ x1: number; x2: number }[]

This property only applies when using Scale Wrapping. An array containing the x positions corresponding to the start and end times for each segment, ordered from left to right as they appear on the timeline. For most events, there is only one segment, so can be ignored.

EventType

Defines the appearance of types of events.
baseTypestringdefault: 'default'

The name of the event type that this type inherits any unspecified properties from. The default type cannot have a baseType.
colorstring | 'from' | 'to' | 'entity' | 'inverse'default: 'entity'

The color of events of this type, either a single color or one of these values. Also applies to events with more than 2 entities.

- 'from' - Event takes its color from its first 'from' entity.
- 'to' - Event takes its color from its first 'to' entity.
- 'entity' - Event has a color gradient matching the color of each entity it joins with.
- 'inverse' - Event has a color gradient with each end matching the opposite entity's color. For events with more than 2 entities, the color gradient follows the 'from' coloring behavior.
fontIconFontIcon

Options to define the font icon for events of this type.
lineWidthnumber | stringdefault: 1.5

The width of the line for events of this type. If a number, used directly as the line width in px units. If a string, the value of the corresponding property on the event's data object is used instead, and an adjustment is applied to even the distribution of the line widths throughout the dataset.
showArrowsbooleandefault: true

Controls if arrows should be shown on events of this type.

ExportResult

An object containing an image data URL.
urlstring

The URL containing the blob url for the exported image.

FontIcon

Defines the attributes of a font icon.
colorstring

The color of the font icon. Default is the timeline's background color.
dxnumberdefault: 0

The horizontal offset as a percentage of the font icon's size.
dynumberdefault: 0

The vertical offset as a percentage of the font icon's size.
fontFamilystring

The name of the icon font family.
fontWeightnumber | stringdefault: 'normal'

The weight of the font.
scalenumberdefault: 1

The scale factor of the font icon.
textstring

The text of the font icon. Can be an escaped character code or the icon character itself.

Glyph

Defines the attributes of a glyph.
colorstring

The color of the glyph.
fontIconFontIcon

The font icon that is drawn on the glyph.

HeatmapColorStep

Defines a color to be used for heatmap cells with a value greater than or equal to the step value.
colorstringrequired

The color to be used for heatmap cells that are greater than or equal to the step value.
valuenumberrequired

The step value.

HeatmapEventTypePriority

Defines a color to be used for a heatmap cell that includes an event of the specified type.
colorstringrequired

The color to be used for the heatmap cell.
eventTypestringrequired

The event type that one of the heatmap cells underlying events must include.

LabelAreaWidth

An object containing the mode of calculation for the width of the label area and the width.
mode'auto' | 'fixed'

The mode of calculation for the width of the label area: 'auto' - The width is calculated automatically based on the visible entities. 'fixed' - The width is fixed, but draggable.
widthnumber

The width of the label area.

Marker

Defines a marker drawn across the timeline at a specified time.
colorstring

The color of the marker circle and line.
fontIconFontIcon

Options to define the marker's font icon.
labelstringrequired

The text for the label of the marker.
labelColorstring

The color of the marker label.
showAtBottomboolean

Whether to show the marker label and circle at the bottom of the timeline.
showAtTopboolean

Whether to show the marker label and circle at the top of the timeline.
showLineboolean

Whether to show the vertical marker line.
timeDate | number | TimeRangerequired

The time that the marker is located at, either a Date in local time, a millisecond number in UTC, or a TimeRange object.
timeNanosecondsnumber

The number of nanoseconds to add to the time value.

SubItem

An object describing the targeted sub-item.
indexnumber

The index of the sub-item.
subIdstring

Encoded information unique to the sub-item.
timeDate

The time property of the sub-item.
timeNanosecondsnumber

The number of nanoseconds to add to the time value.
valuenumber

The value property of the sub-item.
xnumber

The distance from the left edge of the Timeline element to the center of the sub-item.
ynumber

The distance from the top edge of the Timeline element to the center of the sub-item.
widthnumber

The width of the sub-item in pixels.
heightnumber

The height of the sub-item in pixels.

TimelineData

Defines the data to load into the timeline.
entitiesobjectrequired

A dictionary of entities to be displayed in the timeline, where the keys are the entity ids and the values are Entity objects. Ids must be unique across both entities and events.
entityTypesobject

A dictionary of entity types, where the keys are the entity type names and the values are EntityType objects. May specify properties for the built-in 'default' entity type.
eventsobjectrequired

A dictionary of events to be displayed in the timeline, where the keys are the event ids and the values are Event objects. Ids must be unique across both entities and events.
eventTypesobject

A dictionary of event types, where the keys are the event type names and the values are EventType objects. May specify properties for the built-in 'default' event type.
ordering'firstevent' | 'lastevent' | 'keyorder' | 'alphabetical' | 'shorteneventlines'default: 'shorteneventlines'

The ordering of entity groups, and entities within a group:

- 'alphabetical' - Order alphabetically by the first letter of the entity labels.
- 'firstevent' - Order by the time of the first event associated with the entity.
- 'lastevent' - Order by the time of the last event of each entity (ascending).
- 'keyorder' - Order by the indices of the entities data object.
- 'shorteneventlines' - Order to shorten the vertical event lines between entities.
timeSeriesChartsobject

A dictionary of time series charts, where the keys are the time series chart ids and the values are TimeSeriesChart objects. Ids must be unique.
timeSeriesChartStacksobject

A dictionary of time series chart stacks, where the keys are the time series chart stack ids and the values are TimeSeriesChartStack objects. Ids must be unique.

TimeRange

A range of time.
endDate | numberrequired

The end of the time range as a Date in local time, or a millisecond number in UTC.
endNanosecondsnumber

The number of nanoseconds to add to the end time value.
startDate | numberrequired

The start of the time range as a Date in local time, or a millisecond number in UTC.
startNanosecondsnumber

The number of nanoseconds to add to the start time value.

TimeSeriesChart

Defines a time series chart.
colorstring

The color of the line connecting data points in the time series chart. An alpha value is applied to the area under the chart.
dataTimeSeriesChartDataPoint[]required

The time series data.
fillAreaAlphanumberdefault: 0.3

The alpha value applied to the area under the time series chart line. Set to 0 to remove the shaded area.
labelstring

The label of the time series chart. The label is not shown if the chart is in a stack.
labelColorstring

The color of the label.
lineStyle'solid' | 'dashed'default: 'solid'

The style of line connecting data points in the time series chart.
type'linear' | 'step'default: 'linear'

The type of line connecting data points in the time series chart.

TimeSeriesChartDataPoint

A data point in a time series chart.
timeDate | numberrequired

Either a Date in local time or a millisecond number in UTC.
timeNanosecondsnumber

The number of nanoseconds to add to the time value.
valuenumberrequired

The value of the data point.

TimeSeriesChartStack

Defines a time series chart stack.
chartIdsstring[]required

The ids of the time series charts included in the stack.
labelstring

The label for the time series chart stack.
labelColorstring

The color of the label for the time series chart stack.

## Color Formats

Colors can be specified as a string in several formats:

- One of the CSS named colors, e.g. 'red'
- Shorthand hexadecimal colors, e.g. '#F00'
- Hexadecimal colors, e.g. '#FF0000'
- rgb or rgba formats, e.g. 'rgb(255, 0, 0)' or 'rgba(255, 0, 0, 0.5)'
