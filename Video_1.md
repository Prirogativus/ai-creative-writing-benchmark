# Educational Affiliate Video Scripts

Generated: 2026-04-13 18:00  
Model: `mistralai/mistral-medium-3.1`

---

## Script 1 — How to choose your first programming language

> **Author-model:** `mistralai/mistral-medium-3.1`  
> **Affiliate product:** Our channel  
> **Audience:** complete beginners considering a career in tech, 16–25  
> **Length:** 20s  
> **CTA:** like and subscribe

Most beginners pick Python or JavaScript first because some blog told them to. That’s how you end up quitting in three months.

Here’s the truth: your first language should match what you actually want to build. Websites? JavaScript. Mobile apps? Swift or Kotlin. Games? C#. Data analysis? Python. No exceptions.

Skip the guesswork—start with the end goal. That’s how real developers think.

If you’re serious about coding, we break down these paths in our beginner series—no fluff, just what works. Like and subscribe if you want the roadmap.

---

## Script 2 — The mistakes that kill most junior CS job applications before anyone reads them

> **Author-model:** `mistralai/mistral-medium-3.1`  
> **Affiliate product:** Teal HQ (job application tracker)  
> **Audience:** CS students and bootcamp grads applying for their first role, 20–28  
> **Length:** 30s  
> **CTA:** link in bio, free tier available

Your resume gets rejected in 6 seconds—not because you’re unqualified, but because you’re making one of these three silent killers.

First: **Generic job titles.** "Software Engineer" tells me nothing. "Backend Engineer (Python + AWS)" tells me you actually read the job description.

Second: **Skills dumped in a laundry list.** No one cares you know "Python, Java, C++." Show me *how* you used Python to automate a task or cut latency by 30%.

Third: **No metrics.** "Built a web app" is noise. "Built a web app with 500+ active users" is a conversation starter.

Fix these, and you’ll survive the first cut. I track all my tailored applications in **Teal HQ**—it auto-matches keywords from job descriptions to my resume and keeps my follow-ups organized. Free tier handles 10 apps a month, which is enough to start. Link in bio if you’re tired of ghosting.

---

## Script 3 — What Python's GIL actually is and why threads don't speed up CPU-bound code

> **Author-model:** `mistralai/mistral-medium-3.1`  
> **Affiliate product:** Modal (serverless GPU/CPU compute)  
> **Audience:** Python developers curious about performance, 22–35  
> **Length:** 40s  
> **CTA:** link in bio, $30 free credits

Your CPU-bound Python code runs slower with threads than without. That’s not a bug—it’s the GIL.

The Global Interpreter Lock forces threads to take turns executing Python bytecode, even on multi-core CPUs. So while one thread crunches numbers, others just wait. Threads *can* speed up I/O-bound tasks—like waiting for a database—but for pure computation, they’re often worse than single-threaded code because of the GIL’s overhead.

The fix? Processes. Each gets its own Python interpreter—and its own GIL—so cores work in parallel. But spinning up processes manually is a pain.

For heavy compute, I offload to Modal. Their serverless GPUs let me bypass the GIL entirely by running performance-critical code in optimized environments. No cluster setup, just deploy and scale. Link in bio has $30 free credits if you want to test it.

---
