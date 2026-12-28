---
title: "How does AWS IAM evaluate a request?"
id: 192
category: "AWS Engineering"
difficulty: "Advanced"
tags:
  - devops
  - aws-engineering
  - interview-questions
---

# How does AWS IAM evaluate a request?

**Short answer:** Deny by default; an explicit `Deny` anywhere wins; otherwise the request needs an `Allow` and must survive every applicable boundary - Organizations SCPs, the identity policy, any resource policy, permission boundaries, and session policies. Cross-account access is the special case: it requires an `Allow` on both sides.

## Detail

**Evaluation order, simplified but accurate enough to explain:**

1. Collect all applicable policies: SCPs and resource control policies (RCPs - the resource-side organisation guardrail), identity-based policies, resource-based policies, permission boundaries, session policies.
2. If any explicit `Deny` matches - decision is deny, immediately.
3. SCPs must allow the action (they only filter; they never grant).
4. Then an `Allow` must exist in an identity policy or a resource policy. Permission boundaries and session policies act as intersections: they cap what the identity policy can grant.
5. Otherwise: implicit deny.

**The mental model is intersection, not union.** Adding a policy can only ever grant within what the surrounding boundaries already permit. This is why an administrator with `AdministratorAccess` still cannot act if an SCP denies the action - a fact that surprises people during incidents.

**Cross-account needs both sides.** For account B's role to read a bucket in account A, account A's bucket policy must allow the principal _and_ account B's identity policy must allow the action. One side alone is insufficient. This symmetry is the most commonly missed detail in interviews. The contrast completes it: **within one account**, an `Allow` in _either_ the identity policy or the resource policy is enough - except for KMS key policies and IAM role trust policies, which must allow the principal themselves.

**Roles over users, always.** Human access via identity-centre federation with short-lived sessions; workload access via instance profiles, EKS IAM Roles for Service Accounts (or EKS Pod Identity), or OIDC federation from CI. Long-lived access keys are the root cause of a large share of cloud incidents; if one must exist, scope it narrowly and rotate it automatically.

**Conditions are where real least privilege lives.** `aws:PrincipalOrgID` to keep resources internal, `aws:SourceIp` or `aws:SourceVpce` for network constraints, `aws:RequestTag`/`aws:ResourceTag` for tag-based access control, `sts:ExternalId` for third-party roles, and `aws:PrincipalTag` for attribute-based access. Wildcard actions with no conditions are what audits flag first.

**Verify, do not assume.** The IAM policy simulator, `aws iam get-context-keys-for-custom-policy`, Access Analyzer (which flags resources reachable from outside the org and generates least-privilege policies from CloudTrail), and last-accessed data are the tools that turn policy debates into evidence.

## Example

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadOnlyOwnTeamData",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::acme-data/*",
      "Condition": {
        "StringEquals": { "s3:ExistingObjectTag/team": "${aws:PrincipalTag/team}" }
      }
    },
    {
      "Sid": "ListBucket",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::acme-data"
    },
    {
      "Sid": "DenyOutsideOrg",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::acme-data/*",
      "Condition": { "StringNotEquals": { "aws:PrincipalOrgID": "o-abc123" } }
    },
    {
      "Sid": "DenyNonTls",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::acme-data/*",
      "Condition": { "Bool": { "aws:SecureTransport": "false" } }
    }
  ]
}
```

`s3:ListBucket` has its own statement because it acts on the bucket: listing shows object names, and object tags cannot limit it. An `s3:prefix` condition can.

## Interview tips

- "Explicit deny wins, SCPs filter but never grant, cross-account needs both sides" covers most of what is being probed.
- Describe boundaries as an intersection - it explains permission boundaries and session policies in one sentence.
- Know the condition-logic trap: multiple condition keys in one statement are ANDed, so "deny if outside the org **or** without TLS" needs two Deny statements, as in the example.
- Expect: "how would you prove this role is least privilege?" - Access Analyzer policy generation from CloudTrail, plus last-accessed data.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is the Principle of Least Privilege and how is it practically enforced in cloud IAM?]] (`#563`): [What is the Principle of Least Privilege and how is it practically enforced in cloud IAM?](../security-and-compliance/what-is-the-principle-of-least-privilege-and-how-is-it-practically-enforced-in-cloud-iam.md)
- [[How does IAM work in Google Cloud?]] (`#208`): [How does IAM work in Google Cloud?](../gcp-engineering/how-does-iam-work-in-google-cloud.md)
- [[How do you design least-privilege identity in the cloud?]] (`#217`): [How do you design least-privilege identity in the cloud?](../cloud-engineering/how-do-you-design-least-privilege-identity-in-the-cloud.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to AWS Engineering](./README.md) · [All topics](../README.md)
