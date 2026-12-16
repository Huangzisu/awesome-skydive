# Contributing to Awesome Skydive

[简体中文](CONTRIBUTING.zh-CN.md) · **[Submit via PR](https://wanli-lee.github.io/awesome-skydive/?lang=en&submit=pr)** · [Compare branches](https://github.com/Wanli-Lee/awesome-skydive/compare) · [Report a correction](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=correction.yml)

**One case, one file, one pull request.** The [web form](https://wanli-lee.github.io/awesome-skydive/?lang=en&submit=pr) prepares a proposal in your browser. You can also use the command line below.

1. Paste the public link. Check related tasks, pick the app and describe what happened in English and Chinese. Failures and human corrections are welcome.
2. Choose **Prepare PR file**. Copy the JSON and open the GitHub editor. Check the file path matches `submissions/<name>.json`, then paste the content.
3. Fork if prompted, commit on a new branch, then choose **Create pull request** against `Wanli-Lee/awesome-skydive` → `main`. A maintainer reviews the evidence and assigns the ID.

Only have a link or notes in one language? [Share a lead by Issue](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml).

Before submitting, [search all cases](https://wanli-lee.github.io/awesome-skydive/?lang=en&view=cases) for the video ID or creator, then check the [app directory](https://wanli-lee.github.io/awesome-skydive/?lang=en&view=cases&pick=apps). The Videos tab groups matching tasks under each recording. The Cases tab includes written accounts. To correct an entry, open **Case notes** and use the correction link at the bottom.

## Choose a source

- Start with an attributable, public first-person account, a recording or a report of an observed demo. Give the original URL and credit. Identify official events, promotional ties, sped-up footage, simulations and human help.
- Summarize in your own words. Distinguish the author's claim from what a viewer can verify. Give a timestamp or paragraph where possible. A shopping cart does not establish payment.
- For workplace tasks, say who used the software and whether the source shows a live job, a demo or a training project. A buyer [tracking a parcel](data/CASES-0751-1000.md#sd-857) tells us about the buyer’s experience. A [blank quotation template](data/CASES-0751-1000.md#sd-854) still needs prices and a recipient.
- Search by source ID **and** task. A repost, translation or highlight of the same action belongs with its original. Distinct goals within one recording can share a source. A follow-up can clarify the result without adding a case.
- Leave out hypothetical uses, unsourced claims, personal data, private screenshots, credentials and copies of third-party media. For removal requests, provide just the case ID.

## Which library fits?

Submit the task once. Tell us how to repeat the operation, what happened, and which steps the source actually shows. Include failures, human interventions and changes of mind. Location is optional. Do not infer it from language or the author’s profile.

| Library | What belongs here |
| --- | --- |
| [Public demos](https://wanli-lee.github.io/awesome-skydive/?lang=en&track=demo) | A concrete attempt with a public source. Practice environments, fictional clients and sample data are welcome. **Demo** links to an indexed recording. **Reported** covers accounts with no indexed video, such as a post, screenshots or podcast. |
| [Real-world work](FIELDWORK.md) | A practitioner handling their own work with a specific outcome. Describe the role, live task and stopping point. A blocked attempt or a human takeover counts. A demo in workplace software alone does not qualify. |

The source and outcome are separate. A public result can confirm a job listing exists, while the use of voice commands may rely on the author’s account. A video can show a filled form without establishing submission. State any such limits. Describe the workflow without including private records, credentials or customer details.

Keep the existing one-file submission process. After assigning an ID, maintainers record reviews in [tracks.json](data/tracks.json). Use `sample` for explicit test data or a practice setup, `hold` for evidence gaps, or `field` for a reviewed work task with bilingual `role` and `scope` pairs and a `basis` of `account`, `recording` or `output`. Each ID goes in at most one list. Other cases with known outcomes enter public demos. Unavailable sources and unknown outcomes stay in the archive automatically. Changing a review preserves the case ID. The work picks collection is a mix of both libraries.

If a separate public byline or professional profile confirms the role, maintainers can link it in `role_url`. Keep the original task source and describe exactly how far the work got. A profile alone cannot establish a customer, an outcome or a work location.

## Choose a category

Describe the user's goal in one sentence. Choose a `category` and a matching `topic` from the [task guide](data/TOPICS.md). Two tasks in the same app can belong in different sections.

- [Planning a route on a map](data/CASES-0251-0500.md#sd-303) belongs in `travel/routes`. [Comparing real estate agencies on a map](data/CASES-0001-0250.md#sd-242) goes in `property/listings`.
- [Interrupting an edit to test handoff](data/CASES-0001-0250.md#sd-148) goes in `multitasking/resume`. [Removing the first clip to check the timeline](data/CASES-0251-0500.md#sd-344) goes in `media/editing`.

If a task doesn't fit, describe it in an issue. A maintainer can add a category once there is a real example.

## Prepare the PR locally

This path keeps concurrent contributions independent. Python 3.9+ with the standard library is enough. Run from the repository root. The tools work offline.

```sh
python3 tools/submit.py find 'https://youtu.be/YLgachxBf2Q?t=350'
python3 tools/submit.py topics travel
python3 tools/submit.py find --category travel --app 'Google Maps' --video
python3 tools/submit.py new your-short-slug
```

Fill in just `submissions/your-short-slug.json`. The URL above is already indexed. Lookup includes alternate video links, supporting sources and the same session. It prints the recording ID after ▶. Use that ID in `video.of`.

**A real example of the boundary.** [SD-248](data/CASES-0001-0250.md#sd-248) changes a CES shortlist. [SD-611](data/CASES-0501-0750.md#sd-611) compares neighborhoods in the same recording. A new hotel search can have a separate goal. A translated repost of the event selection stays with SD-248.

Run `topics` to see every category and topic. Search with `find` by URL, ID or text in either language. Combine `--topic`, `--status` and `--video` to narrow results. Use `--app` for exact names and known aliases, or `--jsonl` to return only matching records. Check the source without filters first to catch related tasks in other categories.

| Field | What to enter |
|---|---|
| `category` and `topic` | One pair from the [activity guide](data/TOPICS.md). Pick the user's main goal. |
| `apps` | Display names separated by ` + `. For example, `Chrome + Excalidraw`. |
| `status` | `reported` if the author reports the immediate goal was reached, `partial` for mixed progress, `blocked` for failure, `unknown` if the result is unclear. |
| `en` and `zh` | Each has a short `title` and a concrete `summary`. An issue is fine for a single language. |
| `source` | `platform`, `credit`, `date` in YYYY-MM-DD, and a direct HTTPS `url`. Use `@handle` for X. An optional `session` groups different links to the same run. |
| `environment` | Required only for `robotics`. Use `hardware` or `simulation`. Note any scripted subroutines, demonstrations or human corrections. |
| `video` | Optional except for YouTube and Bilibili. See below. |
| `distinct` | For an existing source, name the nearest case and explain the different goal in the PR file. The existing SD-611 example would cite SD-248 and describe the separate neighborhood comparison. |

```sh
python3 tools/submit.py check
git add submissions/your-short-slug.json
git commit -m "data(services): document the ticket selection and the manual handoff"
```

Push your branch to your fork and [open a PR](https://github.com/Wanli-Lee/awesome-skydive/compare). In the PR, give the original source, key moment and any limits. **Leave out case IDs, edited indexes and generated pages for this path.** Preview numbers may change. A maintainer assigns stable IDs after reviewing the evidence.

## Record a video

Pick one format for the `video` field.

- **YouTube chapter provided by the creator**　`{"seconds":461,"start":306}`
- **Cue verified in the footage**　Add `"timing":"observed"` to the object above.
- **A new task in the same recording**　SD-611 shares SD-248’s recording with `{"of":"SD-248","start":361}`.
- **Second clip in an X post**　`{"seconds":40,"attachment":2}`
- **Article with an embedded recording**　`{"seconds":198,"embedded":true}`

Use the full duration in whole seconds. Start is the cue in seconds, zero when no reliable point is available. Link the canonical YouTube watch page without a timestamp. For Bilibili use the BV URL and keep `?p=2` for part two, with that part’s duration. Verify X has a video. A still image or finished artifact alone does not establish how it was made. If a clip is hosted separately, send both links and credits in the PR.

## Write a useful commit

Use a short subject that names the task or correction. In the body, give the source, a cue or paragraph, the outcome and the closest existing task. Keep proposals and renderer changes in separate commits when possible.

| Change | Example from the catalog |
|---|---|
| Add a task | `data(robotics): document a mid-motion target change in MuJoCo` |
| Correct evidence | `fix(SD-080): credit the player who recorded the campaign` |
| Improve an index | `feat(catalog): browse demos by app and topic` |

## Review and maintain

1. Check the original, the task and the closest existing records. A maintainer can apply a reviewed file with `python3 tools/submit.py accept your-short-slug`. It validates first, allocates the next ID, joins chapters, renders the pages and removes the consumed proposal. It does not commit, push or merge. If proposals depend on each other, accept the original recording first.
2. For corrections, update the record in [cases.jsonl](data/cases.jsonl) in place. Keep IDs stable. Add one entry per recording in [videos.json](data/videos.json), keyed by its first case. See SD-081 for chapters, SD-015 for an article with separate video credit, and SD-231 for multiple attachments. Use original public preview URLs for covers. Put follow-ups and transcript links in [references.json](data/references.json). They add no case or video. Mark estimated transcript cues with `"timing":"transcript"` in the recording entry and link the transcript against the primary case ID.
3. [Apps](APPS.md) use exact display names. Update `sections` and `aliases` in [apps.json](data/apps.json) for new directory entries. Unlisted tools appear under Other interfaces. The [reading list](data/reading.json) accepts `field`, `analysis` and `practice`. The first item per section is featured. A tutorial by itself adds no case.
4. [topics.json](data/topics.json) holds category names, topics and selection advice. [navigation.json](data/navigation.json) sets the section order and featured case IDs. Place each new category in one section, preserve existing links and include a real example for every topic. The case and video directories count tasks and original recordings separately.
5. Regenerate after canonical edits. Review all changes, including both languages and any new `data/CASES-*.md` files. Case notes are generated in stable ranges of 250 IDs.

```sh
python3 tools/render.py
python3 tools/render.py --check
python3 tools/submit.py check
python3 -m unittest discover -s tests -v
git diff --check
```

CI checks data, links inside the repository and generated output. Checking whether external evidence still supports the summary is a human review step.

If the original is confirmed gone, keep its ID, credit and URL. Record the check date in `source.unavailable` as `YYYY-MM-DD` and remove the unavailable recording from the video index. Check any shared chapters, featured selections and references. A login prompt, a CAPTCHA or a transient network error does not establish removal.

## Maintain the demo browser

Run `python3 tools/build_site.py` and open `_site/index.html` locally. The page reads from the same catalog as the Markdown indexes. Edit [spotlights](site/spotlights.json) for the opening carousel and [site](site/) for layout or behavior. Leave `_site/` untracked.

Check the thumbnail against the **specific task**. A creator’s cover can show a different chapter. In that case, maintainers can add a bilingual [clip guide](site/guides.json) with two or three moments from the original recording. Use whole seconds from the beginning of the video, in order and within the task’s chapter. Keep the original poster URL. Check the full frame on mobile and desktop, distinguish runtime from start time, and flag any edits, speed changes or outcomes known only from the creator’s account.

For browser changes, run the following after building. The tests use Node.js 20+ and an installed Chrome. They block external requests and check both desktop and mobile layouts.

```sh
npm --prefix tests ci --ignore-scripts
npm --prefix tests test
```

Pull requests run checks only. A file in `submissions/` stays out of the public catalog until a maintainer runs `accept` and commits the generated pages. Each successful push to `main` in the upstream repository publishes the tested page to GitHub Pages. Posters and full recordings stay on their original hosts.
