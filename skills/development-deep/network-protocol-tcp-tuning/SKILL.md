---
name: network-protocol-tcp-tuning
description: "Use when: TCP throughput poor on high bandwidth-delay paths."
license: MIT
---

# Network Protocol TCP Tuning

Category: systems

## When to use

TCP throughput poor on high bandwidth-delay paths. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Link rtt
- Bandwidth
- Os sysctls
- App pattern

## Steps

1. Measure with iperf3 parallel streams baseline.
2. Enable BBR congestion control where kernel supports.
3. Size socket buffers to bandwidth-delay product.
4. Disable Nagle for latency-sensitive small messages.
5. Check MTU and MSS clamping on tunnel paths.
6. Monitor retransmits with ss -ti during transfers.

## Outputs

- Tuned TCP reaching link capacity.

## Limits and pitfalls

- Bufferbloat from oversized buffers hurts latency.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
