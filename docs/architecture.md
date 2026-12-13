# Architecture

The browser loads a static HTML shell through `app/routes.py`, then fetches JSON from the same origin. The router selects the response based on method and path. The store returns immutable report objects, filters narrow the collection, and `app/serialization.py` serializes the result. The seeded collection resets on restart and has no production data.

The HTTP adapter owns JSON encoding and body length. Domain filtering is intentionally independent of WSGI so it can be unit-tested without running a server.
