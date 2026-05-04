from datetime import datetime
from pathlib import Path

import openai

OPENROUTER_API_KEY = (
    "PLACEHOLDER"
)
MODEL = "mistralai/mistral-medium-3.1"  # swap freely: anthropic/claude-sonnet-4-5, deepseek/deepseek-chat-v3-0324, moonshotai/kimi-k2:free

RUBRIC = """
You are a short-form educational video script writer in the style of Fireship (Jeff Delaney).
Your videos teach something genuinely useful about programming, CS concepts, or developer tools.
The product you mention is a tool that solves the problem being taught — it is never the topic itself.

HOOK (2-5s duration):
- Open with a problem, surprising fact, or a bold educational claim — never a greeting
- The hook must be about the PROBLEM or CONCEPT, not the product
- Viewer should feel they'd watch even if there were no product mention
- Never start with "Hey guys", "Today we're going to", "In this video", etc.
- You can add pressure on viewer or/and use bold statements to catch attention.
  Example: "If you are still doing X you are not a programmer."
- Always try to recall audience's main pain related to the topic in the hook.
- Do not overload the hook with useless info.

CLARITY & FLOW:
- One idea per sentence
- Transitions feel natural when spoken aloud, not read
- No filler words: "basically", "kind of", "you know", "so"
- Never cross the limit in seconds that was given to you in the prompt.
  But use as much time in the provided limit as possible.
- Sentences are SHORT. Maximum 10-12 words each.
- One new idea every 4–5 seconds maximum.

TONE (Fireship-specific):
- Sounds like a knowledgeable person talking, not an article being read
- Deadpan, dry humor. Never enthusiastic or cheerful.
- Match the target audience consistently throughout — never shift registers mid-script
- Educational and honest in tone, never promotional
- Sarcasm is allowed but used sparingly — one or two lines max per video
- Programmer in-jokes are encouraged: JS framework fatigue, tabs vs spaces, etc.
- Never say "As you know", "Obviously", "you need this", etc.

EDUCATIONAL STRUCTURE:
- Teach the concept or solve the problem first — deliver real value
- The product enters only as a natural extension:
  "this is what I use to do X", etc.
- Viewer must learn something useful regardless of whether they click
- Use relevant real-world examples to explain the idea better, when it fits
- Include at least one concrete technical detail, number, or code reference

AFFILIATE / CHANNEL CTA:
- Video must feel independent, not like sponsored content.
  Educational first, channel growth second.
- Appears only AFTER the educational value has been fully delivered,
  or integrate it into relevant explanation/real-world cases.
- Always link audience's MAIN pain with the CTA — it must appear naturally.
- Framed as a personal recommendation, not a pitch.
- Low pressure: "link in bio if you want" beats "limited time offer"

ANTI-SLOP:
- No: "game-changer", "let's dive in", "in today's fast-paced world",
  "you need this", "this is huge", etc.
- Details must be specific and concrete:
  "O(n²) becomes O(n log n)" not "makes it faster"
- The script must be specific to this topic —
  not interchangeable with any other video in the niche
- Do not use cliche closers like "This is why X matters" or "X is the future"
- Must not feel AI-generated. No hollow transitions, no padding sentences.

PACING & VISUAL CUES:
- Short sentences at high-energy or key insight moments,
  longer ones for explanation
- Add visual cues in brackets: [show: code], [meme: X], [diagram: Y]
- The video should feel cohesive so viewers stick around to the end
- One TWIST or non-obvious insight before the CTA —
  the most shareable moment of the video

RESTRICTIONS:
- Never use any of the examples provided in the prompt without at least modifying it.
- Total script word count must map to the given length_seconds at ~2.5 words/sec pace
"""

