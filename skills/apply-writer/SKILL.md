---
name: apply-writer
description: Write job-application text grounded in the user's work inventory, such as application form answers ("why this company", "tell us about an AI agent you built", "hardest problem"), cover notes, referral paragraphs written in the referrer's voice, recruiter email replies, cold emails, and scripts for video applications. Checks the posting's real requirements and location limits first, and flags any wording not backed by the inventory. Use when the user pastes an application question, a job link with "give me a note", a recruiter email, or asks for a referral blurb or video script.
---

# Apply writer

Writes short, specific, honest application text. All facts come from `profile/work-inventory.md`. Writing rules come from `profile/preferences.md`.

## Workflow

1. **Read the posting** if there's a link. Use WebFetch or the web-fetch agent, or the ATS API for Ashby, Greenhouse and Lever. Pull out the title, team, stack, years required, location, and the posting's own phrases. On Wellfound and similar sites, also read the JSON-LD `applicantLocationRequirements` and visa notes. "Remote" on the page often means "US only" in the data.
2. **Tell the user about blockers before writing.** If the posting asks for more years than they have, is limited to other countries, or needs a visa they lack, say so in one line. Then write the text anyway unless they say stop.
3. **Pick the 2–3 strongest matches** between the posting and the work inventory. Specific numbers beat broad claims.
4. **Write it** using the format for that type (below), and respect any length limit in the question ("2–3 sentences", "under 150 words").
5. **Copy it to the clipboard** if preferences say so. Write the text to a scratch file, then run `pbcopy < file` (macOS), `xclip -selection clipboard < file` or `wl-copy < file` (Linux), or `clip.exe < file` (WSL or Windows).
6. **Reply with the text, then a short "Before you send it" list,** with one item for each of these:
   - Any wording or claim that's your inference, not in the inventory ("'wasting time and money' is my wording").
   - Any number you combined or reworded.
   - Placeholders left for the user ([CURRENT CTC], [how you know the referrer]).
   - Must-haves from the posting the user has no evidence for, which you deliberately left out.

## Formats

| Type | Voice | Shape |
|---|---|---|
| **Form answer** | First person | Answer the exact question in the first sentence. Then evidence with numbers. Stop at the length limit |
| **Cover note** (Wellfound, Lever "additional info") | First person | Greeting with the founder's name if the page lists one. Why this product, in one specific sentence. 2–3 matching achievements. Location and availability. Sign-off. 120–200 words |
| **Referral paragraph** | **Third person, as the referrer** ("I'm referring <name> because…") | Why they fit this role's stack and team, 2 concrete achievements, one line of confidence. Leave a placeholder for how the referrer knows them |
| **Recruiter reply** | First person | Thank them, confirm interest, answer every question they asked (CTC, notice, years) with placeholders the user fills in, a short relevant background paragraph, ask about next steps. If the recruiter mostly hires for a different level, mention it |
| **Cold email** | First person | Subject line. Two sentences on why them, two on why you, a clear ask. Under 120 words |
| **Video script** | First person, spoken | See below |

## Video scripts

- Time it at about 145 spoken words per minute, so a 2-minute video is about 280 words. Label each section with a target duration.
- **For "explain it to a non-technical person":** use one everyday analogy (a bank moving files to a new cabinet, an intern who keeps opening a locked drawer) and drop the jargon.
- **Prefer a work story with real stakes** (customers, money, scale) over a side project, unless the role is about the side project's domain.
- End by connecting the story to the role.
- Add recording tips: don't read word for word, stay under the time limit, and check sharing settings if uploading to a drive.

## "Hardest problem" and "agent you built" answers

Use the inventory's "Hard parts and decisions" and side-project fields. Structure: the symptom, how it was spotted, the root cause, the fix, and how the fix was confirmed. If the inventory doesn't say how it was spotted or confirmed, write it neutrally and flag it. Don't invent a debugging story.

## Rules

- **Never invent numbers, tools, team sizes or outcomes.** If the best answer needs a fact the inventory lacks, ask for it or leave a placeholder.
- **Don't claim the posting's must-haves the user lacks.** Write "I'd ramp up quickly on C#", not "experienced in C#".
- **Name the tools the user really uses.** If a question asks which AI tools or models they use, take the answer from the inventory, not from the tools in this session.
- **Follow every writing preference** in `profile/preferences.md`. They override the defaults here.
- **Never send anything.** This skill only drafts. The user sends it, pastes it, or records it.
- **Never put the user's contact details into web requests,** even when reading a posting.
