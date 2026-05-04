# Educational Affiliate Video Scripts

Generated: 2026-04-13 15:26  
Model: `mistralai/mistral-large`

---

## Script 1 — How to choose your first programming language

> **Author-model:** `mistralai/mistral-large`  
> **Affiliate product:** Our channel  
> **Audience:** complete beginners considering a career in tech, 16–25  
> **Length:** 20s  
> **CTA:** like and subscribe

You’re staring at 20 languages.
Each one promises the fastest path to a six-figure job.
But the wrong choice will waste months and kill your momentum.

Ignore the hype.
Pick the language that matches the job you actually want.
Web dev? JavaScript.
Data science? Python.
Mobile apps? Swift or Kotlin.

Start there, ship something small, then decide if you even like it.
If this saved you time, like and subscribe for the next step.

---

## Script 2 — The mistakes that kill most junior CS job applications before anyone reads them

> **Author-model:** `mistralai/mistral-large`  
> **Affiliate product:** Teal HQ (job application tracker)  
> **Audience:** CS students and bootcamp grads applying for their first role, 20–28  
> **Length:** 30s  
> **CTA:** link in bio, free tier available

Your resume hits the ATS black hole before a human ever sees it. Here’s why.

First mistake—tailoring for the job description? No. You’re tailoring for the *keywords* the ATS scans for. If the posting says “RESTful APIs,” your resume better say “RESTful APIs,” not “built web services.”

Second—formatting chaos. Fancy templates with icons, columns, or graphics? The ATS can’t read them. Stick to simple text, standard headings, and a clean layout.

Third—vague bullet points. “Worked on a team to build an app” tells me nothing. “Designed a user authentication system using JWT that reduced login errors by 30%” tells me exactly what you did and why it matters.

This is what I use to track which versions of my resume I’ve sent where and which keywords I’ve already matched. Free tier’s enough to start. Link in bio if you want to grab it.

---

## Script 3 — What Python's GIL actually is and why threads don't speed up CPU-bound code

> **Author-model:** `mistralai/mistral-large`  
> **Affiliate product:** Modal (serverless GPU/CPU compute)  
> **Audience:** Python developers curious about performance, 22–35  
> **Length:** 40s  
> **CTA:** link in bio, $30 free credits

Python’s Global Interpreter Lock isn’t a bug—it’s a mutex that lets only one thread execute Python bytecode at a time. That means even if you spawn eight threads on an eight-core machine, they’ll take turns on the CPU, not run in parallel.

For CPU-bound work—like crunching numbers or training models—threads don’t speed things up. The GIL serializes everything. You’re still stuck on one core.

What actually works? Processes. Each process gets its own GIL, its own memory, and true parallelism. Or offload to a serverless backend where you spin up isolated workers without managing infrastructure.

I use Modal for that—link in bio if you want to grab it, comes with $30 free credits.

---