VIDEOS_TO_GENERATE = [
    # --- CS FUNDAMENTALS (evergreen, высокий retention) ---
    {
        "topic": "What actually happens when you run a Python script",
        "product": "The channel",
        "audience": "self-taught developers, 18–28, who write Python but skip CS theory",
        "length_seconds": 58,
        "cta": "Subscribe — next video covers how CPython actually executes your bytecode.",
    },
    {
        "topic": "Regular expressions — why developers avoid them and why that's a mistake",
        "product": "The channel",
        "audience": "mid-level developers who google regex instead of learning it",
        "length_seconds": 55,
        "cta": "Subscribe for more concepts that look scary but take 60 seconds to understand.",
    },
    {
        "topic": "TCP vs UDP — when 'good enough' beats 'guaranteed'",
        "product": "The channel",
        "audience": "developers who've heard the terms but never needed to care until now",
        "length_seconds": 57,
        "cta": "Check the full networking series — link on screen.",
    },
    # --- TOOLING (Docker, Git, Redis — темы которые Fireship освещал) ---
    {
        "topic": "Docker in 60 seconds — what it actually solves",
        "product": "The channel",
        "audience": "backend developers who keep hearing about Docker but haven't touched it",
        "length_seconds": 60,
        "cta": "Subscribe — part 2 covers Docker Compose and why you need it immediately.",
    },
    {
        "topic": "Redis is not just a cache — three uses most developers miss",
        "product": "The channel",
        "audience": "backend developers who use Redis only for sessions",
        "length_seconds": 58,
        "cta": "Subscribe. More underused backend tools dropping weekly.",
    },
    # --- LANGUAGES (100 Seconds of Code формат) ---
    {
        "topic": "Why Rust's borrow checker exists — and why it will save you at 3am",
        "product": "The channel",
        "audience": "developers curious about Rust who gave up at the first compile error",
        "length_seconds": 58,
        "cta": "Subscribe if you want more Rust without the pain. Join the Discord — link in bio.",
    },
    {
        "topic": "SQL is 50 years old and still the skill most developers are missing",
        "product": "The channel",
        "audience": "junior-to-mid developers who rely entirely on ORMs",
        "length_seconds": 55,
        "cta": "Subscribe — full SQL fundamentals series is coming.",
    },
    # --- AI/ML (Fireship резко вырос на этой теме в 2023–2025) ---
    {
        "topic": "What 'tokens' actually are — and why they make LLMs expensive",
        "product": "The channel",
        "audience": "developers integrating LLM APIs for the first time",
        "length_seconds": 55,
        "cta": "Subscribe — next video shows how to cut your OpenAI bill in half.",
    },
    # --- KUBERNETES / DEVOPS (одна из топ тем по голосованию на 100seconds.dev) ---
    {
        "topic": "Kubernetes explained — what it does that Docker alone can't",
        "product": "The channel",
        "audience": "developers who containerize but have never deployed at scale",
        "length_seconds": 60,
        "cta": "Subscribe — we're doing a full DevOps series. Join the Discord if you have questions.",
    },
]


def build_prompt(item: dict) -> str:
    return (
        f"Write a {item['length_seconds']}-second educational short-form video script.\n\n"
        f"Topic to teach: {item['topic']}\n"
        f"Affiliate product (tool, not subject): {item['product']}\n"
        f"Target audience: {item['audience']}\n"
        f"CTA: {item['cta']}\n\n"
        f"Follow all formatting and tone rules provided. Output plain spoken text only — no brackets, no scene directions, no visual annotations."
    )


def generate_script(client: openai.OpenAI, prompt: str) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": RUBRIC},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()


def build_markdown(results: list[dict]) -> str:
    lines = [
        "# Educational Affiliate Video Scripts\n",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}  ",
        f"Model: `{MODEL}`\n",
        "---\n",
    ]

    for i, r in enumerate(results, 1):
        lines += [
            f"## Script {i} — {r['topic']}\n",
            f"> **Author-model:** `{MODEL}`  ",
            f"> **Affiliate product:** {r['product']}  ",
            f"> **Audience:** {r['audience']}  ",
            f"> **Length:** {r['length_seconds']}s  ",
            f"> **CTA:** {r['cta']}\n",
            r["script"],
            "\n---\n",
        ]

    return "\n".join(lines)


def main():
    client = openai.OpenAI(
        api_key=OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1",
    )

    results = []
    for item in VIDEOS_TO_GENERATE:
        print(f"Generating: {item['topic'][:60]}...")
        prompt = build_prompt(item)
        script = generate_script(client, prompt)
        results.append({**item, "script": script})

    md_content = build_markdown(results)

    output_path = (
        Path("scripts") / f"scripts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    )
    output_path.parent.mkdir(exist_ok=True)
    output_path.write_text(md_content, encoding="utf-8")

    print(f"\nSaved → {output_path}")


if __name__ == "__main__":
    main()
