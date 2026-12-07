# Buyer Intel Feeds connector

Remote MCP server used by Public Ledg3r. Tools: `feeds_fetch {url, chunk}` and `feeds_status {}`.
Only Find a Tender, Contracts Finder and Planning Data URLs are fetched.
Scotland and Wales are covered too: `api.publiccontractsscotland.gov.uk` and `api.sell2wales.gov.wales`
(`/v1/Notices?dateFrom=mm-yyyy&noticeType=N&outputType=0`, one calendar month and one notice type a call, OCDS release packages).
Northern Ireland's eTendersNI has no public feed, so it is not on the list.

Run: `npm install && FEEDS_TOKEN=<secret> npm start` (port 8787, endpoint `/mcp`, health `/healthz`).
Host it at a public HTTPS address (Render, Fly, Railway, Vercel Functions, a tunnel), then in claude.ai:
Settings > Connectors > Add custom connector, named exactly `Buyer Intel Feeds`, URL `https://<host>/mcp?token=<secret>`.
