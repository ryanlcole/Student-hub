# Student Hub widgets

This is a manually installed Scriptable launcher, not a native Student Hub WidgetKit extension. It does not read Safari localStorage, call an API, scrape websites or show personal records.

1. Copy the contents of student-hub.js into a new script in Scriptable.
2. Add a Scriptable small or medium widget to the iPhone Home Screen and choose the script.
3. Optional: enter a Widget Parameter such as Tasks, Calendar, Library, Study, Community or Life. A small widget opens its configured section; a medium widget offers quick links (actual layout must be tested on device).
4. A tap opens Student Hub via its public URL and section hash. No personal values appear in the URL.

References: Apple WidgetKit documentation https://developer.apple.com/documentation/widgetkit/ and Scriptable API https://docs.scriptable.app/ . Native custom widgets require an iOS app extension; live private data requires authorization and separate secure storage. Do not use public GitHub files as a student-data endpoint.
