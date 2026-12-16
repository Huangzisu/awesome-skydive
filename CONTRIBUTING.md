# Contributing to Awesome Skydive

[简体中文](CONTRIBUTING.zh-CN.md) · [Share a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml) · [Report a correction](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=correction.yml)

**A link and a few sentences are enough.** Use the issue form in English or Chinese. Include the goal, the software and what actually happened. A failed attempt or a human correction can make a great example. You can also pick a [job family](OCCUPATIONS.md#gaps) or [industry](INDUSTRIES.md#gaps) that needs examples.

## Choose a source

- Start with an attributable, public first-person account, a recording or a report of an observed demo. Give the original URL and credit. Identify official events, promotional ties, sped-up footage, simulations and human help.
- Summarize in your own words. Distinguish the author's claim from what a viewer can verify. Give a timestamp or paragraph where possible. A shopping cart does not establish payment.
- Search by source ID **and** task. A repost, translation or highlight of the same action belongs with its original. Distinct goals within one recording can share a source. A follow-up can clarify the result without adding a case.
- Leave out hypothetical uses, unsourced claims, personal data, private screenshots, credentials and copies of third-party media. For removal requests, provide just the case ID.

## Open a one-file PR

This path keeps concurrent contributions independent. Python 3.9+ with the standard library is enough. Run from the repository root. The tools work offline.

```sh
python3 tools/submit.py find 'https://youtu.be/YLgachxBf2Q?t=350'
python3 tools/submit.py find 'Excalidraw'
python3 tools/submit.py new your-short-slug
```

Fill in just `submissions/your-short-slug.json`. The URL above is already indexed. Lookup includes alternate video links, supporting sources and the same session. It prints the recording ID after ▶. Use that ID in `video.of`.

**A real example of the boundary.** [SD-248](data/CASES-0001-0250.md#sd-248) changes a CES shortlist. [SD-611](data/CASES-0501-0750.md#sd-611) compares neighborhoods in the same recording. A new hotel search can have a separate goal. A translated repost of the event selection stays with SD-248. [Find a gap or check a profession and app](data/onet/README.md#browse).

| Field | What to enter |
|---|---|
| `category` and `topic` | One pair from the [activity guide](data/TOPICS.md). Pick the user's main goal. |
| `apps` | Display names separated by ` + `. For example, `Chrome + Excalidraw`. |
| `status` | `reported` if the author reports the immediate goal was reached, `partial` for mixed progress, `blocked` for failure, `unknown` if the result is unclear. |
| `en` and `zh` | Each has a short `title` and a concrete `summary`. An issue is fine for a single language. |
| `source` | `platform`, `credit`, `date` in YYYY-MM-DD, and a direct HTTPS `url`. Use `@handle` for X. An optional `session` groups different links to the same run. |
| `environment` | Required only for `robotics`. Use `hardware` or `simulation`. Note any scripted subroutines, demonstrations or human corrections. |
| `work` | Optional. See [job and industry evidence](data/onet/README.md). For a patient-side booking, use `{"industry":"62","side":"customer"}`. If unsure, leave this out. |
| `video` | Optional except for YouTube and Bilibili. See below. |
| `distinct` | For an existing source, name the nearest case and explain the different goal in the PR file. The existing SD-611 example would cite SD-248 and describe the separate neighborhood comparison. |

```sh
python3 tools/submit.py check
git add submissions/your-short-slug.json
git commit -m "data(services): document the ticket selection and the manual handoff"
```

Use a subject describing your own change. In the PR, give the original source, key moment and any limits. **Leave out case IDs, edited indexes and generated pages for this path.** Preview numbers may change. A maintainer assigns stable IDs after reviewing the evidence.

## Record a video

| Source | Example `video` object in a submission |
|---|---|
| New YouTube recording, creator's chapter | `{"seconds":461,"start":306}` |
| New YouTube recording, cue located in the footage | `{"seconds":461,"start":306,"timing":"observed"}` |
| Existing example, SD-611 shares SD-248’s recording | `{"of":"SD-248","start":361}` |
| X post, second attachment | `{"seconds":40,"attachment":2}` |
| Original recording hosted within an article | `{"seconds":198,"embedded":true}` |

Use the full duration in whole seconds. Start is the cue in seconds, zero when no reliable point is available. Link the canonical YouTube watch page without a timestamp. For Bilibili use the BV URL and keep `?p=2` for part two, with that part’s duration. Verify X has a video. A still image or finished artifact alone does not establish how it was made. If a clip is hosted separately, send both links and credits in the PR.

## Write a useful commit

Use a short subject that names the task or correction. In the body, give the source, a cue or paragraph, the outcome and the closest existing task. Keep proposals and renderer changes in separate commits when possible.

| Change | Example from the catalog |
|---|---|
| Add a task | `data(robotics): document a mid-motion target change in MuJoCo` |
| Correct evidence | `fix(SD-080): credit the player who recorded the campaign` |
| Improve an index | `feat(occupations): filter demonstrations by job and software` |

## Review and maintain

1. Check the original, the task and the closest existing records. A maintainer can apply a reviewed file with `python3 tools/submit.py accept your-short-slug`. It validates first, allocates the next ID, joins chapters, renders the pages and removes the consumed proposal. It does not commit, push or merge. If proposals depend on each other, accept the original recording first.
2. For corrections, update the record in [cases.jsonl](data/cases.jsonl) in place. Keep IDs stable. Add one entry per recording in [videos.json](data/videos.json), keyed by its first case. See SD-081 for chapters, SD-015 for an article with separate video credit, and SD-231 for multiple attachments. Use original public preview URLs for covers. Put follow-ups and transcript links in [references.json](data/references.json). They add no case or video. Mark estimated transcript cues with `"timing":"transcript"` in the recording entry and link the transcript against the primary case ID.
3. [Apps](APPS.md) use exact display names. Update `sections` and `aliases` in [apps.json](data/apps.json) for new directory entries. Unlisted tools appear under Other interfaces. The [reading list](data/reading.json) accepts `field`, `analysis` and `practice`. The first item per section is featured. A tutorial by itself adds no case.
4. Regenerate after canonical edits. Review all changes, including both languages and any new `data/CASES-*.md` files. Case notes are generated in stable ranges of 250 IDs.

```sh
python3 tools/render.py
python3 tools/render.py --check
python3 tools/submit.py check
python3 -m unittest discover -s tests -v
git diff --check
```

CI checks data, links inside the repository and generated output. Checking whether external evidence still supports the summary is a human review step.
