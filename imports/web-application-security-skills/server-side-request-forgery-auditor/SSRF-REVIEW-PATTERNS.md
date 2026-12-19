# SSRF Review Patterns

Framework-neutral guidance for identifying and reviewing server-side request forgery risks.
Use only authorized applications and controlled test infrastructure. Never probe internal
networks, cloud metadata services, or third-party systems unless they are explicitly in scope.

## 1. URL import and fetch features
**Where to look:** Import-from-URL, avatar fetchers, document conversion, preview cards,
web page screenshots, and remote file ingestion.

**Review:** Trace how the URL is parsed, normalized, resolved, redirected, and connected.
Check scheme allowlists, hostname validation, DNS resolution, IP-range restrictions, and
redirect revalidation.

**Safe validation:** Point the feature only at a tester-controlled canary server and verify
whether a request occurs. Use a benign response with no internal data.

## 2. Webhooks and callback URLs
**Where to look:** User-configurable webhook destinations, notification callbacks, OAuth
metadata fetches, and integration setup.

**Review:** Confirm destination allowlists, DNS/IP validation at connection time, redirect
policy, secret handling, and isolation of outbound requests.

**Safe validation:** Use a controlled endpoint under the tester's control. Do not redirect
to private, loopback, link-local, or third-party destinations.

## 3. Document and media processing
**Where to look:** PDF generation, office document previews, image conversion, SVG
rendering, feed readers, and media transcoding.

**Review:** Determine whether parsers can resolve external resources, load remote fonts or
images, or invoke network-capable plugins. Check sandboxing and egress restrictions.

**Safe validation:** Use a local fixture or controlled canary resource in a test environment.
Do not use payloads intended to read local files, reach internal services, or exhaust resources.

## 4. Cloud and service integrations
**Where to look:** Cloud storage importers, repository integrations, monitoring connectors,
and internal service discovery.

**Review:** Check whether user-controlled destinations can influence service credentials,
request headers, or routing. Confirm that cloud credentials are not forwarded to arbitrary
hosts and that egress is restricted.

**Safe validation:** Review code/configuration and use mocked services. Do not query
metadata endpoints or attempt to obtain cloud credentials.

## 5. DNS and redirect handling
**Where to look:** Host allowlists, URL shorteners, redirect chains, and asynchronous
fetch jobs.

**Review:** Check canonicalization, IDNA handling, DNS rebinding resistance, resolution
pinning, redirect revalidation, and time-of-check/time-of-use gaps.

**Safe validation:** Use a domain and DNS configuration controlled by the tester in an
approved environment. Do not use third-party DNS rebinding infrastructure against production.

## 6. Blind SSRF observability
**Where to look:** Features that fetch resources asynchronously or return only a job ID.

**Review:** Determine whether outbound requests are observable through application logs,
controlled canary logs, or documented job status. Verify that correlation IDs are retained
without exposing secrets.

**Safe validation:** Trigger only a single benign request to a controlled canary and stop
once the request is confirmed. Do not attempt internal port scans or service enumeration.

## Defensive controls
- Allowlist schemes and destinations where possible.
- Resolve and validate all A/AAAA results and reject prohibited address ranges.
- Revalidate every redirect and bind validation to the actual connection.
- Apply outbound network egress controls independent of application validation.
- Use isolated workers, short timeouts, response-size limits, and no ambient credentials.
- Avoid forwarding cookies, authorization headers, or cloud credentials to fetched URLs.
- Log destination decisions safely, with secrets and sensitive query values redacted.

## Evidence and stop conditions
Record the in-scope feature, controlled destination, request timestamp/correlation ID, and
minimal canary evidence. Stop after confirming an outbound request. Do not access internal
resources, enumerate ports, retrieve local files, or test third-party destinations without
separate explicit authorization.
