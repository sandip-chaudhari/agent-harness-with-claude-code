# Goodbye endpoint

## Goal

Add a GET /goodbye endpoint to hello-world-api.

## Requirements

- GET /goodbye returns 200.
- Without a name query parameter, it returns { "message": "Goodbye, World!" }.
- With ?name=Alice, it returns { "message": "Goodbye, Alice!" }.
- Existing /hello behavior must continue to work.
- Unknown routes must continue to return 404.

## Acceptance criteria

- Unit tests cover /goodbye with and without a name parameter.
- Regression tests still pass for /hello and unknown routes.
- QE can verify the endpoint with curl against the running app.