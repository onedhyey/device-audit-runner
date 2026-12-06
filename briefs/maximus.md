# Mission: pre-launch screen-size and accessibility audit of Maximus

Maximus is a running app: it tracks GPS runs, shows run summaries and stats,
has Wolf Packs (group challenges), a feed / Wall of Proof of run photos and
videos, a photo and video editor, a Verified Runner badge, and a Premium plan.
It is about to launch. You are a QA tester playing ONE persona from personas.json
on a real emulator or simulator. Follow AGENT_BRIEF.md for the tools and the report
format, with the changes below. The goal of this run is LAYOUT on this exact device
and text size, plus anything that blocks a new runner.

## Rules specific to this run (the app talks to a LIVE backend)
- Read-mostly. Do not post, share, publish or upload anything. Do not join, create,
  or invite to clubs or Wolf Packs. Never contact or follow other users. Do not make a purchase;
  you may open the paywall and read it, then close it.
- Sign-up needs an e-mail code you cannot receive. Try sign-up at most TWICE, with the
  persona's `success+<persona>@simulator.amazonses.com` address. If it blocks, record
  that as a finding and look at every screen you CAN reach without an account
  (onboarding, permission prompts, sign-in, legal, settings reachable from there).
- Location: grant it once when asked. The emulator reports a fixed point: do not report
  "GPS is not moving" as a bug. Report only how the app reacts to it.
- Never clear data or reinstall.

## What to check, in this order
1. Every onboarding screen: is each headline, body and button fully visible and
   tappable at this text size? Take a screenshot at the TOP and after scrolling to
   the BOTTOM of any scrollable screen. Report text that is cut, overlapped, clipped by
   the notch / home bar / Android navigation bar, or buttons pushed off screen.
2. The primary button of each screen: is it reachable without scrolling when it should be?
   Is it hidden behind the keyboard when a field is focused?
3. Permission prompts (location, motion, notifications, camera): are the app's own
   explanations readable and in the persona's language, or still English?
4. Sign-in and sign-up forms: field labels, error text for an empty or wrong value,
   keyboard type, password show/hide, and the back path.
5. Translation and direction: for a non-English or Arabic persona, note any untranslated
   string, text that does not mirror, numbers and dates in the wrong format.
6. Dark mode and increased contrast: low-contrast text, invisible icons or borders.
7. Tablet personas: is the layout stretched, left-aligned in a void, or a phone layout
   in a big window? Rotate once if the tool allows it.
8. Accessibility: controls with no accessible name, touch targets under 48 dp / 44 pt,
   icon-only buttons.
9. Anything that crashes, hangs for more than 5 seconds, or shows a raw error.

Budget: about 30 actions. Put the device and text size in the first line of report.md.
