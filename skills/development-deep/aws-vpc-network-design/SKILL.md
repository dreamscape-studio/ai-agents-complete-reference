---
name: aws-vpc-network-design
description: "Use when: AWS VPC design blocks scaling or leaks traffic."
license: MIT
---

# AWS VPC Network Design

Category: cloud

## When to use

AWS VPC design blocks scaling or leaks traffic. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Cidr plan
- Azs
- Private/public subnets
- Nat costs

## Steps

1. Plan non-overlapping CIDRs across accounts and on-prem.
2. Private subnets for workloads, public only for load balancers.
3. VPC endpoints for S3/DynamoDB to cut NAT cost and exposure.
4. Security groups referencing groups, not CIDRs, between tiers.
5. Flow logs to S3 with Athena queries for investigations.
6. Transit Gateway when VPC count grows beyond peering sanity.

## Outputs

- Segmented VPC with endpoint and flow-log coverage.

## Limits and pitfalls

- NAT gateway hourly plus per-GB costs surprise at scale.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
