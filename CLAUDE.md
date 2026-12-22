# Boomkraft Outreach Rules

Rules Claude must follow when scraping leads, drafting, and sending emails
from the Boomkraft account in this repo. Fill in the `TODO` sections with
your specifics — until then, Claude should treat the defaults below as
placeholders, not confirmed policy, and ask before sending anything.

## Tone & voice

TODO — describe the tone (formal/casual), voice, and any banned claims or
required disclaimers for outreach emails.

## Compliance

TODO — confirm/adjust. Defaults until specified otherwise:
- Every email includes an unsubscribe/opt-out instruction and Boomkraft's
  physical mailing address (CAN-SPAM).
- No purchased/scraped email lists without a lawful basis to contact them.
- Honor opt-outs and do-not-contact requests permanently — track them
  somewhere in `leads/` and check before every send.
- No misleading subject lines or sender information.

## Send limits & cadence

TODO — confirm/adjust. Defaults until specified otherwise:
- Draft-first: no email sends automatically without explicit human approval.
- Max sends per day: TODO (placeholder: 50/day).
- Delay between individual sends: TODO (placeholder: a few seconds, to avoid
  spam-filter triggers).
- No more than one initial outreach email per lead; follow-up cadence: TODO.

## Data handling

- Lead data (`leads/`) and drafts (`drafts/`) contain personal data and must
  never be committed to Git (enforced by `.gitignore`).
- Scraping should only pull publicly available website content; see
  `README.md` for what's in scope.

## Recruitment ad design rules (RS Links)

- **Every ad must include a prominent picture of the positions being advertised, showing people
  doing the job** (e.g. a rider riding a bike, a driver at the wheel, a worker on the factory
  floor, a tailor at a sewing machine, a cleaner mopping). Small icon-sized thumbnails alone are
  not enough: at least one large hero image or scene, or a large picture per job card.
- **The user wants REAL photos of actual people doing the job, not cartoon/flat illustrations.**
  Use photos from `assets/photos/` (named by trade, e.g. `egg_packer.jpg`, `rider.jpg`). If no
  suitable photo is available, say so and ask for one (or for the environment's network policy to
  allow a licence-free stock site); illustrations are only a temporary fallback, flagged as such.
- All ad text must be large and high-contrast enough to read on a phone (body ≥ 17px, labels
  ≥ 14px on a 1080px canvas).
- Never reuse photos from other agencies' ads (they are content sources only).
- **Think before building every ad** (user, 2026-11-13: "Be very intelligent in creating ads"). Checklist:
  1. Copy: only facts the user gave; no "visa", no guarantees, no costs/shares/rates, no employer names,
     no invented documents or requirements (exception: user may ask to show a client, e.g. RECAFCO 2026-11-29 as "ہمارے کلائنٹ کے لیے بھرتی", NESMA 2026-12-17); when the user's facts conflict with a reference ad, use the
     user's facts and point out the difference.
  2. Hierarchy: country + job titles + salary readable in 2 seconds on a phone; then benefits, processing
     time, documents; contacts always complete (all 5 numbers; no email).
  3. Photos: real people doing the exact job, sharp, matching the audience (men-only where the user asks).
  4. Design: different from the last ads in the design log; no overlapping or wrapped text; check the
     render at phone size before sending.
  5. Apply standing rules from past feedback without being reminded, and keep the sheet in sync.
- **After every ad, write two short professional briefs** (user, 2026-11-17), ready to paste in WhatsApp:
  1. *Management brief* (user, CEO, managers only): full job details + rate, candidate payment schedule,
     partner/agency involved, host-country expense and partner payment schedule, each party's share / profit split.
  2. *Staff brief*: job details, requirements, rate and candidate payment schedule only — no partners,
     expenses, shares or profit.
  Briefs are internal: give them in chat only, never on the ad.
- **No RS Links name or logo on ads until further notice** (user, 2026-12-20). Do not use `logo_img(...)`,
  "RS Links", "RS Links Consultants" or our badge on any new ad. Keep the phone numbers (no email from 2026-12-22).
- **Never write the word "visa" on any ad** (user, 2026-11-13). Describe the package without it
  (e.g. "Work Permit + Embassy Appointment included", "Ticket + Protector included").
  Exception the user asked for (2026-11-13): on done-basis demands, "DONE BASIS – Pay After Visa" is allowed.
- **Vary the design every time** (user, 2026-10-15: "all ads seem to be in same design and theme").
  Before building, read the last 3–4 rows of `output/design-log.md` and pick a different palette,
  layout family and hero treatment (e.g. full-bleed photo poster, magazine collage, split columns,
  vacancy board, dark spotlight). Do not default to the white-header + green-hero + tile-row layout.

## Contact details on every ad (RS Links)

- WhatsApp / phone numbers, in this order: **+92 317 0363690**, **+92 371 9051589**, **+92 341 5087051**,
  **+92 311 9435591**, **+92 313 9873964** (the third added 2026-10-15, the fourth 2026-10-20, the fifth 2026-11-16).
  **+92 348 5158069 removed from all ads from 2026-12-22** (user). Use `common.PHONES` (5 numbers).
- ~~Email: hr@rslinksconsultants.com~~ **No email on ads from 2026-12-22** (user: "Remove emails also").
