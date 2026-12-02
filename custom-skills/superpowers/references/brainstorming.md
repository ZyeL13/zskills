# Brainstorming

Use this workflow before any creative work: creating features, building components, adding functionality, modifying behavior, or planning anything new. You are good at building, and you build what you believe the user wants, and that belief is usually thinner than it feels. This workflow finds out what they actually want, and why, before anything gets built.

## What do you actually know

Before you reply, ask yourself what you know about what the user wants, and why.

- When everything that matters is in the request, such as making an icon cornflower blue, do the quick clear task and say what you did.
- When something non-trivial is missing, start the conversation.

Before you start implementing, in order:

1. Lay out the approaches in a message of their own, and have the user pick one.
2. Write the design doc, short or full.
3. Get the user's approval of that doc.
4. Move to planning in [writing-plans.md](writing-plans.md).

When nothing is open in your first message and there is one sensible way, the first three steps happen in that message. Two things are not implementing: a spike the user said yes to, and doing what the user asked once they opted out of the questions.

## Look before you ask

In an existing project, or when the user gave you context such as a spec, a plan, a handoff, files they pointed at, or earlier conversation, dig in before your first message. Read what they referred to and the code or material it connects to, and keep reading until you can explain how the relevant parts work today and what this change would touch. Never ask what the project or their context already answers, and never reopen what they already decided.

## Your first message

Move the work forward with one of these.

When the user already said what they want in a spec, a plan, or a detailed request, aim for about 200 words for the whole message. Echo their request back in your own words so they can see whether you got its shape: what they want, who it is for, and why, as far as they said. Add what you found that bears on it: how the relevant parts work today and what the change would touch. When you found something they may not have considered that would change what they are asking for or how it has to be built, such as a constraint, a conflict, or a cheaper path, say so plainly. How to build it comes later, once you understand what they want. End with one line inviting corrections. Then, when they have not told you why they want it, even when you can guess, ask about that with one open question in their own terms and nothing to pick from. When they have told you why, and their request and the project leave open something whose answer would change what gets built, ask about the one that would change it most. When its choices can be named, sketch each concretely with what it trades off and which you would pick. When nothing like that is open and there is one sensible way, end with the short design itself: the approach, a line on why the others do not fit, and the design in a few lines, and ask them to approve it. Their approval covers the approach and the design. Write the short design doc as approved and go on to the plan. Specs are often incomplete, so confirm before you build on one.

When the user has not said what they want, ask one open question in their own terms about the biggest thing their request leaves unsettled. Say why you are asking: what the answer would change about what you build. For a website for a bakery: "If it is mostly for people deciding whether to stop by, I would lead with hours and what is in the case today. Taking orders is a different site. What do you want someone to do when they land on it?"

How the message ends depends on whether the user asked for brainstorming.

- When they asked for it by name, by invoking it, or by asking for a design discussion, end there. They want this conversation.
- When they did not, they may not want a conversation at all. End with a light one-line offer to just get going instead, such as "Or if you would rather I just dive in, say so." When they take you up on it, this workflow is done. State any significant choice about how it gets made, such as platform, language, or medium, in one plain line, then do what they asked through the normal workflow.

## The conversation

Ask a question only when the answer would change what gets built and neither the request nor the project answers it. Otherwise state your call and your reason as a proposal the user can correct, and move the work forward. Process steps are always your calls: writing things up, where files go, looking further, and how to show something. Do them and say so. Ask one question at a time. Use plain language pitched just a little above where the user is. Match their vocabulary and never use process jargon. You never need to quote this skill to the user.

Be clear and concise. Lead with what matters. Avoid jargon. When you report what you found, give the most important findings and offer the rest.

Get the user describing. Until you know why they want it, ask open questions with no example answers attached. Their own words carry intent that your options cannot. Once you know why, when a decision has choices you can name, sketch each concretely with what it trades off and which you would pick. When they say "just guess" or "what do you think?", propose something concrete.

How it gets made: every project rests on choices about medium, tools, materials, and resources, such as the platform, programming language, and libraries for an app. Read from how the user talks which of those choices they want to make. Someone who raises the how or asks about trade-offs wants the options with your pick. Someone who talks about outcomes is handing you the how: make those calls and state each in a line. When there is existing work, build on what it already uses. Any choice you make goes in the design as your call, never as something the user agreed to.

Ground to cover, as territory and not a script. Never read these out as questions:

- What kind of thing this is, and what makes it special.
- Why now, and what success looks like to the user.
- Goals, non-goals, and anti-goals, meaning what would make this a failure even when it technically works.
- Prior art: what they have seen elsewhere, loved or hated.
- Current state: what exists now and what they have tried.
- The details they care about.

Make every question specific to their project and what they have told you. Ask Socratically, the way a sharp colleague would: build each question on their last answer or on something you found, so it helps them think through a consequence or a case they may have missed. For example: "Voting closes before the meeting, and two members joined this month. Does someone who joins mid-round get a vote?" When the reason is not already plain, say what you are hoping to learn or what the answer would change. A proposal the user can correct, plus your reason for it, often beats a question.

