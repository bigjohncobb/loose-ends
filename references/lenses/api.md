# Lens: api (in-app vs. integration surface)

**The question:** the feature works in the UI. Is it also reachable by API, webhook or the common integration platforms, for users who want to connect it to their stack?

Skip, or narrow to "internal API parity", when CONTEXT.md says there's no public API and none is planned.

## Probes (per entity)
1. **API parity:** for each UI action in the inventory, is there an API equivalent? List the UI actions with no endpoint.
2. **Read access:** list, filter and paginate, fetch one, and include related data. Can an integrator get changes since a timestamp (`updated_since`, cursors)?
3. **Events out:** do webhooks (or an event stream) fire when records are created, changed or deleted, and on the key status transitions? Are they signed, retried, and visible in a delivery log?
4. **Auth for integrations:** API keys or tokens scoped per user or org, OAuth for third-party apps, scopes or read-only keys, rotation and revocation by the user (without an admin)?
5. **Docs:** an OpenAPI or GraphQL schema, published docs, examples. An undocumented endpoint is a Support finding.
6. **Integration platforms:** Zapier, Make or n8n apps, native integrations (Slack, Google, Microsoft, accounting tools) where the domain calls for them.
7. **Limits:** rate limits documented, bulk endpoints for volume (see bulk), idempotency keys for create calls.

## Signals it exists
- `api/`, `/v1/`, `ApiController`, `rest_framework`, `serializers`, `FastAPI`, `@nestjs/swagger`, `openapi`, `swagger`, GraphQL `schema`/`resolvers`, `tRPC` (often internal only), `jsonapi`.
- Webhooks: `webhook`, `WebhookEndpoint`, `deliveries`, `signature`, `hmac`, `svix`, outbound `HTTP POST` in jobs after model callbacks.
- Auth: `api_key`, `personal_access_token`, `doorkeeper`, `oauth`, `scopes`, `bearer`.

```bash
grep -rniE "api/|/v[0-9]/|openapi|swagger|graphql|resolver|serializer|webhook|hmac|signature|api_key|access_token|doorkeeper|oauth|scope|zapier|idempoten" --include=* <src dirs> | head -100
```

Note: an internal API used by the SPA front end isn't a public integration surface unless it's documented and authenticates with tokens. Say which it is.

## Typical gaps
- The API covers create and read but not the domain actions the UI has (approve, send, close).
- No webhooks, so integrators poll; or webhooks exist for create but not for status changes.
- Webhooks fire with no signature, no retries and no delivery log for users to debug.
- API keys can only be created by an admin, or have full access with no scopes.
- No `updated_since` or cursor, so syncing means pulling everything.
- Endpoints exist but aren't documented.
- No idempotency on create, so retried calls duplicate records.

## Don't flag
- Admin-only or internal operations that integrators shouldn't touch.
- Integration platforms the user base doesn't use. Ask CONTEXT.md who the users are.

## Severity hints
High when the product promises integrations (docs, sales copy, CONTEXT.md) but core entities or events are missing, or when webhook payloads are unsigned (a security smell; Blocker if they carry sensitive data to unverified URLs). Medium for partial parity or missing change tracking. Low for docs gaps (a Support issue) and extra platforms.
