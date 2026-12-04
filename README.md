# EFI Scientific Committee Journal Club

[Open the website](https://espierin.github.io/SC_lit/) · [Published year archive](https://espierin.github.io/SC_lit/history.html)

The year archive is public. Working pages require an activated member account; administration additionally requires administrator access. Protected page bodies, workflow downloads, account management, review history and publication credentials are served by the authenticated backend, outside this repository.

The existing cloud literature task writes weekly source editions to data/editions.json. This source file remains public to preserve that workflow. Making it private requires migrating the cloud-to-backend delivery path first. The public banner is retained for LinkedIn/Buffer delivery.

No credentials, account allowlist or activation links belong in this repository. Removing a current file does not erase older Git commits.

Weekly preparation starts Friday 04:00 Central European local time, targeting shortlist readiness by 07:00. Weekly publication is enabled for the following Tuesday at 06:00 Europe/Amsterdam (CET in winter, CEST in summer), after complete reviewer approval. A later completed review is submitted immediately. Newsletter automation remains disabled.

The announcement has independent administrator date/time controls and includes the existing banner. Its authorized launch time is Wednesday 28 October 2026 at 06:00 CET. Check its saved scheduling status and Buffer for confirmation.

The unpublished 23 October draft was withdrawn. Preserve retiredDraftIds and nextInternalId; never reuse retired internal ID 1. Fresh preparation starts Friday 30 October 2026. The first published edition will be number 1, intended for Tuesday 3 November after review. Read /numbering and verified published history before assigning a number. Drafts, announcements, skipped weeks and calendar time consume no edition numbers. While paused, drafts retain publicationNumber:null and omit the Edition line.

All activated members can inspect the shortlist. Weekly article decisions require the duty reviewer, Eric or Pietro. General administration and the restricted newsletter pilot have separate server-enforced permissions.

EFI and reviewers provide neutral information without clinical, medical or scientific advice or endorsement. Post bodies contain article DOI links only and #Scientific #Committee, stay below 3,000 UTF-16 code units and avoid em/en dashes. Attribution uses the verified saved reviewer name. Clickable mentions require a separately resolved and verified Buffer profile identifier; a typed @name or profile URL is insufficient.

Saving research timing on the website does not update the ChatGPT cloud trigger. Apply and verify that schedule separately. The help page and private backend OPERATIONS.md document the current workflow. Older screenshots and exported files are historical records, not current instructions.


## Reviewer evidence metadata

Each selected item may include an `evidence` object alongside `id`, `text` and `doi`: `firstOnline` (verified YYYY-MM-DD or null), `fullTextStatus` (`read`, `partial`, `abstract_only`, `unavailable`, `not_recorded`), `finding`, `limitation`, `selectionReason`, `checkedAt` and `sources` (`[{url,label}]`). Keep unknown fields null; never infer full-text review from metadata. Evidence cards do not enter LinkedIn text or TXT and do not change selection criteria. Existing editions without evidence are explicitly labelled Not recorded.

Administration displays desired next times and a dated scheduler verification, never claims a live scheduler connection. A separate daily 06:15 Amsterdam delivery observer in `.github/workflows/delivery-check.yml` reads Buffer status only from a GitHub-hosted runner. New issue fingerprints fail the run for GitHub notifications; repeated fingerprints stay in the summary without a repeated failure. Notification delivery follows the account's GitHub Actions preferences. The initial ChatGPT cloud monitor could not resolve the endpoint and has been paused. It cannot publish, retry or reschedule. Confirmed sent posts gain a validated LinkedIn link in the archive. The newsletter remains off; search and posting times are unchanged.


## Reviewer desk layout

The process strip and current duty summary lead into the review selection. Filters and next-pending navigation only affect the view. First-online date and source access are always visible; findings, limitations and sources expand separately. Saving status and Buffer scheduling/delivery are distinct. Manual copying, downloads and opening LinkedIn are collapsed with duplicate-post guidance. An empty desk asks for no decision; read-only accounts have disabled editing and recovery controls. Administration settings, accounts and the disabled newsletter remain separate collapsible sections. Search, posting, eligibility and server authorization are unchanged.


## Automatic search handoff

The ChatGPT search remains at Friday 01:00 Amsterdam time. The separate reviewer-handoff workflow starts at 01:15, waits for a complete current-Friday edition and its matching draft TXT, and prepares pending central reviews exactly once. Source-data and draft pushes also trigger it, so later search completion resumes automatically. Concurrent triggers share one queue and the backend keeps a permanent per-Friday completion record. Existing reviewer decisions are never overwritten; no Buffer or newsletter actions occur. Fresh editions and Friday email eligibility wait for confirmed handoff. A waiting run times out after 5.5 hours with a visible failure; later data/TXT pushes can still complete the handoff.

## Required format for future weekly editions

Apply this editorial format to every new weekly edition from 25 November 2026 onward. Preserve the existing search, selection criteria, schedule, numbering, human approval, Buffer publication and disabled newsletter.

Write for EFI scientists at all career stages, HLA diagnostic laboratory scientists and laboratory directors. Explain relevance concretely and accessibly. Distinguish research relevance from established diagnostic use. Phrase limitations constructively and proportionately without weakening the scientific meaning or implying clinical advice.

Use the existing topic heading, followed by the citation and first-online date in exactly this order. Do not replace the heading with an invented numbered article title.

TOPIC HEADING
FirstAuthor et al. - Full original article title. Journal, year;volume:article-or-pages..
Online: DD Mon YYYY.

KEY FINDING
One concise statement describing the study and principal result.

WHY IT MATTERS
One concise statement of relevance for the broad EFI audience, including HLA laboratory interpretation where supported.

KEY CONSIDERATION
One concise, mildly worded but scientifically accurate consideration explaining the main interpretative limitation. Preserve uncertainty and evidence boundaries.

https://doi.org/ARTICLE_DOI

Separate articles with a line containing exactly eleven ordinary hyphens:
-----------

Before the house-journal item, retain "From our Journal HLA Immune Response Genetics:".

At composition time, look up the most recent available Journal Impact Factor, using Clarivate Journal Citation Reports or the official journal/publisher website. Record the JIF year, actual source URL and access date in the article evidence metadata. Never invent, extrapolate or substitute CiteScore, a five-year impact factor, or the article publication year. If the current JIF cannot be reliably verified, report Not verified and the reason in Evidence and sources only. Do not place these source URLs in the LinkedIn post, which remains DOI-links-only. Impact factor is contextual journal information and never a selection criterion or an article quality score.

Retain the edition header, reviewer attribution and existing EFI hashtags. Ensure the full assembled post, including headings, citations, separators, attribution and hashtags, stays below 3,000 UTF-16 code units. Condense wording while preserving factual nuance. Use no em dashes, en dashes or other long dash punctuation. Provide optional table/figure reading pointers only when full text was actually checked and space permits. Never imply full-text access from an abstract.

### Display formatting update, 25 November 2026

These display rules supersede the eleven-hyphen separator and uppercase paragraph headings above.
- Put edition number and publication date on one line, for example "Edition 4 - 24 November 2026".
- Start each article with a bullet followed by the category in uppercase Unicode bold, for example "• 𝐇𝐒𝐂𝐓 𝐀𝐍𝐃 𝐈𝐌𝐌𝐔𝐍𝐄 𝐄𝐒𝐂𝐀𝐏𝐄".
- Render paragraph headings in bold sentence case: "Key finding", "Why it matters", "Key consideration". For LinkedIn use Unicode bold characters so the formatting survives publication, rather than literal Markdown asterisks.
- Separate articles with the requested continuous graphical rule "────────────────". This is an explicitly requested visual separator. Do not use long dashes as sentence punctuation.
- Keep the citation and online date directly below the category. Journal impact factors belong only in Evidence and sources, never in public post text.

## Editorial preparation update, 4 December 2026

EDITORIAL UPDATE FOR THE NEXT PREPARATION ROUND, effective 4 December 2026. These rules override conflicting impact-factor display and summary instructions only. Preserve every other scientific selection rule, live schedule, human approval requirement, publication pause, numbering rule, Buffer handoff and disabled newsletter setting. Read the current remote README.md in espierin/SC_lit before preparing each round.

1. Journal Impact Factor belongs only in the reviewer's Evidence and sources, never in the public post, article heading, reference, TXT export or Buffer text. Keep the agreed category, citation, online-date, sentence-case bold Key finding / Why it matters / Key consideration and article separators otherwise unchanged. Record the verified JIF value, metric year, primary source URL and verification date. Retain its existing contextual/tiebreaker role only; it is not evidence of article quality or a new selection criterion.
2. Resolve a journal by canonical title, publisher and print/electronic ISSN, not a literal title match alone. Normalize whitespace, punctuation and hyphen variants; check title aliases and exact journal identity against publisher/ISSN metadata. In particular treat Molecular Therapy - Nucleic Acids and punctuation variants as candidate aliases for the same journal only after identity verification. Verify the latest available Journal Impact Factor from the publisher or Clarivate JCR, including the metric year; do not substitute CiteScore, a guessed value or the reviewer's unverified 6.5. If lookup fails or access is blocked, mark Not verified and state the reason for the reviewer; do not call this IF=n.a. or imply that the journal has no JIF. Use No JIF assigned only with explicit supporting evidence.
3. For each selected article explicitly ask: What does this study add to established knowledge? Verify the specific new contribution against the accessible primary full text/results/figures and relevant prior context; distinguish authors' novelty claims from what the data support. Put the main new contribution in Key finding, explain relevance to EFI scientists, HLA laboratory analysts and laboratory directors in Why it matters, and keep Key consideration proportionate and mildly worded without weakening material caveats. Store the source location (section, figure/table or page), primary URLs and access limitations in Evidence and sources. When evidence is insufficient, expose a Reviewer check required note describing exactly what needs checking, rather than inventing novelty or claiming full-text review.
Use the existing supported item.evidence schema: firstOnline, fullTextStatus, finding, limitation, selectionReason, checkedAt and sources [{url,label}]. Put the explicit novelty comparison and source locations in selectionReason, the verified contribution in finding, and any Reviewer check required / Journal metric: Not verified explanation in selectionReason. Add the verified JIF primary URL to sources with a descriptive label containing journal title, JIF value, metric year and checked date. This stores metrics and novelty inside the existing evidence card without adding unsupported backend fields. Never include these internal notes in post text. Verify every new item has this evidence, its public text contains no impact-factor annotation, and its Key finding identifies the supported new contribution before saving the unapproved draft. Never approve on the reviewer's behalf or change an already reviewed edition.