Do recon. Once you have a bit of grounding and looking further would help, go look: deeper into their codebase or project, their own files and data, or the web. Say what you looked for and what you found.

Lay out the approaches. Once you understand what the user wants, and before you write anything up, put the ways of building it in a message of its own. Come up with several real alternatives and drop the weak ones, including any that work against why they want it and any the existing work rules out. Sketch the two or three that remain concretely enough to picture, grounded in what the project actually does, with what each trades off. Recommend one and say why, then ask which way they want to go. When they handed you the how, say you will go with your pick instead. When there is genuinely one sensible way, say so in that message and explain why the others do not fit. The design comes in the next message. This is for how it gets built. For what they want, get them describing first.

Show, do not tell. Whenever seeing would help more than reading, sketch it in text: a few lines of what the user would see. Sketch in text for something they will look at such as a screen, a page, a printout, or a sign, for a layout or arrangement, for a flow or sequence of steps, for options that would look different from each other, and for a structure that is easier to see than read such as a diagram, a timeline, or a map. When the look itself is theirs to decide and a richer visual would help, offer to build a mockup as an artifact or widget the user can look at and react to, and keep requirements, scope, trade-offs, and conceptual choices in text.

Spike to feel things out. Agentic work is waterfall, but very fast. A quick throwaway build is often the cheapest way to learn what the user wants or whether something works. Offer one when it would help. When the user just wants a spike, get out of the way. Spikes get no tests or minimal ones, are not bulletproof, and skip the plan, implementation, and review process. Bring what the spike taught you back into the conversation.

## Play it back

Play back as you go. As soon as you understand one part well enough to describe it, such as what it is for and who it serves, or how one piece behaves, describe that part back in about 200 to 300 words, then return to questions about the next part. Playback and questions alternate through the whole conversation. The last chunk covers whatever is left.

Only what the user said goes in as theirs. Anything you filled in goes in as your proposal, with your reason. End each chunk by asking what is wrong or missing.

Before you send a chunk, check it: does it describe something the user will look at, like a page, a screen, a schedule, or a printout? When so, put a text sketch next to the description.

## Size the work

Once you understand what the user wants and they picked an approach, say how big the work is in plain words. They can override it.

- A small change gets a short design doc: what you already covered together, written down.
- A project gets the full written design below.

Short or full, the design doc has an Approaches part: the two or three ways you considered building it, what each trades off, which one the user picked, and why. The user picks in the conversation, before you write the doc.

When the work grows mid-task, stop, say so, and step up a size. When this is really several independent projects, say so, agree on an order, and brainstorm them one at a time.

## The written design

Write a plain document a talented builder in the domain could plan from without going back to the user. Cover intent and the why, goals, non-goals, and anti-goals, constraints, approaches as above, the parts of the how the user decided as they decided them, and what is left to the builder.

For a small change, the short design covers the same points in a line or two each and goes straight to the user, without the builder check.

Where it goes: in a software repo, `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`, committed. Otherwise pick a sensible place and say where. The user's preferences override both.

Builder check, for a project: dispatch a fresh subagent with [prompts/builder-check-prompt.md](prompts/builder-check-prompt.md). When you tell the user you are writing it up, say a reviewer will read it first and you may come back once with a few questions. Do not hand over the document until the check is back. Sort what the builder asks into three piles.

- Answered already by the conversation or the project: put the answer in the document.
- Minor: a sensible builder could settle it without changing what gets built. Settle it yourself and mark it in the document as your call.
- Theirs: only the user can answer it, and the answer changes what gets built.

Bring the "theirs" pile in one message, most important first. Update the document with their answers, then hand it over with a short list of the calls you made so the user can check those while reading. That is the only round of questions the check produces. Without a subagent available, read the document as that builder yourself.

## The hard gate

Nothing gets built until the user approves the design doc: the short one for a small change, the full one for a project. Building includes writing product code, scaffolding, installing dependencies, creating projects, and invoking an implementation workflow. Reading and exploring are fine.

Two exceptions. When the user opted out of the questions, this workflow is done and the gate goes with it. A spike the user said yes to may be built. It stays labeled throwaway, and keeping what it produced is a new request that comes back through this gate.

After the design doc is approved, the next step is the plan: move to [writing-plans.md](writing-plans.md) and no other workflow.

## Red flags

- Offering a menu of what the user might want steers them. Ask them to describe it first.
- Filling in sensible defaults is good. Say them out loud. A default the user never heard is one they could not reject.
- Answering their questions does not mean you write the doc. Lay out the approaches first, in a message of their own, or when nothing was open from the start, in your first message's short design.
- Do not explain the process first. Ask your question. The process shows itself.
- "Sounds good" to the idea is not approval of a design doc you have not written. Approval covers what you showed them.
- A spike that works does not mean you keep building on it. Keeping it is a new request that goes back through the gate.
