---
name: design-for-trust
description: Apply when designing or reviewing authentication, authorization, sessions, service-to-service identity, tokens, IAM roles and policies, federation (OIDC/SAML/OAuth), secrets distribution and rotation, or any decision about whether a request should be trusted.
---

# Design for Trust

Trust no request by location or shared secret; make every request prove who it is, what it may do, and that both are still valid now.

## Principles

- **Grant least privilege, forbidden by default:** every permission is an explicit, named allow.
- **Deny when verification fails** (IdP down, policy timeout, bad or expired token): uncertainty is never permission.
- **Put an expiry on every operational credential, sized to its task,** and renew automatically.
- **Split critical workflows across independent identities** (separation of duties) so one compromise cannot complete them.
- **Give every actor (human, service, pod, AI agent) a distinct identity and attribute every action to it,** never to an IP or shared account.

## Authentication

- **Match authentication strength to the action's risk; require step-up proof for sensitive operations.**
- **Keep sessions short-lived, revocable and theft-resistant.**
- **Once several applications share users, delegate authentication to an IdP via federation** (OIDC, SAML) instead of each app handling credentials; direct authentication suits only a single isolated app. Prefer passkeys/WebAuthn over passwords.
- **Issue identity as signed claims that receivers verify locally** with the issuer's public key, without calling the IdP per request.
- **Prove authenticity and integrity with signatures, not by encrypting with a shared key;** confidentiality is a separate problem.
- **Anchor every verification chain in a deliberately established and protected root of trust** (OS trust store, TPM, HSM); verification is only as strong as that root.

## Authorization

- **Express authorization as declarative policy (principal, action, resource, conditions), not application code.**
- **Define policy centrally and enforce it locally everywhere** (gateways, services, sidecars, cloud IAM).
- **Use OAuth scoped, revocable tokens for delegated access; bind tokens to the client's key** (DPoP) where theft matters.
- **Run sensitive operations in trusted backends, not client code.**

## Zero Trust

- **Assume breach:** each layer assumes the previous one failed.
- **Grant nothing for network location; make every request present its own proof, verified each time.** A session credential counts only when checked on that request; trust never carries over from a prior request.
- **Make each service authenticate and authorize its caller** (microsegmentation by identity).
- **Use cryptographic workload identity** (mTLS, SPIFFE, OIDC federation for cloud roles) instead of shared secrets.

## Secrets and operations

- **Eliminate shared secrets where identity can replace them; for the rest, keep one canonical location in a secrets manager and automate generation, rotation and revocation.**
- **Scope each secret to one isolation boundary** (tenant, environment, account, region).
- **Have the platform fetch and mount secrets; artifacts and pipelines carry references only,** and apps pick up rotated values without restart.
- **Treat CI/CD credentials as production credentials:** exchange workload identity for run-scoped, short-lived credentials.
- **Give every identity an authoritative source** that drives provisioning and revocation.
- **Let platforms operate trust; design for its failures:** overlapping validity windows, standby CAs, fast revocation, IdP redundancy.

Source: https://design-principles.info/principles/trust/
