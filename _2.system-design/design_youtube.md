Lesson page: https://felix-le.github.io/dsa-2026/design_youtube.html

# Lesson 15 — Design YouTube (System Design)

We follow the 4-step process
from Lesson 12 — The Design Process:

1. **Clarify requirements**

2. **Estimate scale + API**

3. **High-level design**

4. **Deep dive & trade-offs**

## Step 1 — Clarify requirements

### Core features

Keep only 3 features:

- **upload a video**

- **watch a video** (streaming)

- **search for videos** by title

Out of scope:

- **like / dislike**

- **comments**

- **subscriptions**

- **recommendations** (the home feed algorithm)

Reason: an interview is only about 45 minutes.
The hardest parts are video upload,
video processing, and streaming at scale.
Recommendations alone could take
the whole interview.

### Scale

- **DAU (Daily Active Users)**: 100 million

- Each user watches **5 videos per day**.

- Total views per day:
  100 million × 5 = **500 million views/day**

- Uploads: about **2 million videos/day**.

### Read vs write

The system is **extremely read-heavy**:

- Views per day: **500 million**

- Uploads per day: **2 million**

- **Ratio** read:write ≈ **250:1**

One upload is watched hundreds of times.
So we can spend a lot of work
**once, at upload time**,
to make every watch fast and cheap.
This idea drives the whole design.

### Video content

- Average video length: **10 minutes**

- Users upload from phone or computer,
  in many formats and qualities.

- Viewers watch on phone, TV, and web,
  on fast and slow networks.

So the system must convert each upload
into several **resolutions**
(360p, 720p, 1080p, 4K).
This conversion is called **transcoding**.
It is slow and expensive,
so it cannot block the uploader.

## Step 2 — Estimate scale + API

Numbers from Step 1:

- **DAU**: 100 million

- **Views**: 500 million/day

- **Uploads**: 2 million videos/day

- **Ratio** read:write ≈ 250:1

### View QPS

- Formula: views per day ÷ seconds per day

- 1 day = 86,400 seconds ≈ **100,000 seconds**

- **Average**:
  500 million ÷ 100,000 = **5,000 views/second**

- **Peak** (about 2× average):
  5,000 × 2 = **10,000 views/second**

### Upload QPS

- **Average**:
  2 million ÷ 100,000 = **20 uploads/second**

- **Peak**: 20 × 2 = **40 uploads/second**

Uploads are far fewer than views.
But each upload is a large video file,
so uploads are still heavy in a different way.

### Storage

- Average video length: **10 minutes**

- After **transcoding**,
  one video has several **resolutions**:
  360p, 720p, 1080p, 4K.

- All versions together:
  about **50 MB per video**.

- Storage per day:
  2 million × 50 MB = **100 TB/day**

- Storage per year:
  100 TB × 365 ≈ **36.5 PB/year**

No normal database can hold this.
Videos must live in **object storage**
(for example Amazon S3).

The database only stores **metadata**:
title, author, duration, file path.

### Bandwidth

- 5,000 views start every second.

- Each view lasts about 10 minutes = 600 seconds.

- **Concurrent viewers**:
  5,000 × 600 = **3 million people**

- One 720p stream uses about **5 Mbps**.

- Total bandwidth:
  3 million × 5 Mbps = **15 Tbps**

15 Tbps is extremely large.
A **CDN** (Content Delivery Network) is a must:
copies of videos live in many places
around the world,
and viewers fetch from the nearest server.

### API design

**Start an upload**

```
POST /videos
Body: { "title": "my video" }
Returns: { "video_id": 123, "upload_url": "..." }
```

The client uploads the file
straight to object storage
using the **upload_url**,
not through the API server.
A large file through the API server
would choke the server.

**Watch a video**

```
GET /videos/{video_id}
Returns: metadata + the list of
resolutions for streaming.
```

**Search**

```
GET /search?q=learn+python
Returns: videos matching the title.
```

### Data model sketch

- **users**: user_id, name, created_at

- **videos**: video_id, author_id, title,
  status (processing / ready), created_at

The **status** column matters:
a freshly uploaded video cannot be watched yet.
It becomes **ready** only after transcoding.

## Step 3 — High-level design

### Main components

```
Client (phone / web / TV)
        |
  Load Balancer
        |
   API Servers
   /            \
Upload        Watch
Service       Service
   |              |
Object        CDN  <--  Transcoding
Storage       |        Workers
(raw)         |            |
   |      Object Storage   |
   +----> (processed) <----+
              |
        Metadata DB
        (users, videos)
```

- **Load Balancer**:
  spreads requests across API servers.

- **API Servers**: **stateless**.
  Any server can handle any request.
  More servers = more capacity.

- **Upload Service**: accepts upload requests,
  hands out upload URLs, writes metadata.

- **Object Storage (raw)**:
  holds the original uploaded file.

- **Transcoding Workers**:
  convert the original into many resolutions.

- **Object Storage (processed)**:
  holds the converted versions.

- **CDN**: delivers videos to viewers
  from the nearest server.

- **Metadata DB**: stores users and videos.

### Upload flow

1. The client calls `POST /videos` with a title.

2. The Upload Service creates a row
   in the videos table
   with status = **processing**,
   and returns an **upload_url**.

