# Educational Affiliate Video Scripts

Generated: 2026-04-13 15:17  
Model: `mistralai/mistral-medium-3.1`

---

## Script 1 — How to choose your first programming language

> **Author-model:** `mistralai/mistral-medium-3.1`  
> **Affiliate product:** Our channel  
> **Audience:** complete beginners considering a career in tech, 16–25  
> **Length:** 20s  
> **CTA:** like and subscribe

Most beginners pick Python or JavaScript because they’re "easy"—then quit when they hit real projects.

Here’s the truth: **your first language should match your goal.**
Websites? JavaScript. Data? Python. Games? C#. Apps? Swift or Kotlin.

No language is "beginner-friendly" if it doesn’t align with what you actually want to build.

We break down exactly how to choose in our full guide—like and subscribe so you don’t waste months on the wrong path.

---

## Script 2 — The mistakes that kill most junior CS job applications before anyone reads them

> **Author-model:** `mistralai/mistral-medium-3.1`  
> **Affiliate product:** Teal HQ (job application tracker)  
> **Audience:** CS students and bootcamp grads applying for their first role, 20–28  
> **Length:** 30s  
> **CTA:** link in bio, free tier available

Your resume isn’t getting read because you’re making these three silent killers.

First: generic file names. "resume.pdf" screams "I didn’t even try." Use "FirstName_LastName_CS_Resume.pdf"—recruiters search by name.

Second: submitting a Word doc. ATS systems butcher formatting. Always PDF.

Third: no keywords. Job descriptions are cheat sheets. Mirror their language or your application gets auto-rejected.

I track every tweak in Teal HQ—it shows which versions get interviews. Free tier works fine. Link in bio if you’re tired of ghosting.

---

## Script 3 — What Python's GIL actually is and why threads don't speed up CPU-bound code

> **Author-model:** `mistralai/mistral-medium-3.1`  
> **Affiliate product:** Modal (serverless GPU/CPU compute)  
> **Audience:** Python developers curious about performance, 22–35  
> **Length:** 40s  
> **CTA:** link in bio, $30 free credits

Python’s GIL isn’t some mythical beast—it’s a mutex. One lock that lets only one thread execute Python bytecode at a time, even on multi-core CPUs.

Why? To keep memory safe without overcomplicating CPython. Threads take turns, so CPU-bound tasks—like crunching numbers—won’t run faster with more threads. They’ll just fight over the GIL.

But here’s the twist: I/O-bound tasks? Threads shine there. While one waits for a network call, another grabs the GIL and runs.

Need real parallelism for CPU work? Use multiprocessing—or offload it. I use Modal for heavy compute. Spin up serverless GPUs in seconds, no GIL in sight. Link in bio for $30 free credits if you’re testing limits.

---
