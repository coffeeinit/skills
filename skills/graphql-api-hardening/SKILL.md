---
name: graphql-api-hardening
description: "Schema-first GraphQL (gqlgen) with thin resolvers, cost/depth/batch limits, object+field authz, error handling, persisted ops, safe CDN caching. Use building/reviewing any GraphQL API, Shopify Admin vs Storefront study, or federation decision."
metadata:
  version: "1.0.0"
---

# GraphQL API Hardening

GraphQL = API boundary, not database, not security shortcut. Domain logic lives in app methods, reusable without GraphQL.

## Build
1. Schema first: types (Product, Variant, Price), explicit mutation input types. No mass-assign of ownership/price/status.
2. Resolvers thin: validate, authorize, call app method. Authz also inside app method (defence in depth).
3. Pagination bounded on every list. Inspect nested fetching for N+1; batch/dataloader where measured.

## Bound every request
- Depth, complexity/cost, returned amount, execution time, HTTP body size, page size.
- Cap/reject multi-operation batching and alias fan-out (rate-limit evasion).
- Prod: introspection/GraphiQL off or auth-only. No debug/stack traces to clients.
- Count GraphQL errors separately: HTTP 200 can still be failure. Check top-level errors AND mutation userErrors (Shopify pattern).
- Cross-user test mandatory: user A cannot read/change user B order/share; forbidden field/mutation denied.

## Caching + federation (later, only on evidence)
- Public catalog only: GET queries (never mutations), persisted/trusted operation IDs, Cache-Control + ETag, cache key includes operation + locale/currency variables. Never shared-cache cart/order/account/personalised data. Test invalidation after edit.
- One graph until separate ownership/deployment justifies federation (Netflix 2020 case study). Then: schema registry, composition + backward-compat CI, field ownership, field-usage before deprecation, authz per subgraph. ACGs were prototype, not deployed - do not cite as fact.

## Shopify distinction (study, do not conflate)
- Storefront API: buyer-facing, GraphQL-only, cartCreate returns checkoutUrl.
- Admin API: apps/integrations, versioned POST /admin/api/{version}/graphql.json, server-only token, least scopes, quarterly versions, query cost/throttle. Separate credentials/responsibilities.

## Done check
- [ ] Schema/resolver/app boundaries explainable
- [ ] Limits + pagination tested, over-budget rejected
- [ ] Cross-user + forbidden-field tests pass
- [ ] Errors counted apart from HTTP status
