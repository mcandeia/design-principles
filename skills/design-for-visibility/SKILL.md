---
name: design-for-visibility
description: Apply when adding logging, metrics, tracing or events to a service, designing error responses and error handling, adding real-user or synthetic monitoring, defining SLOs, dashboards or alerts, choosing sampling and retention, or building shared telemetry platforms and AI-assisted investigation tooling.
---

# Design for Visibility

Design systems to produce the evidence that explains what happened, where and why, before an incident needs it.

## Design

- **Instrument at design time:** clear boundaries, consistent request/trace IDs, stable event semantics.
- **Start from the questions and decisions an incident requires,** then choose what to collect.
- **Attach context to every signal:** correlation IDs, version, environment, dependency, user impact.
- **Measure user-facing outcomes** (Latency, Traffic, Errors, Saturation, as SLIs/SLOs); when metrics and reality diverge, trust reality.
- **Track critical user journeys and business events as first-class signals.**
- **Measure what users actually experience with real-user monitoring, and probe critical journeys continuously with synthetic checks** so you see breakage server metrics miss, before users report it.
- **Make every measurement sliceable by high-cardinality dimensions** (version, region, endpoint, flag, deploy).
- **Make dependencies visible both ways,** including who consumes your component.
- **Put on dashboards only metrics that drive a decision; automate the response where possible.**

## Platform

- **Separate instrumentation from the backend:** emit standard, vendor-neutral telemetry.
- **Capture metrics, traces, logs and dependency calls automatically** with service, version, environment, region and trace IDs.
- **Use one shared vocabulary, one queryable investigation plane, and day-one dashboards, alerts and runbooks.**
- **Record every change (deploys, config, flags, secret rotations) as a structured event.**
- **Design sampling and retention by value:** keep complete traces on errors and richer capture on slow paths, thin routine traffic; control cardinality, sampling and retention.
- **Redact secrets and personal data at the source.**

## Errors

- **Never swallow errors; carry operation, dependency, retry state, correlation IDs and timestamp.**
- **Use one standard error contract** (e.g. RFC 9457 problem+json) **and return a trace ID with every error.**
- **Classify errors (transient/permanent, retriable/fatal) and use 4xx for "fix the request", 5xx for "fix the service".**
- **Propagate upstream error context across service boundaries without breaking trace continuity; group errors by cause, not message.**

## Alerting

- **Page on sustained user impact against request-based SLOs (or data and security risk), not on individual failures or per-component metrics;** ticket early warnings that need action before they become incidents.
- **Use burn rate:** fast burn pages, slow burn tickets; combine long and short windows with AND.
- **Make every alert a page, a ticket (auto-escalating past its deadline) or an observable auto-remediation, with an owner and defined action;** anything informational is not an alert.
- **Route alerts centrally, define them as reviewed code, and detect UI-vs-code drift.**
- **Turn visibility gaps from post-mortems and on-call retros into owned work.**
- **Use AI to correlate evidence and draft post-mortems while engineers validate conclusions, and capture investigation prompts and actions as telemetry.**

Source: https://design-principles.info/principles/visibility/
