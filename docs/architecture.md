# Architecture

The browser loads a static HTML shell from `app/ui.py`, then fetches JSON from the same origin. `app/routes.py` selects the response based on method and path. The store returns immutable report objects, filters narrow the collection, and the presentation layer serializes the result. The seeded collection resets on restart and has no production data.

The HTTP adapter owns JSON encoding and body length. Domain filtering is intentionally independent of WSGI so it can be unit-tested without running a server.
