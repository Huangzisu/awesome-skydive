# 🪂 Awesome Skydive

**English** · [简体中文](README.zh-CN.md)　/　[Submit a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml)　/　[Get the data](data/cases.jsonl)

What happens when people put [OpenAI Skydive](https://openai.com/index/meet-skydive/) to work on their Macs?

**[33 videos](VIDEOS.md)** · **[80 cases](#browse-by-task)** · **10 categories** · [Where it broke](#blocked)

## Skydive in action

<table>
<tr>
<td width="33%" valign="bottom">
<a href="https://x.com/emmanuel_2m/status/2132738801915105691"><img src="https://pbs.twimg.com/amplify_video_thumb/2132738255384686592/img/DAYxz53zILh0NygO.jpg" alt="Rig a 3D scorpion" width="300"></a><br>
<a href="https://x.com/emmanuel_2m/status/2132738801915105691"><strong>▶ Rig a 3D scorpion</strong></a><br>
<sub>0:40 · X / emmanuel_2m</sub>
</td>
<td width="33%" valign="bottom">
<a href="https://x.com/coopernusbaum/status/2132695508145590569"><img src="https://pbs.twimg.com/amplify_video_thumb/2132693020596162560/img/jfn1vkxY49pqtKL1.jpg" alt="Hunt for bugs in a live app" width="300"></a><br>
<a href="https://x.com/coopernusbaum/status/2132695508145590569"><strong>▶ Hunt for bugs in a live app</strong></a><br>
<sub>0:19 · X / coopernusbaum</sub>
</td>
<td width="33%" valign="bottom">
<a href="https://x.com/shotaro_hara/status/2132676220924154015"><img src="https://pbs.twimg.com/amplify_video_thumb/2132675188391354368/img/cG_IrdN2SdcbZzQq.jpg" alt="Build an Excel dashboard" width="300"></a><br>
<a href="https://x.com/shotaro_hara/status/2132676220924154015"><strong>▶ Build an Excel dashboard</strong></a><br>
<sub>4:42 · X / shotaro_hara</sub>
</td>
</tr>
<tr>
<td width="33%" valign="bottom">
<a href="https://x.com/davenotik/status/2132613836007981367"><img src="https://pbs.twimg.com/amplify_video_thumb/2132613741933998080/img/Yn6QzvhLaZl7sWVl.jpg" alt="Start a track in Ableton" width="300"></a><br>
<a href="https://x.com/davenotik/status/2132613836007981367"><strong>▶ Start a track in Ableton</strong></a><br>
<sub>1:24 · X / davenotik</sub>
</td>
<td width="33%" valign="bottom">
<a href="https://x.com/ytaro_re/status/2132637634711421017"><img src="https://pbs.twimg.com/amplify_video_thumb/2132637483217334272/img/7kHdWcgMRc6ms0a6.jpg" alt="Turn research into a video" width="300"></a><br>
<a href="https://x.com/ytaro_re/status/2132637634711421017"><strong>▶ Turn research into a video</strong></a><br>
<sub>0:24 · X / ytaro_re</sub>
</td>
<td width="33%" valign="bottom">
<a href="https://x.com/EthanClinick/status/2132602105131311249"><img src="https://pbs.twimg.com/amplify_video_thumb/2132600454605656065/img/0sRxD8GnsP_QQWFI.jpg" alt="A 7-second Minecraft fail" width="300"></a><br>
<a href="https://x.com/EthanClinick/status/2132602105131311249"><strong>▶ A 7-second Minecraft fail</strong></a><br>
<sub>0:07 · X / EthanClinick</sub>
</td>
</tr>
</table>

**[Browse all 33 videos →](VIDEOS.md)** · Click a thumbnail to watch the original post on X.

## Browse by task

| Interaction and creation | Research and control |
|---|---|
| [Live monitoring](#live) · 5 | [Research and verification](#research) · 9 |
| [On-screen guidance](#guidance) · 5 | [Data analysis](#data) · 5 |
| [Design and diagrams](#design) · 10 | [Development and testing](#development) · 8 |
| [Audio and video](#media) · 8 | [Desktop workflows](#desktop) · 9 |
| [Office and communication](#office) · 11 | [Games and spatial control](#games) · 10 |

> Outcomes reflect what the source reported. A completed workflow may still produce errors. No case has been independently rerun for this list.

[Jump to all blocked cases](#blocked) · [How we select cases](#method)

<a name="blocked"></a>

## Where it broke

- [WeChat](https://x.com/xifandev/status/2132737110683828485) — The message did not go through and a sign-in prompt appeared. The cause is unknown.
- [macOS + Codex](https://x.com/mattshumer_/status/2132554507712434652) — An existing window was already open. Spotlight launched an older copy of the app instead.
- [Browser](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/) — A commenter requested private browsing and got an ordinary tab.
- [Minecraft](https://x.com/EthanClinick/status/2132602105131311249) — The agent dug down, fell into a cave and lost the character before finding the target.

<a name="live"></a>

## Live monitoring

| Case and source | What happened | Outcome |
|---|---|---|
| **[▶ 0:45 · Tag a speaker's filler words](https://x.com/altryne/status/2132623111292145728)**<br>Video calls | The first label landed on the wrong person. After a game and a conversation, the agent caught the original speaker saying “um” again. | Partial<br>X · altryne<br>SD-001 |
| **[▶ 0:38 · Point along with a narration](https://x.com/altryne/status/2132623139884654826)**<br>ElevenLabs + browser | As a synthetic voice explained a launch post, arrows followed the relevant parts of the page. | Reported done<br>X · altryne<br>SD-002 |
| **[▶ 0:35 · Answer a viewer aloud](https://x.com/altryne/status/2132623132573958642)**<br>Live chat + ElevenLabs | A viewer doubted the demo was working. The agent spotted the comment and answered it through a speech synthesizer. | Reported done<br>X · altryne<br>SD-003 |
| **[Check a live question against last quarter](https://x.com/jukan05/status/2132693832068386900)**<br>Earnings call + transcripts | During an Oracle call, the user asked whether the same question had come up on the previous call. | Reported done<br>X · jukan05<br>SD-004 |
| **[Handle a bystander's voice](https://x.com/NosuKeno123/status/2132740056876241232)**<br>Shared workspace | A colleague's session reacted to the author's voice. The post describes no subsequent message being sent. | Partial<br>X · NosuKeno123<br>SD-005 |

[Back to categories](#browse-by-task)

<a name="guidance"></a>

## On-screen guidance

| Case and source | What happened | Outcome |
|---|---|---|
| **[Show where to switch to dark mode](https://bluesnyaiper.com/chatgpt-skydive-guide/)**<br>System Settings | The agent circled the control, added an arrow and left the Mac in light mode. | Reported done<br>Blog · ぶるすな<br>SD-006 |
| **[Navigate a page in another language](https://x.com/miyayu_jp/status/2132724754104955261)**<br>Browser | A Japanese speaker used on-screen arrows to understand an English site's current state and where to go next. | Reported done<br>X · miyayu\_jp<br>SD-007 |
| **[▶ 0:49 · Learn how gradients work](https://x.com/helloitsaustin/status/2132560653336670636)**<br>Figma | The user requested a walkthrough. The post leaves open whether they could repeat the steps independently. | Unclear<br>X · helloitsaustin<br>SD-008 |
| **[Highlight what matters in a chart](https://x.com/jukan05/status/2132693832068386900)**<br>Research chart | The agent marked points of interest directly on a chart from an analyst report. | Reported done<br>X · jukan05<br>SD-009 |
| **[▶ 1:42 · Mark key price levels by voice](https://x.com/manan_0308/status/2132683311378247786)**<br>X + chart | The user had the agent annotate an NVIDIA chart embedded in a post. | Reported done<br>X · manan\_0308<br>SD-010 |

[Back to categories](#browse-by-task)

<a name="design"></a>

## Design and diagrams

| Case and source | What happened | Outcome |
|---|---|---|
| **[Change your mind mid-edit](https://x.com/mocchalera/status/2132645852724469818)**<br>Photoshop | The user asked to enlarge an object, redirected the edit to the one on the right, then requested an undo. | Reported done<br>X · mocchalera<br>SD-011 |
| **[▶ 16:38 · Revise slides while they are being built](https://x.com/nicekate8888/status/2132674477700071797)**<br>Keynote + ChatGPT | The user rejected a dark theme, requested another revision and had a generated image inserted into the deck. | Reported done<br>X · nicekate8888<br>SD-012 |
| **[Design a pantry drawer](https://x.com/phorne96/status/2132700324087603483)**<br>FreeCAD | From measurements, the user got a model, a wood cut list and a hardware list. Physical fit remains unverified. | Reported done<br>X · phorne96<br>SD-013 |
| **[Sketch a system architecture](https://news.ycombinator.com/item?id=50900431)**<br>tldraw | A spoken description of services and trust boundaries became a diagram over several rounds of edits. | Reported done<br>Hacker News · discordance<br>SD-014 |
| **[Tidy a crowded diagram](https://note.com/masa_wunder/n/n178768645602)**<br>Excalidraw | The layout and annotations improved. Adding an extra diagram from the official source failed. | Partial<br>note · まさお<br>SD-015 |
| **[Draw a NAND2 layout](https://x.com/Dr_happymouse/status/2132723675443171469)**<br>KLayout | The author reported creating the layout and provided no results from design-rule or connectivity checks. | Reported done<br>X · Dr\_happymouse<br>SD-016 |
| **[▶ 0:40 · Rig a mechanical scorpion](https://x.com/emmanuel_2m/status/2132738801915105691)**<br>3D editor | The creator reported a fully rigged model made by voice. The post doesn't name the editor. | Reported done<br>X · emmanuel\_2m<br>SD-017 |
| **[▶ 4:23 · Take a photo through a publishing workflow](https://x.com/kajikent/status/2132665504099876877)**<br>Lightroom + Figma + note | One demonstration covered retouching, design edits and uploading to note. | Reported done<br>X · kajikent<br>SD-018 |
| **[▶ 0:30 · Rework the expression in a portrait](https://x.com/pathikghugare/status/2132732674460815730)**<br>Drawing app | The user noticed the agent pause and redraw the smile. The post focuses on the process. | Unclear<br>X · pathikghugare<br>SD-019 |
| **[Share a cropped scoreboard](https://x.com/dnk115wtk/status/2132735128762036677)**<br>Photoshop + AirDrop | The user reported cropping a game screenshot, saving it and sending it to their iPhone. | Reported done<br>X · dnk115wtk<br>SD-020 |

[Back to categories](#browse-by-task)

<a name="media"></a>

## Audio and video

| Case and source | What happened | Outcome |
|---|---|---|
| **[▶ 0:53 · Cut B-roll into an existing project](https://x.com/Ishansharma7390/status/2132717848091132293)**<br>Final Cut Pro | The agent picked clips from Downloads, imported them, made cuts and exported a video. | Reported done<br>X · Ishansharma7390<br>SD-021 |
| **[▶ 3:19 · Turn a phone recording into a tutorial](https://x.com/jkubicki/status/2132604862269378727)**<br>iPhone + iMovie | The author filmed the screen with a phone, then had the agent add screenshots and text overlays in iMovie. | Reported done<br>X · jkubicki<br>SD-022 |
| **[▶ 2:20 · Prepare a video upload](https://x.com/danielvoTech/status/2132723418479067563)**<br>YouTube Studio | The creator tried uploading and setting the title, description and thumbnail. Publication status is unclear. | Unclear<br>X · danielvoTech<br>SD-023 |
| **[▶ 3:11 · Edit a screen recording by voice](https://x.com/KCG3D/status/2132619506459787302)**<br>Screen Studio + Premiere Pro | The creator reported editing the full video by voice across two apps and noted some imperfections. | Reported done<br>X · KCG3D<br>SD-024 |
| **[▶ 4:59 · Edit an existing video](https://x.com/HarrisonPainter/status/2132648032617320547)**<br>DaVinci Resolve | The creator reported editing a personal video with a few voice instructions. The exact cuts are unspecified. | Reported done<br>X · HarrisonPainter<br>SD-025 |
| **[▶ 1:24 · Start a music track](https://x.com/davenotik/status/2132613836007981367)**<br>Ableton Live | The agent opened Live and began working on a track. The post stops there. | Partial<br>X · davenotik<br>SD-026 |
| **[▶ 0:35 · Change tempo mid-song](https://x.com/altryne/status/2132623118292443409)**<br>Virtual piano | The user requested a faster tempo during playback. The post gives no before-and-after measurement. | Unclear<br>X · altryne<br>SD-027 |
| **[▶ 0:24 · Turn a comparison into a video](https://x.com/ytaro_re/status/2132637634711421017)**<br>Browser + Premiere Pro + X | The author compared heights from several sites, edited the research process into a video and posted about it. | Reported done<br>X · ytaro\_re<br>SD-028 |

[Back to categories](#browse-by-task)

<a name="office"></a>

## Office and communication

| Case and source | What happened | Outcome |
|---|---|---|
| **[▶ 0:48 · Turn minutes into follow-up work](https://x.com/shota7180/status/2132650935478628674)**<br>Word + Gmail + Google Calendar | The agent pulled decisions and deadlines from the minutes, drafted an email and added the next meeting to the calendar. | Reported done<br>X · shota7180<br>SD-029 |
| **[Plan the workday](https://x.com/razvanilin/status/2132725862923461010)**<br>Email + calendar | The agent read two days of messages and checked the calendar. The author found it hard to keep working while it occupied the screen. | Reported done<br>X · razvanilin<br>SD-030 |
| **[Recover missed commitments](https://www.reddit.com/r/OpenAI/comments/1yl6idp/people_who_have_used_skydive_what_have_you_used/)**<br>Email + chat + reminders | A commenter reported filling the next month's calendar and reminders from messages. Coverage wasn't independently checked. | Reported done<br>Reddit · comment · reminders<br>SD-031 |
| **[Collect and forward receipts](https://www.reddit.com/r/OpenAI/comments/1ykvcc8/meet_skydive_use_your_computer_at_the_speed_of/)**<br>Personal + work email | A commenter had the agent locate receipts in a personal inbox and send them to a work address. | Reported done<br>Reddit · comment · receipts<br>SD-032 |
| **[Reply while sharing the mouse](https://x.com/lawery_rolin/status/2132739471351366059)**<br>Webmail | The user saw the reply get sent but found that the agent competed with them for control of the pointer. | Reported done<br>X · lawery\_rolin<br>SD-033 |
| **[Send a chat message](https://x.com/xifandev/status/2132737110683828485)**<br>WeChat | The message did not go through and a sign-in prompt appeared. The cause is unknown. | Blocked<br>X · xifandev<br>SD-034 |
| **[▶ 0:55 · Enter expenses](https://x.com/posi_posi8/status/2132684845482655897)**<br>Expense software | The user tried an expense workflow and commented on speed. The post doesn't say whether the claim was submitted. | Unclear<br>X · posi\_posi8<br>SD-035 |
| **[▶ 0:46 · Revise a trip booklet on the fly](https://x.com/Yuka_23_www/status/2132740468375253465)**<br>Travel itinerary | While the agent was making a Nagasaki itinerary, the user gave additional instructions and saw the changes appear. | Reported done<br>X · Yuka\_23\_www<br>SD-036 |
| **[Find an AI post and draft a reply](https://x.com/jngo_alt/status/2132719179467825610)**<br>X | The user had the agent scroll to a relevant post and draft an optimistic response. Sending was outside the reported task. | Reported done<br>X · jngo\_alt<br>SD-037 |
| **[Start a post in a specific community](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/)**<br>Chrome + Reddit | The author directed the agent to open Chrome, go to the desired subreddit and start a post. | Reported done<br>Reddit · Dacadey · post<br>SD-038 |
| **[Set up a planning session](https://x.com/sandersjacob/status/2132700885948178914)**<br>Email + Word + calendar | The user requested a blank document, an inbox and a January calendar view. Their account focuses on quota use. | Unclear<br>X · sandersjacob<br>SD-039 |

[Back to categories](#browse-by-task)

<a name="research"></a>

## Research and verification

| Case and source | What happened | Outcome |
|---|---|---|
| **[Trace a screenshot to its source](https://x.com/jukan05/status/2132693832068386900)**<br>Browser + screenshot | The user reported finding the original Chinese post from a screenshot with no attribution. | Reported done<br>X · jukan05<br>SD-040 |
| **[Explain a $3 charge](https://x.com/zhuangsmemo/status/2132687657113440597)**<br>GitHub Actions | The agent reportedly located the source of a small bill. The author didn't identify the workflow. | Reported done<br>X · zhuangsmemo<br>SD-041 |
| **[▶ 0:30 · Find four files in a trick task](https://x.com/xixi122098/status/2132656397666103351)**<br>File manager | The author set up a search where returning four files would count as failure. The post leaves the outcome open. | Unclear<br>X · xixi122098<br>SD-042 |
| **[Hand a document to a second reviewer](https://x.com/jkubicki/status/2132604862269378727)**<br>ChatGPT + Gemini | The agent found a document in chat history, displayed sources and sent the file to Gemini for review. Review quality is unknown. | Reported done<br>X · jkubicki<br>SD-043 |
| **[▶ 0:15 · Read a launch discussion before writing](https://x.com/dhruvprad/status/2132737772356243653)**<br>X | The agent searched for the announcement, read the conversation and began drafting a post. | Partial<br>X · dhruvprad<br>SD-044 |
| **[Check parking before an appointment](https://news.ycombinator.com/item?id=50898272)**<br>Messages + Google Maps | The agent found the appointment, asked before sharing its address with Maps and used Street View to inspect nearby streets. | Reported done<br>Hacker News · rzimmerman<br>SD-045 |
| **[Clarify what to compare](https://bluesnyaiper.com/chatgpt-skydive-guide/)**<br>Safari | The user wanted a comparison across providers. The agent returned a comparison between one provider's accounts. | Partial<br>Blog · ぶるすな<br>SD-046 |
| **[Find how subscription credits work](https://x.com/MSFMorahan/status/2132712850993131785)**<br>Google Cloud | The author worked out how to use a credit benefit. The post doesn't establish whether a credit reached the bill. | Reported done<br>X · MSFMorahan<br>SD-047 |
| **[▶ 0:59 · Find the third most recent upload](https://x.com/tyfarrago/status/2132698257834803685)**<br>YouTube | The user deliberately tested the ordinal “third” on their own channel. The post doesn't state which video was selected. | Unclear<br>X · tyfarrago<br>SD-048 |

[Back to categories](#browse-by-task)

<a name="data"></a>

## Data analysis

| Case and source | What happened | Outcome |
|---|---|---|
| **[▶ 4:42 · Build a dashboard from a voice request](https://x.com/shotaro_hara/status/2132676220924154015)**<br>Excel | The user reported that formulas and charts were created and that every total they spot-checked matched. | Reported done<br>X · shotaro\_hara<br>SD-049 |
| **[▶ 7:12 · Prepare a mock acquisition analysis](https://x.com/murphy_rj/status/2132701306456285299)**<br>Google Sheets + Slides | The agent built a discounted cash flow model and a presentation. The assumptions and valuation were not independently checked. | Reported done<br>X · murphy\_rj<br>SD-050 |
| **[▶ 0:31 · Use recent views to pick the next topic](https://x.com/Ishansharma7390/status/2132717594612474016)**<br>YouTube | The creator asked for several months of views and a recommendation. The post omits the final recommendation. | Unclear<br>X · Ishansharma7390<br>SD-051 |
| **[Count meetings across two months](https://news.ycombinator.com/item?id=50897696)**<br>Calendar | A commenter got counts for December and February in under a minute. Accuracy was not established. | Reported done<br>Hacker News · neom<br>SD-052 |
| **[Run a chained calculation](https://bluesnyaiper.com/chatgpt-skydive-guide/)**<br>Calculator | The author recorded the Calculator app displaying 15,000 for 10,000 × 0.01 × 150. | Reported done<br>Blog · ぶるすな<br>SD-053 |

[Back to categories](#browse-by-task)

<a name="development"></a>

## Development and testing

| Case and source | What happened | Outcome |
|---|---|---|
| **[▶ 0:19 · Find a bug from the UI alone](https://x.com/coopernusbaum/status/2132695508145590569)**<br>App under test + screen recording | The author requested a recording of a defect found through normal use. The post doesn't specify a reproducible defect. | Unclear<br>X · coopernusbaum<br>SD-054 |
| **[Use wrong turns as usability feedback](https://x.com/arhansinghal/status/2132736592934821994)**<br>App under test | A developer gave the agent only an end goal and watched where it struggled to find controls. | Reported done<br>X · arhansinghal<br>SD-055 |
| **[▶ 3:34 · Return a test report to the coding session](https://x.com/EnviousLabs/status/2132688899231437136)**<br>Claude Code + app under test | Claude Code supplied the task. Skydive operated the app and wrote findings back in the same conversation. | Reported done<br>X · EnviousLabs<br>SD-056 |
| **[▶ 0:52 · Playtest both sides of a strategy game](https://x.com/turtleand_world/status/2132714985482530882)**<br>Marchwire | The creator used the agent to try both factions and different strategies after development. No balance statistics were reported. | Reported done<br>X · turtleand\_world<br>SD-057 |
| **[Build and use a remote control](https://x.com/dakdevs/status/2132729796702687366)**<br>T3 Code + Apple TV | The author had a coding tool create a Mac controller, then reported operating the TV by voice. | Reported done<br>X · dakdevs<br>SD-058 |
| **[▶ 1:07 · Send a test prompt to a fresh session](https://x.com/shupeiman/status/2132704174001500580)**<br>Claude Code | The author opened a new session by voice and sent a Japanese test word. | Reported done<br>X · shupeiman<br>SD-059 |
| **[Write HTML and check its rendering](https://bluesnyaiper.com/chatgpt-skydive-guide/)**<br>TextEdit + Safari | The tester reported saving the file and opening it in Safari to view three short definitions. | Reported done<br>Blog · ぶるすな<br>SD-060 |
| **[Connect apps across two machines](https://github.com/openai/codex/issues/68084)**<br>macOS + Linux | After roughly 95 minutes, the user had backups and an offline prototype. Pairing and end-to-end verification remained unfinished. | Partial<br>GitHub · ardjo-s · #68084<br>SD-061 |

[Back to categories](#browse-by-task)

<a name="desktop"></a>

## Desktop workflows

| Case and source | What happened | Outcome |
|---|---|---|
| **[Return to the active Codex session](https://x.com/mattshumer_/status/2132554507712434652)**<br>macOS + Codex | An existing window was already open. Spotlight launched an older copy of the app instead. | Blocked<br>X · mattshumer\_<br>SD-062 |
| **[Work on a second display remotely](https://x.com/DiamondEyesFox/status/2132740048349225122)**<br>Moonlight + Sunshine + Linux | The author kept using the first display while the agent worked through a stream of an Arch Linux virtual display. | Reported done<br>X · DiamondEyesFox<br>SD-063 |
| **[Clean up open tabs](https://x.com/tarunyadav9761/status/2132713028328325297)**<br>Browser | The user saw the agent clicking through tabs but didn't specify which pages survived. | Unclear<br>X · tarunyadav9761<br>SD-064 |
| **[Open a private window](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/)**<br>Browser | A commenter requested private browsing and got an ordinary tab. | Blocked<br>Reddit · comment · incognito<br>SD-065 |
| **[Interrupt a batch of page opens](https://bluesnyaiper.com/chatgpt-skydive-guide/)**<br>Safari | The tester pressed Escape twice. A later screenshot showed the search results still on screen and the agent stopped. | Reported done<br>Blog · ぶるすな<br>SD-066 |
| **[Hand verification back to the user](https://x.com/indykish/status/2132698432318116236)**<br>Verification dialog | The author reported being asked to enter the verification code personally. | Reported done<br>X · indykish<br>SD-067 |
| **[Fill a form by voice](https://x.com/zhaohe48138815/status/2132735605599817802)**<br>Desktop forms | The user found launching apps and entering text smooth, and raised concerns about quota consumption. | Reported done<br>X · zhaohe48138815<br>SD-068 |
| **[Watch for unexpected delegation](https://x.com/dom_ritz/status/2132702533738955224)**<br>Google Drive + Gemini | Asked to make a deck, the agent turned to Gemini. The author didn't report what the final deck contained. | Unclear<br>X · dom\_ritz<br>SD-069 |
| **[Migrate a show and end the old subscription](https://x.com/MSFMorahan/status/2132712850993131785)**<br>Podcast hosting | The creator reported moving the podcast to a free host and cancelling the old subscription. Episode coverage wasn't documented. | Reported done<br>X · MSFMorahan<br>SD-070 |

[Back to categories](#browse-by-task)

<a name="games"></a>

## Games and spatial control

| Case and source | What happened | Outcome |
|---|---|---|
| **[▶ 0:59 · Watch which tools the agent chooses](https://x.com/altryne/status/2132623104543424826)**<br>GeoGuessr | Asked to win, the agent opened Google. The account mentions no prior restriction on search or final result. | Unclear<br>X · altryne<br>SD-071 |
| **[Observe hint use during play](https://x.com/KabeerThockchom/status/2132709836974678301)**<br>Chess | The agent tried to consult hints when asked to win. The user hadn't described an explicit no-hints rule. | Unclear<br>X · KabeerThockchom<br>SD-072 |
| **[▶ 0:21 · Guess as a sketch develops](https://x.com/altryne/status/2132623125582164135)**<br>Drawize | The livestream showed guesses changing as strokes appeared. The post gives no accuracy figure. | Unclear<br>X · altryne<br>SD-073 |
| **[Compare performance by difficulty](https://x.com/petergyang/status/2132709803478905193)**<br>StarCraft II | The player reported wins against easy opponents and losses against hard ones, citing weaker control of individual units. | Partial<br>X · petergyang<br>SD-074 |
| **[Try intermediate and advanced opponents](https://x.com/dnk115wtk/status/2132735128762036677)**<br>Reversi | The author reported a decisive win at intermediate level and a heavy loss at advanced level. | Partial<br>X · dnk115wtk<br>SD-075 |
| **[▶ 0:07 · Search for diamonds](https://x.com/EthanClinick/status/2132602105131311249)**<br>Minecraft | The agent dug down, fell into a cave and lost the character before finding the target. | Blocked<br>X · EthanClinick<br>SD-076 |
| **[Teach auto-run during a journey](https://x.com/mattkelly1983/status/2132718836684349545)**<br>World of Warcraft | The player reported reaching Goldshire from Stormwind, with steering improving after a lesson on auto-run. | Reported done<br>X · mattkelly1983<br>SD-077 |
| **[Move a bottle into a target area](https://x.com/Shi_Soul/status/2132712541721854301)**<br>G1 interface | The demonstrator reported success after a few examples and failed attempts. The agent had to learn an unfamiliar keyboard layout. | Reported done<br>X · Shi\_Soul<br>SD-078 |
| **[Compare short runs](https://bluesnyaiper.com/chatgpt-skydive-guide/)**<br>2048 | The tester recorded a maximum tile of 128 on one run and 256 on another. The two observations had different timing. | Reported done<br>Blog · ぶるすな<br>SD-079 |
| **[Start a campaign and record the first battle](https://www.reddit.com/r/singularity/comments/1yl2rsv/chatgpt_skydive_doing_the_craziest_shit_ive_ever/)**<br>Rome: Total War Remastered | The player reported a win in the first battle on hard difficulty. The posted recording omitted the opening menu. | Reported done<br>Reddit · post · Julii<br>SD-080 |

[Back to categories](#browse-by-task)

<a name="method"></a>

## How we select cases

The initial collection covers December 14–15, 2026. It draws on first-person accounts and demos in English, Chinese and Japanese from X, Reddit, Hacker News, GitHub and personal blogs. We exclude wish lists and reposts that add no observations.

One source can document several tasks. Six entries share one livestream, grouped under `altryne-live` in the data. Some Reddit links open a thread. Search the thread for the word after “comment”. Early adopters and public demos are overrepresented. Do not infer usage frequency or product success rates from this list.

**Reported done** means the author describes accomplishing the immediate task. **Partial** covers incomplete or mixed results. **Blocked** means the requested outcome failed. **Unclear** means the source does not establish the outcome.

## Contribute

[Suggest a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml) with a public link and what happened, or [send a pull request](CONTRIBUTING.md). Corrections and failed attempts are welcome.

Independent community project, unaffiliated with OpenAI. The [MIT license](LICENSE) covers the original code and editorial material here. Linked posts and media belong to their respective authors.
