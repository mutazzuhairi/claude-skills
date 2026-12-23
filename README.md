# Claude skills

A Claude Code marketplace with skills by Mutaz Zuhairi.

## Install

In Claude Code:

```
/plugin marketplace add mutazzuhairi/claude-skills
/plugin install flow-explainer@mutaz-skills
```

## Skills

### flow-explainer

Turns a system, module or business process into an interactive page that non-technical people understand.
Every step shows a real screenshot, where to find it, who does it, and one short sentence.

Ask Claude, for example:

> Make a page that explains how our leave request works, step by step, with screenshots.

It needs Python 3 with Pillow (`pip install pillow`), and a browser tool so that Claude can take the screenshots.
