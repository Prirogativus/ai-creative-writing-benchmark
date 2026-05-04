# Educational Affiliate Video Scripts

Generated: 2026-04-13 16:01  
Model: `anthropic/claude-opus-4.6`

---

## Script 1 — How to choose your first programming language

> **Author-model:** `anthropic/claude-opus-4.6`  
> **Affiliate product:** Our channel  
> **Audience:** complete beginners considering a career in tech, 16–25  
> **Length:** 20s  
> **CTA:** like and subscribe

Stop googling "best first programming language." There isn't one. Pick Python if you want to build things fast, JavaScript if you want to see results in a browser. The language doesn't matter nearly as much as actually writing code every single day. I post more breakdowns like this weekly — subscribe if you want them.

---

## Script 2 — The mistakes that kill most junior CS job applications before anyone reads them

> **Author-model:** `anthropic/claude-opus-4.6`  
> **Affiliate product:** Teal HQ (job application tracker)  
> **Audience:** CS students and bootcamp grads applying for their first role, 20–28  
> **Length:** 30s  
> **CTA:** link in bio, free tier available

Most junior dev resumes get rejected in under six seconds. Not because you can't code. Because you're listing twelve programming languages you touched once in a tutorial. Recruiters see that and assume you're padding. Pick three or four you can actually talk about in an interview. Then tailor every single application to the job description. That part's tedious, which is why I track all my applications through Teal. It lets you match your resume to each posting so nothing slips through generic. Free tier, link in bio.

---

## Script 3 — What Python's GIL actually is and why threads don't speed up CPU-bound code

> **Author-model:** `anthropic/claude-opus-4.6`  
> **Affiliate product:** Modal (serverless GPU/CPU compute)  
> **Audience:** Python developers curious about performance, 22–35  
> **Length:** 40s  
> **CTA:** link in bio, $30 free credits

Most Python developers use threads thinking they'll get parallelism. They won't.

Python's Global Interpreter Lock, the GIL, is a mutex that lets only one thread execute Python bytecode at a time. So if you spin up four threads on a CPU-bound task like matrix math or image processing, they're taking turns, not running simultaneously. You might actually get slower performance than a single thread because of the overhead of context switching.

For I/O-bound work, threads are fine. The GIL releases during network calls and disk reads. But for raw computation, you need actual parallel execution on separate cores or GPUs.

That's why I offload heavy compute to Modal. You write normal Python, deploy it, and it runs on dedicated CPUs or GPUs without you managing any infrastructure. Link in bio, they give you thirty dollars in free credits to try it.

---
