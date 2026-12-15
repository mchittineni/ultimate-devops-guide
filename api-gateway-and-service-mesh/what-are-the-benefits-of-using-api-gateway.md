---
title: "What are the benefits of using API Gateway?"
id: 77
category: "API Gateway and Service Mesh"
difficulty: "Beginner"
tags:
  - devops
  - api-gateway-and-service-mesh
  - interview-questions
---

# What are the benefits of using API Gateway?

**Short answer:** It centralises cross-cutting concerns so services stay focused on business logic, decouples clients from internal structure, and gives you one place to enforce security, rate limits, and observability.

## Detail

**For the platform**

- **One place for policy.** Authentication, rate limiting, CORS, and TLS are configured once rather than reimplemented in every service - and can be updated for everything at once.
- **Consistent observability.** Every request gets logged, measured, and trace-initiated identically, regardless of what language the backend is written in.
- **Reduced attack surface.** Backends live in private networks; only the gateway is exposed, and it can apply WAF rules and request validation.

**For clients**

- **A stable contract.** Services can be split, merged, renamed, or rewritten behind the gateway without breaking clients.
- **Fewer round trips.** Aggregating several backend calls into one response matters a great deal on mobile networks.
- **Protocol convenience.** Clients speak REST/JSON while backends use gRPC or messaging.
- **Versioning support.** Route `/v1` and `/v2` to different backends during a migration.

**For the business**

- **Monetisation and quotas** per API plan, with usage analytics per consumer.
- **Developer portal** with generated documentation and self-service key issuance.

**Costs to acknowledge:** an extra network hop, a component that must be highly available, and the risk of it becoming a bottleneck for both traffic and team velocity if every change requires a gateway config update.

## Example

```yaml
# AWS SAM: one HTTP API giving auth, throttling, CORS and routing to two services
Resources:
  PublicApi:
    Type: AWS::Serverless::HttpApi
    Properties:
      Auth:
        DefaultAuthorizer: Oidc
        Authorizers:
          Oidc:
            IdentitySource: $request.header.Authorization
            JwtConfiguration:
              issuer: https://login.example.com/
              audience: [orders-api]
      DefaultRouteSettings:
        ThrottlingBurstLimit: 200
        ThrottlingRateLimit: 100 # requests per second, enforced at the edge
      CorsConfiguration:
        AllowOrigins: [https://app.example.com]
  OrdersFunction:
    Type: AWS::Serverless::Function
    Properties:
      Runtime: python3.13
      Handler: orders.handler
      CodeUri: orders/
      Events:
        Get:
          Type: HttpApi
          Properties: { ApiId: !Ref PublicApi, Path: "/v1/orders/{id}", Method: GET }
```

## Interview tips

- Frame the benefits as "cross-cutting concerns solved once" - that is the conceptual core.
- Response aggregation for mobile clients is a concrete, memorable example.
- Balance the answer with the costs; a purely positive answer sounds rehearsed.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is the difference between a reverse proxy and a forward proxy?]] (`#493`): [What is the difference between a reverse proxy and a forward proxy?](../network-security/what-is-the-difference-between-a-reverse-proxy-and-a-forward-proxy.md)
- [[When do you use Amazon API Gateway versus an Application Load Balancer?]] (`#798`): [When do you use Amazon API Gateway versus an Application Load Balancer?](../aws-engineering/when-do-you-use-amazon-api-gateway-versus-an-application-load-balancer.md)
- [[What are the benefits of Serverless?]] (`#108`): [What are the benefits of Serverless?](../serverless-architecture/what-are-the-benefits-of-serverless.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to API Gateway and Service Mesh](./README.md) · [All topics](../README.md)
