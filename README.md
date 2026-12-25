# First Meeting Kit

Pick who you're meeting and the suitcase packs itself: what to ask, what to show, a value to talk about, a customer story and the next step.

**[Try it live](https://tonii-commits.github.io/first-meeting-kit/)**

This is an unofficial sample I made for a job application at Tribe AI. Tribe didn't make or approve it.

![An open blue suitcase packed for a meeting with a health company](img/case-health.webp)

## The idea

Tribe says its new engineers ship their first code in under five days. I wanted to see what the same idea could look like for a new seller: everything for one good first meeting, in one place, in plain words.

## What's on the page

- A 3D suitcase that repacks for four kinds of customer. Pick an item and it lifts out
- A value calculator to fill in with the customer, with a careful number and a hopeful one
- Eight tags that check a deal. They're the eight parts of MEDDPICC, written the way you'd say them
- A first week for a new seller, with a clear finish line each day
- How I'd roll it out, and what I don't know yet

## Known limits

- The questions, demo ideas and first week are my own suggestions, not Tribe's process.
- The starting numbers in the calculator are examples.
- The forecast rules are a simple starting point. A sales leader should set the real ones.
- No seller has used it yet, so there are no results.

## How it's built

- `rules.js` holds the content, the math and the deal check. It has no page code, so every rule is tested.
- `index.html` is the page. Nothing is saved or sent.
- `scene/` builds and renders the 3D suitcases in Blender.

Open `index.html` to run it. Run the tests with `node --test`.

Customer stories come from [Tribe's public case studies](https://www.tribe.ai/case-studies), and the five-day fact from [an interview with Tribe's CTO](https://claude.com/customers/tribe-ai). I read both on December 24, 2026.

Built with Claude Code.

Typefaces: Familjen Grotesk and Instrument Sans, under the SIL Open Font License (`fonts/OFL.txt`).
