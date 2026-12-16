---
title: "What are Web Application Firewalls (WAF) and how do they mitigate OWASP Top 10 vulnerabilities?"
id: 669
category: "Network Security"
difficulty: "Beginner"
tags:
  - devops
  - interview-questions
  - network-security
  - waf
  - owasp
  - security
  - firewall
quiz:
  stem: "Why are traditional Layer 4 network firewalls (like AWS Security Groups) incapable of blocking SQL Injection attacks?"
  options:
    - "Layer 4 firewalls only operate on UDP traffic"
    - "SQL Injection attacks do not use the internet"
    - "Layer 4 firewalls are prohibited by PCI-DSS"
    - "Layer 4 firewalls inspect only IP addresses and port numbers; they cannot inspect the encrypted Layer 7 HTTP application payload containing the malicious SQL string"
  answer: 4
  explanation: "L4 firewalls only evaluate source/destination IPs and TCP ports. Inspecting request bodies and detecting SQL syntax requires a Layer 7 Web Application Firewall (WAF)."
---

# What are Web Application Firewalls (WAF) and how do they mitigate OWASP Top 10 vulnerabilities?

**Short answer:** A Web Application Firewall (WAF) inspects Layer 7 HTTP/HTTPS traffic at the network edge, filtering malicious payloads (SQL Injection, Cross-Site Scripting, SSRF) before requests reach backend application servers.

## Detail

Traditional L3/L4 network firewalls (like AWS Security Groups) only inspect IP addresses and TCP/UDP ports. They cannot detect an attacker sending `' OR 1=1 --` inside an HTTP POST JSON payload over port 443.

### How a WAF Protects Applications

1. **Rule Evaluation Engine**:
   - Inspects headers, cookies, query parameters, and request body.
   - Evaluates against regular expressions, signatures, and anomaly scoring (OWASP Core Rule Set).
2. **Mitigating OWASP Top 10**:
   - **SQL Injection (SQLi)**: Detects SQL keywords and quote manipulations.
   - **Cross-Site Scripting (XSS)**: Blocks `<script>` tags and JavaScript payload injections.
   - **Server-Side Request Forgery (SSRF)**: Blocks attempts to access cloud metadata IPs (`http://169.254.169.254/`).
3. **Rate Limiting & Bot Control**:
   - Blocks automated credential-stuffing attacks by rate limiting login endpoints (`/api/login`) by IP or client fingerprint.

## Example

```nginx
# Open-source WAF: ModSecurity v3 with the OWASP Core Rule Set in front of an app
load_module modules/ngx_http_modsecurity_module.so;

server {
  listen 443 ssl;
  modsecurity on;
  modsecurity_rules_file /etc/nginx/modsec/main.conf;   # includes crs-setup.conf and rules/*.conf
  location / { proxy_pass http://app:8080; }
}
```

```text
# /etc/nginx/modsec/modsecurity.conf - start in detection mode, enforce after tuning
SecRuleEngine DetectionOnly
# crs-setup.conf: raise the paranoia level only when false positives are under control
SecAction "id:900000,phase:1,pass,nolog,setvar:tx.blocking_paranoia_level=1"
```

## Interview tips

- Explain the mechanism: the WAF terminates or inspects HTTP after TLS decryption, normalises the request (decoding, case, path), then scores it against signatures; the OWASP CRS uses **anomaly scoring**, blocking only when the combined score passes a threshold.
- Be precise about coverage: WAFs are good at pattern-shaped attacks (injection, XSS, known CVE exploits via virtual patching, bots) and weak at logic flaws - broken access control, the top OWASP category, looks like a normal request.
- SSRF blocking at the WAF (matching `169.254.169.254` in parameters) is a useful backstop, but the real fixes are server-side URL allowlists, egress controls, and IMDSv2 on AWS.
- Always deploy in detection/count mode first and tune exclusions per path and parameter; a WAF that blocks real users on day one gets switched off.
- Note the ecosystem: Trustwave ended support for ModSecurity in 2024 and handed it to OWASP, and Coraza (a Go, CRS-compatible engine) is the common choice for proxies such as Envoy and Caddy.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How Does Google Cloud Armor Defend Against DDoS and OWASP Top 10 Web Vulnerabilities?]] (`#747`): [How Does Google Cloud Armor Defend Against DDoS and OWASP Top 10 Web Vulnerabilities?](../gcp-engineering/how-does-google-cloud-armor-defend-against-ddos-and-owasp-top-10-web-vulnerabilities.md)
- [[What is DAST (Dynamic Application Security Testing) and how is OWASP ZAP integrated into CI/CD pipelines?]] (`#709`): [What is DAST (Dynamic Application Security Testing) and how is OWASP ZAP integrated into CI/CD pipelines?](../devsecops/what-is-dast-dynamic-application-security-testing-and-how-is-owasp-zap-integrated-into-ci-cd-pipelines.md)
- [[How Do You Secure and Inspect Egress Traffic on AWS Using AWS Network Firewall?]] (`#733`): [How Do You Secure and Inspect Egress Traffic on AWS Using AWS Network Firewall?](../aws-engineering/how-do-you-secure-and-inspect-egress-traffic-on-aws-using-aws-network-firewall.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Network Security](./README.md) · [All topics](../README.md)
