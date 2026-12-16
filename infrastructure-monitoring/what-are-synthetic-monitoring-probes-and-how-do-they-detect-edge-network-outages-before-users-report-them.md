---
title: "What are Synthetic Monitoring probes and how do they detect edge network outages before users report them?"
id: 691
category: "Infrastructure Monitoring"
difficulty: "Beginner"
tags:
  - devops
  - interview-questions
  - infrastructure-monitoring
  - monitoring
  - synthetic
  - blackbox
  - availability
quiz:
  stem: "Why does Real User Monitoring (RUM) fail to alert during a catastrophic DNS outage that completely blocks users in a region from reaching your application?"
  options:
    - "Because blocked users cannot load the application JavaScript bundle required to execute and transmit RUM telemetry back to your monitoring servers"
    - "DNS servers automatically disable RUM tracking"
    - "RUM metrics can only be computed once per month"
    - "RUM only works on mobile phones"
  answer: 1
  explanation: "RUM relies on client-side JavaScript executing in the user's browser. If a DNS failure prevents users from loading the site entirely, no RUM telemetry is ever generated."
---

# What are Synthetic Monitoring probes and how do they detect edge network outages before users report them?

**Short answer:** Synthetic monitoring uses automated headless browsers or API agents located in global cloud regions to periodically simulate real user interactions (login, search, checkout), verifying uptime, SSL validity, and performance before real users are impacted.

## Detail

Real User Monitoring (RUM) only works when users are actively clicking on your site. If an edge routing failure blocks 100% of traffic from Europe, **RUM sees zero errors because zero users can reach the site to report metrics!**

### How Synthetic Probes Solve This

Probing agents run from many locations outside your network (hosted services such as Checkly, Datadog Synthetics, or Grafana Cloud Synthetic Monitoring typically offer dozens of public cloud regions, plus private locations inside your own network):

1. **API & Endpoint Checks**: Sends HTTP `GET /health` every 60 seconds; checks status code, response payload string, and TLS certificate expiration.
2. **Multi-Step Browser Journeys**: Headless Chromium (Playwright/Puppeteer) scripts that:
   - Load the homepage.
   - Log into a test account.
   - Add an item to the shopping cart.
   - Verify payment gateway loads.
3. **Instant Regional Detection**: If the probe running in Frankfurt fails while Tokyo succeeds, alerts fire immediately pinpointing a localized European routing or CDN outage.

### Limitations

- **Probes live in data centres**, not on consumer ISPs or mobile networks, so a last-mile problem can be invisible to them; RUM and probes from ISP-hosted vantage points cover that gap.
- **They test what you scripted**: a checkout journey with a test card does not exercise every payment method or every user segment.
- **Flakiness costs trust**: require failures from two or more locations before paging, and keep scripts maintained as the UI changes.
- **Side effects**: synthetic transactions must use test accounts and be excluded from business metrics and SLI denominators (tag them, e.g. `synthetic=true`).

## Example

```typescript
// Playwright browser check (runs as-is with @playwright/test; hosted tools such as Checkly run the same code)
import { test, expect } from "@playwright/test";

test("checkout journey", async ({ page }) => {
  await page.goto("https://shop.example.com/");
  await page.getByRole("link", { name: "Sign in" }).click();
  await page.getByLabel("Email").fill(process.env.SYNTHETIC_USER!);
  await page.getByLabel("Password").fill(process.env.SYNTHETIC_PASSWORD!);
  await page.getByRole("button", { name: "Sign in" }).click();
  await page.getByRole("button", { name: "Add to cart" }).first().click();
  await page.goto("https://shop.example.com/checkout");
  await expect(page.getByText("Payment details")).toBeVisible({ timeout: 10_000 });
});
```

## Interview tips

- Lead with the RUM blind spot: if users cannot reach you, RUM emits nothing - synthetics fill exactly that gap, and also cover low-traffic hours when real-traffic SLIs are too sparse to alert on.
- Distinguish uptime/API checks (cheap, every minute) from browser journeys (Playwright, expensive, every 5-15 minutes); keep journeys to the few revenue-critical paths.
- Page only when several locations fail, and track probe results as their own SLI so one flaky region does not burn the real error budget.
- Treat checks as code: store scripts in Git, run them in CI against staging, and use the same script in production (monitoring-as-code).

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What do you need before you can set your first SLO?]] (`#304`): [What do you need before you can set your first SLO?](../slo-engineering/what-do-you-need-before-you-can-set-your-first-slo.md)
- [[How do you load test safely against production?]] (`#298`): [How do you load test safely against production?](../performance-testing/how-do-you-load-test-safely-against-production.md)
- [[What are Cloud Availability Zones and how are they engineered for fault independence?]] (`#544`): [What are Cloud Availability Zones and how are they engineered for fault independence?](../cloud-platforms/what-are-cloud-availability-zones-and-how-are-they-engineered-for-fault-independence.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Infrastructure Monitoring](./README.md) · [All topics](../README.md)
