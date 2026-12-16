Lesson page: https://felix-le.github.io/dsa-2026/sd-design-twitter.html

# Lesson 14 — Design Twitter (System Design)

You design it yourself.
The assistant plays the interviewer.
We follow the process from Lesson 12 — The Design Process:

1. **Clarify requirements**

2. **Estimate scale + API**

3. **High-level design**

4. **Deep dive & trade-offs**

## Step 1 — Clarify requirements

Your job in this step is simple:
answer 4 questions to lock the scope.
No system drawing yet.

### Question 1 — Core features

Which features are a must-have?

Answer — keep only 3 features:

- **post a tweet**

- **follow a user**

- **home timeline**:
  see tweets from people you follow

Out of scope:

- **like**

- **retweet**

- **search**

- **direct message**

Reason: an interview is only about 45 minutes.
If you take every feature,
you run out of time for the hardest part:
the **home timeline**.

### Question 2 — Scale

How big is the system?

Answer:

- **DAU (Daily Active Users)**: 100 million

- Each user posts **2 tweets per day** on average.

- Total tweets per day:
  100 million × 2 = **200 million tweets/day**

### Question 3 — Read vs write

Do users read the timeline more,
or write tweets more?

Answer: **read-heavy** (reading is much bigger than writing).

- Each user loads the home timeline
  about **10 times per day**.

- Timeline loads per day:
  100 million × 10 = **1 billion loads/day**

- Each load shows about **20 tweets**.

- Tweet views per day:
  1 billion × 20 = **20 billion views/day**

- Writes per day: **200 million tweets/day**

- **Ratio** read:write ≈ **100:1**

### Question 4 — Tweet content

Text only, max 280 characters,
or media (photos/videos) too?

Answer: **text only**, max **280 characters**.

Media is out of scope for this design.
If we add media later,
we would need object storage + CDN for the files.
