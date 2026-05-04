# Educational Affiliate Video Scripts

Generated: 2026-04-13 15:58  
Model: `anthropic/claude-sonnet-4.5`

---

## Script 1 — How to choose your first programming language

> **Author-model:** `anthropic/claude-sonnet-4.5`  
> **Affiliate product:** Our channel  
> **Audience:** complete beginners considering a career in tech, 16–25  
> **Length:** 20s  
> **CTA:** like and subscribe

Your first language doesn't matter as much as you think. Pick based on what you want to build. Websites? JavaScript. Games? C sharp. Apps? Swift or Kotlin. The syntax changes but the logic stays the same. Once you learn one, the rest get easier. More breakdowns like this on the channel.

---

## Script 2 — The mistakes that kill most junior CS job applications before anyone reads them

> **Author-model:** `anthropic/claude-sonnet-4.5`  
> **Affiliate product:** Teal HQ (job application tracker)  
> **Audience:** CS students and bootcamp grads applying for their first role, 20–28  
> **Length:** 30s  
> **CTA:** link in bio, free tier available

Most junior devs think their resume gets rejected because of weak projects. Wrong. Your application dies before anyone even opens it.

Companies use ATS systems that filter by keyword match. If the job says "React" and you wrote "JavaScript framework" — auto-rejected. You need the exact terms from the posting.

Second killer: applying to 100 jobs with one generic resume. Each application needs tailored keywords, and tracking that manually is impossible.

I use Teal HQ to manage this. It pulls keywords from job descriptions and tracks which version of my resume I sent where. Free tier handles 50 applications.

Link in bio if you want it.

---

## Script 3 — What Python's GIL actually is and why threads don't speed up CPU-bound code

> **Author-model:** `anthropic/claude-sonnet-4.5`  
> **Affiliate product:** Modal (serverless GPU/CPU compute)  
> **Audience:** Python developers curious about performance, 22–35  
> **Length:** 40s  
> **CTA:** link in bio, $30 free credits

Your Python threads aren't actually running in parallel. The Global Interpreter Lock forces them to take turns executing, even on a 16-core machine. One thread runs Python bytecode while the others wait. It's like having multiple workers but only one hammer.

CPU-bound tasks stay slow because the GIL hands off between threads constantly. IO-bound work is fine since threads can wait on network or disk without holding the lock.

When I need real parallelism for compute-heavy Python, I run it on Modal. Spin up actual separate processes across GPUs or multiple CPUs, serverless. Link in bio gets you thirty bucks in credits to test it.

---
