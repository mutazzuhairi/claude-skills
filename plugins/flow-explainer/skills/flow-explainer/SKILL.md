---
name: flow-explainer
description: Build an interactive page (claude.ai artifact) that explains how a system, module or business process works, step by step, with a real screenshot from the live system at every step, where to find that screen, who does it, and one short plain sentence. Use this whenever someone wants a flow, module, feature or process explained to people who are not technical, such as "make an artifact to show how this works", "explain the module with screenshots", "show me the flow step by step", "make a demo or guide for the team", "same kind of page as last time", or when they keep asking "what is this screen?" or "where is this?". Also use it to update such a page after the system changed. Not for technical architecture diagrams, API docs or slide decks.
---

# Flow explainer

The reader is a busy business person who has never seen the system. After two minutes on the page
they should be able to say: what starts it, who does what, where to click, where it waits for a
person, and what is not working yet. If they have to ask "where is this?", the page failed.

What you deliver: one interactive page. The reader picks a step, clicks through it, and makes the
decision themself. Each stop shows **who**, **what** (a few words), **one short sentence**,
**where in the system**, **is it ready today**, and **a real cropped screenshot** that enlarges.

## 1. Learn the real flow first

Read the code (views, buttons, permission checks, states) and open the real screens. Do not write
the flow from memory, a ticket or a prototype: those say what was planned, not what exists.

For every stop, find out:

| Question | Why it matters |
|---|---|
| Who does it: a person, the system or the AI? | Showing an automatic check as "a person decides" misleads everyone |
| What must be filled in before it? | The order on the page has to be the order of real use |
| Where exactly is it? Menu, record, tab, section, button | The most common question |
| What happens for each answer: yes, no, change, missing | People ask "and if I say no?" |
| Does it wait for someone? Who is told? | "It runs alone" and "it stops until you approve" must not be mixed up |
| Does it work today, or is it sample data or not connected? | A demo mistaken for the real thing costs trust |

Check permission rules in the code before you name who may approve something.

## 2. Plan the steps

- 5 to 7 steps, in the order of real use, named as actions: "Ask for leave", "Approve or refuse".
- 1 to 4 stops in each step. Common stops: Start, Add files, AI prepares, AI checks, Person decides.
- End each step with 1 to 3 outcomes as buttons. Always include the unhappy one if it exists.
- One sample case runs through the whole page (one order, one request), so every screen connects.
- Start where the user starts: the menu and button that open the first window, not the window itself.

## 3. Take the screenshots

Use a test or staging system. Create one clearly named sample record if needed ("..., sample") and
tell the user what you created, including anything the system created by itself.

- Show no real client, employee or learner data, and no keys or passwords.
- Crop to the part being explained, but keep the thing to click **and** a landmark such as the tab
  name or section title. A crop that cuts off the button is useless.
- Move the mouse pointer away. Capture wide enough that text stays readable: 850 to 1200 px.
- For windows that change data (Won, Lost, Send, Delete): open, capture, then **discard**. Afterwards
  confirm that the record did not change.
- Capture every outcome too, not only the happy path.
- Look at each picture after cropping. Confirm that the file was really saved; a full disk fails silently.

## 4. Write the words

Short and plain. The reader may not be a native English speaker.

- Title of a stop: what the person does, up to 8 words. Text: one sentence, two at most.
- Use the exact labels on the screen for buttons and tabs.
- Explain what a thing is *for*, not how it is built. No API, model, field or class names.
- Explain any code or abbreviation at the point where it appears ("PR-014 is a request number").
- `where`: `Time Off > open the request > Details tab > Dates`.
- `status`: "Ready", or say plainly what is missing: "Sample answers, the real AI is not connected".
- Rules at the bottom: at most 4 facts that are always true, such as "The system approves alone: Never".
  Each one must be proven in the code.

## 5. Build

Write `flow.json` (format and a full example: `references/flow-format.md`), then:

```bash
python3 <skill>/scripts/build.py flow.json <screenshots folder> <output folder>
```

The script crops and shrinks the pictures, fills `assets/template.html` and refuses to build if a
stop has no location, picture, description or status. Fix what it lists rather than bypassing it.
Needs Python with Pillow. Change the look only in the template, so that all pages stay alike.

## 6. Check before you show it

Serve the output folder locally and open it in a browser. Run `scripts/check.js` in the page at
360 px wide and at desktop width. It clicks through every step and outcome, and reports broken
pictures, sideways scrolling, missing locations and an enlarge window that fails. `bad` must be empty.
Then look at the first step, one outcome and the last step yourself, in light and dark.

Read the page once as the reader: at each picture, can you answer "where is this, who does it, and
what happens next?"

## 7. Deliver

Read the artifact server's `guide` (topics `pages` and `design`) once per session, then create the
artifact with `publish_files`: `index.html` and every picture. It starts private to the user. If no
artifact tool is available, give the folder path.

Reply with the link and at most a small table of the steps. Say what is sample or not connected, and
which sample records you created.

## 8. Keep it true

- When the user points at a screen and asks "what is this?", answer in one or two sentences, and fix
  the page too: the next reader will have the same question.
- If you find that the page was wrong, say so plainly and correct it.
- When the system changes, retake the affected pictures and update the same artifact (same link).
  Send only changed files with `base_version`.
- Keep `flow.json` and the screenshots in a folder that is not temporary, so updates are easy.
