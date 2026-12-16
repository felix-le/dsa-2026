Lesson page: https://felix-le.github.io/dsa-2026/sd-system-nov-26-practice.html

# Problem

a photo-sharing app has 10 million daily active users (DAU). Each user upload 2 photos per day.
Calculate the average write QPS and the peak write QPS

## Notice:

- DAU (Daily Active Users)
- Write QPS (Queries Per Second)
- Average QPS: Total action whole day / number of second a day
- Peak QPS = 2 \* average QPS
- 1 day = 86.400 seconds = 100.000 (10^5)

### Solution:

Step 1: Formula: DAU \* uploads user perday

DAU = 2 million
2 uploads per user per day.

-> 10.000.000 \* 2 = 20 \* 10^6

Step 2: Average write

Formula: average write QPS = uploads per day / seconds per day

(20 \* 10^6) /(10^5) =200 uploads per second.

Step 3: Peak write QPS

Formula: peak QPS = 2 \* average QPS
=> Peak write QPS = 400
