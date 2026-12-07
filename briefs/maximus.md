# Mission: pre-launch screen-size and accessibility audit of Maximus

Maximus is a running app: it tracks GPS runs, shows run summaries and stats,
has Wolf Packs (group challenges), a feed / Wall of Proof of run photos and
videos, a photo and video editor, a Verified Runner badge, and a Premium plan.
It is about to launch, in English only. You are a QA tester playing ONE persona from
personas.json on a real emulator or simulator. Follow AGENT_BRIEF.md for the tools and
the report format, with the changes below. The goal of this run is LAYOUT and USABILITY
on this exact device and text size, across EVERY screen a runner can reach.

## Your login
Your persona's `login` field in personas.json says which test account you use.
Read briefs/login.local.md: it holds that account's e-mail and password, or says you have none.
- With an account: on the welcome screen choose "Continue with email", sign in with it,
  and finish any onboarding steps the account still shows. Then test the signed-in app.
  The account is shared with other testers: if it is already set up, carry on from there.
- Right after sign-in a red "meet maximus." card may appear. Its "Join the pack" button only
  starts profile setup (name, handle, goals): it does NOT join a Wolf Pack, so tap it and finish
  setup with a short test name. Use "sign out" only if you are stuck.
- Without one: test as a guest ("Try a run without an account"), and, only if your goal
  says to create an account, try sign-up ONCE with `success+<persona>@simulator.amazonses.com`.
  Sign-up is protected by a bot check that emulators often fail, and it needs an e-mail code
  you cannot receive: if it stops there, note how the app explains it and move on.
- Never write the password into report.md or findings.json. Outside that first setup, never
  change the account's e-mail, password, name or photo.

## Rules (the app talks to a LIVE backend with real users)
- Do not post, share, publish, comment, react or upload anything. Do not join, create or
  invite to clubs or Wolf Packs. Never follow, message or challenge other users.
- Do not make a purchase: open the paywall, read it, close it.
- A run: you may start one, let it go for about 20 seconds, stop it, and look at the summary.
  DISCARD it at the end if the app offers that; never share it.
- The editor: you may open the photo/video editor and the share screen to check their layout,
  then back out without exporting or posting.
- Location: grant it once when asked. The emulator reports a fixed point: do not report
  "GPS is not moving" as a bug. Report only how the app reacts to it.
- Never clear data, reinstall, sign out of another session or delete the account.
- The app is English-only on purpose: do not report missing translations. Do report
  English text that is wrong, unclear, cut off or inconsistent.

## What to check, in this order
1. Onboarding and sign-in: is every headline, body and button fully visible and tappable at
   this text size, with and without the keyboard open? Screenshot the TOP and BOTTOM of any
   scrollable screen.
2. Each main tab (Arena / feed, run, ranks, friends, profile) and the screens one tap behind
   them: settings, a run summary, stats, Wolf Packs, the Verified Runner badge, the paywall,
   legal pages. Report cut text, overlaps, content hidden under the tab bar, notch, home bar
   or Android navigation bar, and buttons pushed off screen.
3. The primary button of each screen: reachable without scrolling when it should be? Hidden
   behind the keyboard when a field is focused?
4. Permission prompts (location, motion, notifications, camera): is the app's own
   explanation clear and readable?
5. Forms: labels, error text for an empty or wrong value, keyboard type, the back path.
6. Dark mode and increased contrast: low-contrast text, invisible icons or borders.
7. Tablet personas: is the layout stretched, left-aligned in a void, or a phone layout in a
   big window?
8. Accessibility: controls with no accessible name, touch targets under 48 dp / 44 pt,
   icon-only buttons.
9. Anything that crashes, hangs for more than 5 seconds, or shows a raw error.

Budget: about 45 actions. Put the device, text size and account letter (or "guest") in the
first line of report.md.
