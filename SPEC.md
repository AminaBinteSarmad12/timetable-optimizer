\# Timetable Optimizer (B01)



\## Problem

Create clash-free university timetables and repair them when a room or teacher becomes unavailable.



\## Inputs

Rooms (capacity, type), teachers (availability, preferences), sections (size), courses (weekly classes, teacher, section).



\## Output

Day, time and room for every class, plus a score report.



\## Hard constraints

\- No teacher, room or section clashes

\- Room is large enough and of the correct type

\- Teacher is available



\## Preferences

Avoid early or late classes, reduce gaps, spread courses across the week.



\## Acceptance tests

\- Feasible data gives zero clashes

\- Impossible data is reported clearly

\- Room closure gives a valid repair or says none exists

