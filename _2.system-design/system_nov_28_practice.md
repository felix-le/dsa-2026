Lesson page: https://felix-le.github.io/dsa-2026/sd-system-nov-28-practice.html

# Photo-Sharing App Storage Estimation

## Problem

A photo-sharing app has 10 million daily active users. Each user uploads 2 photos per day, and each photo is 200 KB. Estimate the average upload QPS and the storage required per day and per year.

## Given

- Daily active users (DAU): `10 × 10⁶ users`
- Photos uploaded per user per day: `2`
- Size per photo: `200 KB`
- A day has `86,400` seconds; for system-design estimation, round this to `100,000` seconds.

## Solution

### Photos uploaded per day

```text
10 × 10⁶ users × 2 photos/user/day = 20 × 10⁶ photos/day
```

The app receives about **20 million photo uploads per day**.

### Average upload QPS

Using the rounded estimate of `100,000` seconds per day:

```text
20 × 10⁶ photos/day ÷ 100,000 seconds/day ≈ 200 photos/second
```

The estimated average upload rate is **about 200 QPS**.

### Storage per day

```text
20 × 10⁶ photos/day × 200 KB/photo
= 4 × 10⁹ KB/day
= 4 TB/day
```

The app needs approximately **4 TB of storage per day**.

### Storage per year

```text
4 TB/day × 365 days/year
= 1,460 TB/year
≈ 1.46 PB/year
```

The app needs approximately **1.46 PB of storage per year**.

> These estimates use decimal storage units and count original photos only. They do not include replicas, thumbnails, metadata, or other storage overhead.

<!--
# Original version

# Problem

The same photo-sharing app has 10 million daily active users. Each user uploads 2 photos per day, and each photo is 200 KB. Calculate the storage needed per day and per year.

## Given:

DAU: 10 * 10^6

Write QPS

2 Photos per day

1 photo = 200kb

1 day = 86.400 seconds = 100.000 (10^5)

## Requirements:

storage per day?
storage per year?

### Solution:

Total photo upload per user = 10 * 10^6 * 2 = 20 * 10^6

Storage

```text
storage per day = total uploaded photos per day * size of 1 photo

20 * 10^6 * 200 = 40 * 10^7 kB = 40 * 10 Gb per day

storage per year:

40 * 10  * 365
```
-->
