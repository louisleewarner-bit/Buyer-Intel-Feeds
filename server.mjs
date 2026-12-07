// Buyer Intel Feeds: a small remote MCP server for Public Ledg3r.
// Tools: feeds_fetch {url, chunk} and feeds_status {}.
// A feed page is fetched on chunk 0, gzipped, base64'd, held for a few minutes and served in slices.
import express from "express";
import { gzipSync } from "node:zlib";
import https from "node:https";
import tls from "node:tls";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { z } from "zod";

const PORT = Number(process.env.PORT || 8787);
const TOKEN = process.env.FEEDS_TOKEN || "";          // optional: require ?token=... or Bearer
const SLICE = 400_000;                                  // base64 characters per slice
const HOLD_MS = 5 * 60_000;
// Scotland and Wales: the OCDS APIs of Public Contracts Scotland and Sell2Wales (month + notice type lists, no sign-in)
const DEVOLVED = new Set(["api.publiccontractsscotland.gov.uk", "api.sell2wales.gov.wales"]);
const ALLOWED = new Set(["www.find-tender.service.gov.uk", "www.contractsfinder.service.gov.uk", "www.planning.data.gov.uk", "planning.data.gov.uk", ...DEVOLVED]);
// Both of those hosts send their own certificate without the issuing one, so Node cannot finish the check a browser completes
// by itself. This is that missing public certificate (Sectigo Public Server Authentication CA DV R36, valid to 21 March 2036,
// signed by a root Node already trusts). It is added to the trusted set for those two hosts only; checking stays on.
const DEVOLVED_CHAIN = `-----BEGIN CERTIFICATE-----
MIIGTDCCBDSgAwIBAgIQOXpmzCdWNi4NqofKbqvjsTANBgkqhkiG9w0BAQwFADBf
MQswCQYDVQQGEwJHQjEYMBYGA1UEChMPU2VjdGlnbyBMaW1pdGVkMTYwNAYDVQQD
Ey1TZWN0aWdvIFB1YmxpYyBTZXJ2ZXIgQXV0aGVudGljYXRpb24gUm9vdCBSNDYw
HhcNMjEwMzIyMDAwMDAwWhcNMzYwMzIxMjM1OTU5WjBgMQswCQYDVQQGEwJHQjEY
MBYGA1UEChMPU2VjdGlnbyBMaW1pdGVkMTcwNQYDVQQDEy5TZWN0aWdvIFB1Ymxp
YyBTZXJ2ZXIgQXV0aGVudGljYXRpb24gQ0EgRFYgUjM2MIIBojANBgkqhkiG9w0B
AQEFAAOCAY8AMIIBigKCAYEAljZf2HIz7+SPUPQCQObZYcrxLTHYdf1ZtMRe7Yeq
RPSwygz16qJ9cAWtWNTcuICc++p8Dct7zNGxCpqmEtqifO7NvuB5dEVexXn9RFFH
12Hm+NtPRQgXIFjx6MSJcNWuVO3XGE57L1mHlcQYj+g4hny90aFh2SCZCDEVkAja
EMMfYPKuCjHuuF+bzHFb/9gV8P9+ekcHENF2nR1efGWSKwnfG5RawlkaQDpRtZTm
M64TIsv/r7cyFO4nSjs1jLdXYdz5q3a4L0NoabZfbdxVb+CUEHfB0bpulZQtH1Rv
38e/lIdP7OTTIlZh6OYL6NhxP8So0/sht/4J9mqIGxRFc0/pC8suja+wcIUna0HB
pXKfXTKpzgis+zmXDL06ASJf5E4A2/m+Hp6b84sfPAwQ766rI65mh50S0Di9E3Pn
2WcaJc+PILsBmYpgtmgWTR9eV9otfKRUBfzHUHcVgarub/XluEpRlTtZudU5xbFN
xx/DgMrXLUAPaI60fZ6wA+PTAgMBAAGjggGBMIIBfTAfBgNVHSMEGDAWgBRWc1hk
lfmSGrASKgRieaFAFYghSTAdBgNVHQ4EFgQUaMASFhgOr872h6YyV6NGUV3LBycw
DgYDVR0PAQH/BAQDAgGGMBIGA1UdEwEB/wQIMAYBAf8CAQAwHQYDVR0lBBYwFAYI
KwYBBQUHAwEGCCsGAQUFBwMCMBsGA1UdIAQUMBIwBgYEVR0gADAIBgZngQwBAgEw
VAYDVR0fBE0wSzBJoEegRYZDaHR0cDovL2NybC5zZWN0aWdvLmNvbS9TZWN0aWdv
UHVibGljU2VydmVyQXV0aGVudGljYXRpb25Sb290UjQ2LmNybDCBhAYIKwYBBQUH
AQEEeDB2ME8GCCsGAQUFBzAChkNodHRwOi8vY3J0LnNlY3RpZ28uY29tL1NlY3Rp
Z29QdWJsaWNTZXJ2ZXJBdXRoZW50aWNhdGlvblJvb3RSNDYucDdjMCMGCCsGAQUF
BzABhhdodHRwOi8vb2NzcC5zZWN0aWdvLmNvbTANBgkqhkiG9w0BAQwFAAOCAgEA
YtOC9Fy+TqECFw40IospI92kLGgoSZGPOSQXMBqmsGWZUQ7rux7cj1du6d9rD6C8
ze1B2eQjkrGkIL/OF1s7vSmgYVafsRoZd/IHUrkoQvX8FZwUsmPu7amgBfaY3g+d
q1x0jNGKb6I6Bzdl6LgMD9qxp+3i7GQOnd9J8LFSietY6Z4jUBzVoOoz8iAU84OF
h2HhAuiPw1ai0VnY38RTI+8kepGWVfGxfBWzwH9uIjeooIeaosVFvE8cmYUB4TSH
5dUyD0jHct2+8ceKEtIoFU/FfHq/mDaVnvcDCZXtIgitdMFQdMZaVehmObyhRdDD
4NQCs0gaI9AAgFj4L9QtkARzhQLNyRf87Kln+YU0lgCGr9HLg3rGO8q+Y4ppLsOd
unQZ6ZxPNGIfOApbPVf5hCe58EZwiWdHIMn9lPP6+F404y8NNugbQixBber+x536
WrZhFZLjEkhp7fFXf9r32rNPfb74X/U90Bdy4lzp3+X1ukh1BuMxA/EEhDoTOS3l
7ABvc7BYSQubQ2490OcdkIzUh3ZwDrakMVrbaTxUM2p24N6dB+ns2zptWCva6jzW
r8IWKIMxzxLPv5Kt3ePKcUdvkBU/smqujSczTzzSjIoR5QqQA6lN1ZRSnuHIWCvh
JEltkYnTAH41QJ6SAWO66GrrUESwN/cgZzL4JLEqz1Y=
-----END CERTIFICATE-----`;
const store = new Map();                                // url -> {parts, at}
const started = Date.now();
let fetched = 0;