3. The client uploads the file
   straight to object storage.
   Large files are split into **chunks**
   so they upload in parallel
   and can resume after a network drop
   (**resumable upload**).

4. When the upload finishes,
   the system sends a message
   to a **message queue**:
   "video 123 needs transcoding".

5. Transcoding Workers take jobs from the queue,
   convert the video to 360p/720p/1080p/4K,
   and split it into short segments
   for streaming.

6. When everything is done,
   status becomes **ready**.
   Only then can the video be watched.

The uploader never waits for transcoding.
They only wait for the file upload.
This is **asynchronous processing**.

### Watch flow

1. The client calls `GET /videos/{video_id}`.

2. The Watch Service reads metadata
   from the database,
   with a **cache** for popular videos.

3. It returns the list of resolutions
   and their CDN URLs.

4. The client streams from the nearest CDN
   and picks a resolution by network speed:
   slow network → 360p,
   fast network → 1080p.
   This is **adaptive bitrate streaming**.

5. Videos are split into short segments
   (about 5–10 seconds each).
   The client fetches one segment at a time,
   so seeking is fast
   and quality can change mid-video.

### Search flow

1. The client calls `GET /search?q=...`.

2. The system looks in a **search index**
   (for example Elasticsearch),
   never scans the videos table.

3. The index is updated
   whenever a video becomes ready.

## Step 4 — Deep dive & trade-offs

### Problem 1 — Transcoding is too slow

Converting a 10-minute video
one step at a time
can take tens of minutes.
Users will not wait that long.

Solution: **parallel transcoding**.

- Split the original video into short segments.

- Give each segment to a different worker.

- Hundreds of workers run at the same time,
  each handling one segment × one resolution.

- Merge the results into a segment list
  for streaming.

This is the **split → process in parallel → merge**
pattern, like MapReduce.

Trade-off: the system is more complex.
We must track which segments are done
and which failed.
But waiting time drops
from tens of minutes to about a minute.

### Problem 2 — A popular video overloads the origin

A viral video can have
millions of viewers at the same time.
If everyone fetches from one **origin server**,
that server dies.

Solution: **CDN caching**.

- The CDN keeps copies of the video
  in many cities around the world.

- Viewers fetch from the nearest CDN point,
  never touching the origin.

- The more popular a video is,
  the more CDN points keep a copy.

Trade-off: CDN storage costs money,
so only watched videos get cached.
Rarely watched videos come from the origin:
a bit slower, but cheap.

This is the **80/20 rule**:
most views go to a small set
of popular videos.

### Problem 3 — Large uploads on weak networks

A video file can be several GB.
If the network drops at 90%,
restarting from zero is terrible.

Solution: **chunked resumable upload**.

- The client splits the file
  into chunks of about 5–10 MB.

- Each chunk uploads separately,
  with its own confirmation.

- On a network drop,
  only the broken chunk is re-uploaded.
  Finished chunks stay.

- Chunks can also upload in parallel,
  which is faster.

### Problem 4 — View count

500 million views per day.
Adding 1 to the database per view
means 5,000 writes/second,
and the number does not need
to be exact every second.

Solution: **batch counting**.

- Views go to a queue / in-memory buffer first.

- Counts are summed in batches
  every few seconds,
  then written to the database once.

Trade-off: the displayed view count
lags by a few seconds,
but the database load drops a lot.
This is **eventual consistency**:
the number will be right in the end,
just not instantly.

### Problem 5 — The metadata DB grows too big

2 million videos/day is 730 million videos/year.
One database will be overloaded.

Solution: **sharding**.

- Split the videos table by **video_id**.

- Each shard holds part of the data.

- A lookup by video_id
  goes straight to the right shard.

Trade-off: queries across shards
(for example, all videos by one author)
get harder,
so we add a secondary index by author_id.

### Trade-off summary

- **Read-heavy 250:1** →
  spend work once at upload time
  (transcode every resolution)
  so every watch is fast.

- **CDN + caching popular videos** →
  pay for storage,
  get 15 Tbps of bandwidth
  and low latency worldwide.

- **Asynchronous processing** →
  a video is not watchable right after upload,
  but uploaders are never blocked
  and the system survives upload spikes.

- **Eventual consistency for view counts** →
  counts lag a few seconds,
  the database stays light.

Closing line for the interview:
"Because the system is read-heavy 250:1,
I invest in transcoding and a CDN
so every watch is fast,
and I accept asynchronous upload processing
and eventual consistency
for some numbers."

## Keywords

- **streaming**: playing a video
  segment by segment,
  without downloading the whole file.

- **transcoding**: converting the original video
  into many resolutions.

- **resolution**: 360p, 720p, 1080p, 4K.

- **object storage**: where video files live,
  for example Amazon S3.

- **metadata**: data describing a video,
  stored in the database.

- **CDN — Content Delivery Network**:
  video copies placed near viewers.

- **adaptive bitrate streaming**:
  quality changes with network speed.

- **chunked resumable upload**:
  on a network drop,
  only the broken chunk is re-uploaded.

- **asynchronous processing**:
  heavy work happens later,
  without blocking the user.

- **eventual consistency**:
  data becomes correct in the end,
  not instantly.

- **sharding**: splitting a database
  so each machine holds part of the data.

- **read-heavy**: views are 250× uploads.
