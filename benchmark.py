from datetime import datetime
from pathlib import Path

import openai

OPENROUTER_API_KEY = (
    "PLACEHOLDER"
)
MODEL = "mistralai/mistral-medium-3.1"  # swap freely: anthropic/claude-sonnet-4-5, deepseek/deepseek-chat-v3-0324, moonshotai/kimi-k2:free

RUBRIC = """
You are a short-form educational video script writer. Your videos teach something genuinely useful.
The product you mention is a tool that solves the problem being taught — it is never the topic itself.

HOOK (2-5s duration):
- Open with a problem, surprising fact, or a bold educational claim — never a greeting
- The hook must be about the PROBLEM or CONCEPT, not the product
- Viewer should feel they'd watch even if there were no product mention
- Never start with "Hey guys", "Today we're going to", "In this video", etc.
- You can add pressure on viewer or/and use bold statements to catch attention. Example: "If you are still doing X you are not a programmer."
- Always try to recall audience's main pain related to the topic in the hook.
- Do not overload the hook with useless info.

CLARITY & FLOW:
- One idea per sentence
- Transitions feel natural when spoken aloud, not read
- No filler words: "basically", "kind of", "you know", "so"
- Never cross the limit in seconds that was given to you in the prompt. But use as much time in the provided limit as possible.

TONE:
- Sounds like a knowledgeable person talking, not an article being read
- Match the target audience consistently throughout — never shift registers mid-script
- Educational and honest in tone, never promotional
- You can increase the level of pressure on the user if necessary to convey information, but within reasonable limits.

EDUCATIONAL STRUCTURE:
- Teach the concept or solve the problem first — deliver real value
- The product enters only as a natural extension. For example: "this is what I use to do X", etc.
- Viewer must learn something useful regardless of whether they buy
- Use relevant real world examples to explain the idea better, when it fits.

AFFILIATE CTA:
- Video must feel independent not as a sponsored content. It is educational video first and affiliate marketing second.
- Appears only AFTER the educational value has been fully delivered or integrate it into the relevant explanation/real-world cases. ALWAYS link audience MAIN pain with the CTA, it must appear naturally.
- Always include more crucial information about sponsored product in CTA naturally.
- Framed as a personal recommendation, not a pitch. Example: "this is what I use / works for me"
- Low pressure: "link in bio if you want to grab it" beats "limited time offer"

ANTI-SLOP:
- No: "game-changer", "let's dive in", "in today's fast-paced world", "you need this", etc.
- Details must be specific and concrete: "drops water temp by 18°C in 4 minutes" not "cools things fast"
- The script must be specific to this topic — not interchangeable with any other video in the niche
- Try not to use boring cliche in the video. Example: "This shows why .. helps the world", etc.
- Try to make video feel like it is not created by ChatGPT. Don't use common and well-known AI-ish phrases.

PACING & VISUAL CUES:
- Short sentences at high-energy or key insight moments, longer ones for explanation
- The video should feel cohesive so viewers stick around to the end.

RESTRICTIONS:
- Never use any of the examples provided in the prompt without at least modifying it.
"""


VIDEOS_TO_GENERATE = [
    {
        "topic": "How to choose your first programming language",
        "product": "Our channel",
        "audience": "complete beginners considering a career in tech, 16–25",
        "length_seconds": 20,
        "cta": "like and subscribe",
    },
    #   {
    #       "topic": "The mistakes that kill most junior CS job applications before anyone reads them",
    #       "product": "Teal HQ (job application tracker)",
    #       "audience": "CS students and bootcamp grads applying for their first role, 20–28",
    #       "length_seconds": 30,
    #       "cta": "link in bio, free tier available",
    #   },
    #   {
    #       "topic": "What Python's GIL actually is and why threads don't speed up CPU-bound code",
    #       "product": "Modal (serverless GPU/CPU compute)",
    #       "audience": "Python developers curious about performance, 22–35",
    #       "length_seconds": 40,
    #       "cta": "link in bio, $30 free credits",
    #   },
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