function checkUrl(u) {
  let x; try { x = new URL(u); } catch { throw new Error("site_error: not a valid URL"); }
  if (x.protocol !== "https:" || !ALLOWED.has(x.hostname)) throw new Error("site_error: host not allowed: " + x.hostname);
  return x.href;
}
// fetch() cannot be given an extra certificate without another package, so the two devolved hosts go through node:https
function getDevolved(href, headers) {
  return new Promise((resolve, reject) => {
    const req = https.get(href, { headers, ca: [...tls.rootCertificates, DEVOLVED_CHAIN], timeout: 28_000 }, r => {
      const parts = []; r.on("data", c => parts.push(c)); r.on("error", reject);
      r.on("end", () => resolve({ status: r.statusCode, ok: r.statusCode >= 200 && r.statusCode < 300, arrayBuffer: async () => Buffer.concat(parts) }));
    });
    req.on("timeout", () => req.destroy(Object.assign(new Error("timed out"), { name: "TimeoutError" })));
    req.on("error", reject);
  });
}
const sweep = () => { const t = Date.now(); for (const [k, v] of store) if (t - v.at > HOLD_MS) store.delete(k); };
const ok = obj => ({ structuredContent: obj, content: [{ type: "text", text: JSON.stringify(obj) }] });
const fail = msg => ({ isError: true, content: [{ type: "text", text: msg }] });

function build() {
  const s = new McpServer({ name: "Buyer Intel Feeds", version: "2.0.0" });
  s.registerTool("feeds_status", { description: "Health check for the connector.", inputSchema: {} }, async () =>
    ok({ ok: true, version: "2.0.0", uptimeSeconds: Math.round((Date.now() - started) / 1000), fetched, hosts: [...ALLOWED] }));
  s.registerTool("feeds_fetch", {
    description: "Fetch one public feed page. Chunk 0 fetches it afresh; later chunks read the rest from the held copy. Returns {data, encoding:'gzip+base64', chunks}.",
    inputSchema: { url: z.string(), chunk: z.number().int().min(0).default(0) },
  }, async ({ url, chunk }) => {
    sweep();
    let href; try { href = checkUrl(url); } catch (e) { return fail(e.message); }
    // Serverless-safe: a held copy is used when this instance has one, otherwise the page is fetched again
    let held = chunk === 0 ? null : store.get(href);
    if (!held) {
      let res, err;
      for (let attempt = 0; attempt < 2 && !res; attempt++) {   // two tries of 28s each, inside the client's 60s limit
        const headers = { accept: "application/json", "user-agent": "BuyerIntelFeeds/2.0" };
        try { res = DEVOLVED.has(new URL(href).hostname) ? await getDevolved(href, headers) : await fetch(href, { headers, signal: AbortSignal.timeout(28_000) }); }
        catch (e) { err = e; }
      }
      if (!res) return fail((err && err.name === "TimeoutError" ? "timeout: " : "network: ") + (err && err.message || err));
      if (res.status === 429) return fail("rate_limited: the site asked us to wait");
      if (!res.ok && res.status >= 500) return fail("site_error: HTTP " + res.status);
      const b64 = gzipSync(Buffer.from(await res.arrayBuffer())).toString("base64");
      const parts = []; for (let i = 0; i < b64.length; i += SLICE) parts.push(b64.slice(i, i + SLICE));
      if (!parts.length) parts.push("");
      held = { parts, at: Date.now() }; store.set(href, held); fetched++;
    }
    if (chunk >= held.parts.length) return fail("expired: no such slice");
    return ok({ data: held.parts[chunk], encoding: "gzip+base64", chunks: held.parts.length, chunk });
  });
  return s;
}

const app = express();
app.use(express.json({ limit: "1mb" }));
app.get("/healthz", (_q, r) => r.type("text").send("ok"));
app.post("/mcp", async (req, res) => {
  if (TOKEN) {
    const got = (req.headers.authorization || "").replace(/^Bearer\s+/i, "") || req.query.token;
    if (got !== TOKEN) return res.status(401).json({ error: "unauthorised" });
  }
  const server = build(), transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined });
  res.on("close", () => { transport.close(); server.close(); });
  await server.connect(transport);
  await transport.handleRequest(req, res, req.body);
});
app.all("/mcp", (_q, r) => r.status(405).json({ error: "POST only" }));
if (!process.env.VERCEL) app.listen(PORT, () => console.log("Buyer Intel Feeds listening on :" + PORT));
export default app;
