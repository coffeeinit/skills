---
name: research-synthesis
description: Synthesize user research into ranked themes, insights, and recommendations. Use when interview transcripts, survey results, usability notes, support tickets, NPS responses, or app reviews need to become patterns, segments, and prioritized next steps.
argument-hint: "<research data, transcripts, or survey results>"
metadata:
  version: "1.0.0"
---

# /research-synthesis

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Turn raw user research into decisions. This skill only analyzes data that already exists.

## 1. Gather

Accept interviews, surveys, usability notes, support tickets, NPS/CSAT, sales-call notes, and reviews, pasted or from connected tools (`~~user feedback`, `~~product analytics`, `~~knowledge base`, `~~meeting transcription`).

Establish first: the research question, how many sources/participants, the timeframe, and what decision this informs. If that is unclear, ask before synthesizing.

## 2. Extract, then theme

Per source, extract observations, verbatim quotes, actual behavior, pain points, positive signals, and segment/context. Keep observations separate from interpretations: "5 of 8 users clicked the wrong button" is an observation; "the button is confusing" is an interpretation.

Group observations into themes (affinity mapping: cluster first, label after, let labels emerge). Count frequency across participants and rate impact. Note contradictions and surprises instead of averaging them away.

Rank findings by frequency x impact:

- High frequency + high impact: top priority
- Low frequency + high impact: important for a segment
- High frequency + low impact: quality-of-life
- Low frequency + low impact: note, deprioritize

## 3. Check the evidence

- **Behavior beats stated preference.** What people do is stronger than what they say they want; flag where they conflict.
- **Surveys:** report distributions, not only averages. Watch non-response bias and do not over-read small differences; a 0.1 NPS move is noise.
- **Triangulation:** a finding seen in interviews + tickets + analytics is stronger than one source. When sources disagree, check for different populations before picking a winner.
- **Confidence:** 2 interviews is a hypothesis, not a conclusion. Say so per finding.

## 4. Output

```markdown
## Research Synthesis: [Study Name]
**Method:** [Interviews / Survey / Usability] | **Participants:** [X] | **Date:** [range]
**Question:** [what this had to answer]

### Executive Summary
[3-4 sentences]

### Key Findings (5-8, ranked by frequency x impact)
#### 1. [Finding in one sentence]
**Evidence:** "[quote]" — [participant type]; [X of Y participants]
**Impact:** High/Med/Low | **Confidence:** High/Med/Low
**Implication:** [what this means for the product]

### User Segments
| Segment | Behavior | Needs | Size |
|---|---|---|---|

### Recommendations
1. **[High]** [specific action] — [tied to which finding]

### Open Questions
- [what we still do not know, and how to learn it]

### Methodology Notes
[limits and biases]
```

Recommendations must be specific enough to act on: not "improve onboarding", but "add a progress indicator to the setup flow". Segments must come from behavior, not demographics or imagination, and a segment that changes no decision should be cut.

## 5. Extend, if asked

Offer follow-ups only when useful: a research plan for open questions, persona docs, or roadmap implications.
