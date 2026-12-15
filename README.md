# ![Awesome Skydive](assets/awesome-skydive.svg)

**English** / [简体中文](README.zh-CN.md) · [Submit a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml) · [Get the data](data/cases.jsonl)

A community collection of [OpenAI Skydive](https://openai.com/index/meet-skydive/) use cases, videos, and firsthand reports. Each entry links to the original source and describes what worked, what failed, or where someone stepped in.

**[46 videos](VIDEOS.md)** · **[126 cases](#topics)** · **[7 failures](#blocked)** · [How we curate](#method)

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/coopernusbaum/status/2132695508145590569" title="@coopernusbaum"><img src="https://pbs.twimg.com/amplify_video_thumb/2132693020596162560/img/jfn1vkxY49pqtKL1.jpg" alt="UI bug hunt · @coopernusbaum" width="300"></a><br>
<a href="https://x.com/coopernusbaum/status/2132695508145590569" title="@coopernusbaum"><strong>▶ UI bug hunt</strong></a><br>
<code>0:19</code> X
</td>
<td width="33%" valign="top">
<a href="https://x.com/emmanuel_2m/status/2132738801915105691" title="@emmanuel_2m"><img src="https://pbs.twimg.com/amplify_video_thumb/2132738255384686592/img/DAYxz53zILh0NygO.jpg" alt="Rig a scorpion · @emmanuel_2m" width="300"></a><br>
<a href="https://x.com/emmanuel_2m/status/2132738801915105691" title="@emmanuel_2m"><strong>▶ Rig a scorpion</strong></a><br>
<code>0:40</code> X
</td>
<td width="33%" valign="top">
<a href="https://x.com/shotaro_hara/status/2132676220924154015" title="@shotaro_hara"><img src="https://pbs.twimg.com/amplify_video_thumb/2132675188391354368/img/cG_IrdN2SdcbZzQq.jpg" alt="Excel dashboard · @shotaro_hara" width="300"></a><br>
<a href="https://x.com/shotaro_hara/status/2132676220924154015" title="@shotaro_hara"><strong>▶ Excel dashboard</strong></a><br>
<code>4:42</code> X
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=91J8-553lLk&amp;t=165s" title="Beau Johnson"><img src="https://i.ytimg.com/vi/91J8-553lLk/mqdefault.jpg" alt="A stray $7 · Beau Johnson" width="300"></a><br>
<a href="https://www.youtube.com/watch?v=91J8-553lLk&amp;t=165s" title="Beau Johnson"><strong>▶ A stray $7</strong></a><br>
<code>9:11</code> YT
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=dR-TKhsj-Cw" title="學習玩家😊樂尼老師"><img src="https://i.ytimg.com/vi/dR-TKhsj-Cw/mqdefault.jpg" alt="Schedule a ski trip · 學習玩家😊樂尼老師" width="300"></a><br>
<a href="https://www.youtube.com/watch?v=dR-TKhsj-Cw" title="學習玩家😊樂尼老師"><strong>▶ Schedule a ski trip</strong></a><br>
<code>1:38</code> YT
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=TJ3qG4S9fY0&amp;t=289s" title="AI共創イノベーション"><img src="https://i.ytimg.com/vi/TJ3qG4S9fY0/mqdefault.jpg" alt="SVG to Keynote · AI共創イノベーション" width="300"></a><br>
<a href="https://www.youtube.com/watch?v=TJ3qG4S9fY0&amp;t=289s" title="AI共創イノベーション"><strong>▶ SVG to Keynote</strong></a><br>
<code>25:10</code> YT
</td>
</tr>
</table>

[YouTube chapters](VIDEOS.md#youtube) / [Under 1 min](VIDEOS.md#short) / [All videos →](VIDEOS.md)

<a name="topics"></a>

## Browse by task

| Create and collaborate | Research and control |
|---|---|
| [Live monitoring](#live) · 7 | [Research and verification](#research) · 12 |
| [On-screen guidance](#guidance) · 6 | [Data analysis](#data) · 10 |
| [Design and diagrams](#design) · 13 | [Development and testing](#development) · 10 |
| [Audio and video](#media) · 15 | [Desktop workflows](#desktop) · 16 |
| [Office and communication](#office) · 21 | [Games and spatial control](#games) · 16 |

🟢 Reported done　🟡 Partial　🔴 Blocked　⚪ Unclear

Outcomes come from the original authors. Open a title for the source. Expand a section for more cases.

<a name="blocked"></a>

## Where it broke

- **[Send a chat message](https://x.com/xifandev/status/2132737110683828485)** · The message did not go through and a sign-in prompt appeared. The cause is unknown. · *X · xifandev*
- **[Return to the active Codex session](https://x.com/mattshumer_/status/2132554507712434652)** · An existing window was already open. Spotlight launched an older copy of the app instead. · *X · mattshumer\_*
- **[Open a private window](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/)** · A commenter requested private browsing and got an ordinary tab. · *Reddit · comment · incognito*
- **[▶ Search for diamonds](https://x.com/EthanClinick/status/2132602105131311249)** · The agent dug down, fell into a cave and lost the character before finding the target. · *X · EthanClinick*
- **[Try to work alongside the agent](https://github.com/openai/codex/issues/68138)** · The reporter says using their own keyboard or mouse interrupted Skydive. Independent input devices were requested as a possible fix. · *GitHub · NandoTheessen*
- **[Try to follow the session with a screen reader](https://www.reddit.com/r/ChatGPT/comments/1ykxdpf/skydive_could_be_openais_biggest_breakthrough_for/)** · One commenter tested spoken feedback and reported hearing no reply and being unable to use VoiceOver with it. The post does not identify a specific build or configuration. · *Reddit · comment · VoiceOver*
- **[▶ Find a car and drive to a waypoint](https://www.youtube.com/watch?v=2lDQHLyMngI&t=501s)** · The player took over to help locate a car and then returned control. Driving still failed and the player ended the test. · *YouTube · Peter Yang*

<a name="live"></a>

## Live monitoring · 7

- **[▶ Tag a speaker's filler words](https://x.com/altryne/status/2132623111292145728)** · 🟡 Partial<br>The first label landed on the wrong person. After a game and a conversation, the agent caught the original speaker saying “um” again.<br>Video calls · *X · altryne* · `SD-001`
- **[Keep score as two people play](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>At the same OpenAI briefing, the reporter saw Skydive score rock-paper-scissors over a live camera feed and overlay explanations on each round.<br>Photo Booth · *MacStories · Federico Viticci* · `SD-113`

<details>
<summary><strong>Explore 5 more cases</strong></summary>

- **[Revise an email as it is dictated](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>The reporter watched the OpenAI presenter continue talking while Skydive opened a draft, filled the recipient and revised the body. No delivery confirmation was described.<br>Gmail · *MacStories · Federico Viticci* · `SD-116`
- **[Handle a bystander's voice](https://x.com/NosuKeno123/status/2132740056876241232)** · 🟡 Partial<br>A colleague's session reacted to the author's voice. The post describes no subsequent message being sent.<br>Shared workspace · *X · NosuKeno123* · `SD-005`
- **[Check a live question against last quarter](https://x.com/jukan05/status/2132693832068386900)** · 🟢 Reported done<br>During an Oracle call, the user asked whether the same question had come up on the previous call.<br>Earnings call + transcripts · *X · jukan05* · `SD-004`
- **[▶ Answer a viewer aloud](https://x.com/altryne/status/2132623132573958642)** · 🟢 Reported done<br>A viewer doubted the demo was working. The agent spotted the comment and answered it through a speech synthesizer.<br>Live chat + ElevenLabs · *X · altryne* · `SD-003`
- **[▶ Point along with a narration](https://x.com/altryne/status/2132623139884654826)** · 🟢 Reported done<br>As a synthetic voice explained a launch post, arrows followed the relevant parts of the page.<br>ElevenLabs + browser · *X · altryne* · `SD-002`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="guidance"></a>

## On-screen guidance · 6

- **[Show where to switch to dark mode](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The agent circled the control, added an arrow and left the Mac in light mode.<br>System Settings · *Blog · ぶるすな* · `SD-006`
- **[Try to follow the session with a screen reader](https://www.reddit.com/r/ChatGPT/comments/1ykxdpf/skydive_could_be_openais_biggest_breakthrough_for/)** · 🔴 Blocked<br>One commenter tested spoken feedback and reported hearing no reply and being unable to use VoiceOver with it. The post does not identify a specific build or configuration.<br>VoiceOver · *Reddit · comment · VoiceOver* · `SD-109`

<details>
<summary><strong>Explore 4 more cases</strong></summary>

- **[▶ Mark key price levels by voice](https://x.com/manan_0308/status/2132683311378247786)** · 🟢 Reported done<br>The user had the agent annotate an NVIDIA chart embedded in a post.<br>X + chart · *X · manan\_0308* · `SD-010`
- **[Highlight what matters in a chart](https://x.com/jukan05/status/2132693832068386900)** · 🟢 Reported done<br>The agent marked points of interest directly on a chart from an analyst report.<br>Research chart · *X · jukan05* · `SD-009`
- **[▶ Learn how gradients work](https://x.com/helloitsaustin/status/2132560653336670636)** · ⚪ Unclear<br>The user requested a walkthrough. The post leaves open whether they could repeat the steps independently.<br>Figma · *X · helloitsaustin* · `SD-008`
- **[Navigate a page in another language](https://x.com/miyayu_jp/status/2132724754104955261)** · 🟢 Reported done<br>A Japanese speaker used on-screen arrows to understand an English site's current state and where to go next.<br>Browser · *X · miyayu\_jp* · `SD-007`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="design"></a>

## Design and diagrams · 13

- **[Change your mind mid-edit](https://x.com/mocchalera/status/2132645852724469818)** · 🟢 Reported done<br>The user asked to enlarge an object, redirected the edit to the one on the right, then requested an undo.<br>Photoshop · *X · mocchalera* · `SD-011`
- **[Design a pantry drawer](https://x.com/phorne96/status/2132700324087603483)** · 🟢 Reported done<br>From measurements, the user got a model, a wood cut list and a hardware list. Physical fit remains unverified.<br>FreeCAD · *X · phorne96* · `SD-013`

<details>
<summary><strong>Explore 11 more cases</strong></summary>

- **[Draw a dog on a surfboard](https://www.reddit.com/r/OpenAI/comments/1yl6idp/people_who_have_used_skydive_what_have_you_used/)** · 🟢 Reported done<br>The commenter asked for a dog in a Santa hat riding a surfboard and reported a one-point drop in their weekly allowance. They gave no visual quality assessment.<br>Drawing · *Reddit · comment · surfboard* · `SD-110`
- **[▶ Create an SVG for a slide](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=289s)** · 🟢 Reported done<br>The Japanese walkthrough covers coding an SVG, using VS Code to put it in Keynote and changing where the deck is saved. The presenter later saves the deck.<br>VS Code + Keynote · *YouTube · AI共創イノベーション* · `SD-093`
- **[▶ Model a terracotta coffee mug](https://www.youtube.com/watch?v=91J8-553lLk&t=446s)** · 🟢 Reported done<br>The same fictional café supplied the brief for a clay-colored mug. Skydive created the scene and Codex saved it without further edits.<br>Blender · *YouTube · Beau Johnson* · `SD-084`
- **[Share a cropped scoreboard](https://x.com/dnk115wtk/status/2132735128762036677)** · 🟢 Reported done<br>The user reported cropping a game screenshot, saving it and sending it to their iPhone.<br>Photoshop + AirDrop · *X · dnk115wtk* · `SD-020`
- **[▶ Rework the expression in a portrait](https://x.com/pathikghugare/status/2132732674460815730)** · ⚪ Unclear<br>The user noticed the agent pause and redraw the smile. The post focuses on the process.<br>Drawing app · *X · pathikghugare* · `SD-019`
- **[▶ Take a photo through a publishing workflow](https://x.com/kajikent/status/2132665504099876877)** · 🟢 Reported done<br>One demonstration covered retouching, design edits and uploading to note.<br>Lightroom + Figma + note · *X · kajikent* · `SD-018`
- **[▶ Rig a mechanical scorpion](https://x.com/emmanuel_2m/status/2132738801915105691)** · 🟢 Reported done<br>The creator reported a fully rigged model made by voice. The post doesn't name the editor.<br>3D editor · *X · emmanuel\_2m* · `SD-017`
- **[Draw a NAND2 layout](https://x.com/Dr_happymouse/status/2132723675443171469)** · 🟢 Reported done<br>The author reported creating the layout and provided no results from design-rule or connectivity checks.<br>KLayout · *X · Dr\_happymouse* · `SD-016`
- **[Tidy a crowded diagram](https://note.com/masa_wunder/n/n178768645602)** · [▶ Watch](https://www.youtube.com/watch?v=yBtDKj2aCD0&t=87s) · 🟡 Partial<br>The layout and annotations improved. Adding an extra diagram from the official source failed.<br>Excalidraw · *note · まさお* · `SD-015`
- **[Sketch a system architecture](https://news.ycombinator.com/item?id=50900431)** · 🟢 Reported done<br>A spoken description of services and trust boundaries became a diagram over several rounds of edits.<br>tldraw · *Hacker News · discordance* · `SD-014`
- **[▶ Revise slides while they are being built](https://x.com/nicekate8888/status/2132674477700071797)** · 🟢 Reported done<br>The user rejected a dark theme, requested another revision and had a generated image inserted into the deck.<br>Keynote + ChatGPT · *X · nicekate8888* · `SD-012`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="media"></a>

## Audio and video · 15

- **[▶ Trim six seconds from a video copy](https://www.youtube.com/watch?v=91J8-553lLk&t=369s)** · 🟡 Partial<br>Skydive trimmed and played a duplicate. A later export attempted by Codex drew a compatibility error from QuickTime.<br>QuickTime Player · *YouTube · Beau Johnson* · `SD-083`
- **[Find a frame by a visual detail](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>In the press demo, Skydive scrubbed through a video for a person in sunglasses, then continued looking for a clearer frame before stopping.<br>QuickTime Player · *MacStories · Federico Viticci* · `SD-114`

<details>
<summary><strong>Explore 13 more cases</strong></summary>

- **[Browse videos hands-free](https://www.reddit.com/r/OpenAI/comments/1yl6idp/comment/19u559g5hmxvp/)** · 🟢 Reported done<br>The commenter reports using Skydive to scroll through online videos while their hands are occupied. They give no playback or search details.<br>Web video · *Reddit · YakAcceptable5635* · `SD-106`
- **[▶ Return to hands-free video editing](https://www.youtube.com/watch?v=HyCI00V-rDA)** · 🟢 Reported done<br>In OpenAI’s own film, Steve Way tries editing by voice with filmmaker Danny Kurtzman. The film documents their experience and gives no editing speed comparison.<br>Premiere Pro · *YouTube · OpenAI* · `SD-097`
- **[▶ Time an arrow to a specific scene](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=1074s)** · 🟢 Reported done<br>The presenter adjusted an arrow’s size, angle and duration, then applied explanatory speech bubbles to more than one scene.<br>Filmora · *YouTube · AI共創イノベーション* · `SD-095`
- **[▶ Cut silence and add chapter titles](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=613s)** · 🟡 Partial<br>The walkthrough covers removing silence, styling the opening title and adding headings and transitions. It does not document a final export.<br>Filmora · *YouTube · AI共創イノベーション* · `SD-094`
- **[▶ Play Christmas songs and enlarge the lyrics](https://www.youtube.com/watch?v=dR-TKhsj-Cw)** · ⚪ Unclear<br>After scheduling a ski trip, the creator asked for Christmas classics and a larger lyrics view. The timing reported for the calendar applies only to that earlier step.<br>Spotify · *YouTube · 學習玩家😊樂尼老師* · `SD-092`
- **[▶ Turn a comparison into a video](https://x.com/ytaro_re/status/2132637634711421017)** · 🟢 Reported done<br>The author compared heights from several sites, edited the research process into a video and posted about it.<br>Browser + Premiere Pro + X · *X · ytaro\_re* · `SD-028`
- **[▶ Change tempo mid-song](https://x.com/altryne/status/2132623118292443409)** · ⚪ Unclear<br>The user requested a faster tempo during playback. The post gives no before-and-after measurement.<br>Virtual piano · *X · altryne* · `SD-027`
- **[▶ Start a music track](https://x.com/davenotik/status/2132613836007981367)** · 🟡 Partial<br>The agent opened Live and began working on a track. The post stops there.<br>Ableton Live · *X · davenotik* · `SD-026`
- **[▶ Edit an existing video](https://x.com/HarrisonPainter/status/2132648032617320547)** · 🟢 Reported done<br>The creator reported editing a personal video with a few voice instructions. The exact cuts are unspecified.<br>DaVinci Resolve · *X · HarrisonPainter* · `SD-025`
- **[▶ Edit a screen recording by voice](https://x.com/KCG3D/status/2132619506459787302)** · 🟢 Reported done<br>The creator reported editing the full video by voice across two apps and noted some imperfections.<br>Screen Studio + Premiere Pro · *X · KCG3D* · `SD-024`
- **[▶ Prepare a video upload](https://x.com/danielvoTech/status/2132723418479067563)** · ⚪ Unclear<br>The creator tried uploading and setting the title, description and thumbnail. Publication status is unclear.<br>YouTube Studio · *X · danielvoTech* · `SD-023`
- **[▶ Turn a phone recording into a tutorial](https://x.com/jkubicki/status/2132604862269378727)** · 🟢 Reported done<br>The author filmed the screen with a phone, then had the agent add screenshots and text overlays in iMovie.<br>iPhone + iMovie · *X · jkubicki* · `SD-022`
- **[▶ Cut B-roll into an existing project](https://x.com/Ishansharma7390/status/2132717848091132293)** · 🟢 Reported done<br>The agent picked clips from Downloads, imported them, made cuts and exported a video.<br>Final Cut Pro · *X · Ishansharma7390* · `SD-021`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="office"></a>

## Office and communication · 21

- **[Turn spoken hours into signed timesheets](https://www.reddit.com/r/OpenAI/comments/1yl2aei/comment/19u4wa92r5n43/)** · 🟢 Reported done<br>The commenter dictated hours across two weeks. Skydive reportedly reused the prior workbook and file naming convention, filled and signed the sheets, and drafted the usual email. The user pressed Tab to approve sending.<br>Excel + email · *Reddit · britjumper* · `SD-104`
- **[▶ Turn minutes into follow-up work](https://x.com/shota7180/status/2132650935478628674)** · 🟢 Reported done<br>The agent pulled decisions and deadlines from the minutes, drafted an email and added the next meeting to the calendar.<br>Word + Gmail + Google Calendar · *X · shota7180* · `SD-029`

<details>
<summary><strong>Explore 19 more cases</strong></summary>

- **[Check a course archive before sending it](https://note.com/samurai_worker/n/n3826b1752ac3)** · 🟢 Reported done<br>Skydive checked Discord for pending requests, saved and inspected a ZIP of course materials, then attached it. The user corrected a name before authorizing the send.<br>Discord + Codex + Finder · *note · 森本 洋平* · `SD-121`
- **[Check usage after a single email](https://www.reddit.com/r/OpenAI/comments/1yl6idp/comment/19u53wk6jn30i/)** · 🟢 Reported done<br>A Pro subscriber says their weekly meter dropped two percentage points after one email, leading them to switch Skydive off. The meter reading alone cannot establish a per-email cost.<br>Email · *Reddit · Caliguy10000* · `SD-120`
- **[▶ Try a finger snap while sending mail](https://www.youtube.com/watch?v=2o0pDll1Z3U)** · 🟢 Reported done<br>Lucas Bernardes reports snapping his fingers and seeing Gmail send a message, then trying again. The preview does not establish a general gesture setting or the second outcome.<br>Gmail · *YouTube · Copfy · Lucas Bernardes* · `SD-119`
- **[Catch up on threads away from the keyboard](https://www.reddit.com/r/OpenAI/comments/1yl6idp/comment/19u547o4hmfpg/)** · 🟢 Reported done<br>A commenter who identifies as an OpenAI employee describes reviewing email and Slack from the couch and drafting replies. They said speaking all day felt impractical at the office.<br>Email + Slack · *Reddit · Karmuhhhh* · `SD-105`
- **[Dictate a Chinese forum post](https://linux.do/t/topic/3362740)** · 🟡 Partial<br>The author dictated the post through Skydive and still had to correct the wording manually. The screenshot shows usage. There is no error-rate measurement.<br>LINUX DO · *LINUX DO · terryote* · `SD-100`
- **[Read a thread and join the discussion](https://news.ycombinator.com/item?id=50897281)** · 🟢 Reported done<br>The commenter says they browsed the launch discussion with Skydive and wrote their own reply using it. The reply remains in that thread.<br>Hacker News · *Hacker News · brandonp0* · `SD-099`
- **[▶ Start drafting before the speaker finishes](https://www.youtube.com/watch?v=SOpxGGVA0h4)** · 🟢 Reported done<br>Minute Tech describes Skydive opening a browser, finding X and composing a draft while the request was still being spoken. Publication was not claimed.<br>Browser + X · *YouTube · Minute Tech* · `SD-096`
- **[▶ Schedule an hour on the slopes](https://www.youtube.com/watch?v=dR-TKhsj-Cw)** · 🟢 Reported done<br>The creator timed about 13 seconds from finishing the request to seeing a 10–11 a.m. ski slot. The timer and annotations were added in postproduction.<br>Notion Calendar · *YouTube · 學習玩家😊樂尼老師* · `SD-091`
- **[▶ Reformat an existing Pages document](https://www.youtube.com/watch?v=8J3sla7ouzI&t=293s)** · ⚪ Unclear<br>The creator used a document on their own Mac to demonstrate spoken formatting changes. The description does not specify the resulting styles.<br>Pages · *YouTube · 喵懂 AI* · `SD-088`
- **[Set up a planning session](https://x.com/sandersjacob/status/2132700885948178914)** · ⚪ Unclear<br>The user requested a blank document, an inbox and a January calendar view. Their account focuses on quota use.<br>Email + Word + calendar · *X · sandersjacob* · `SD-039`
- **[Start a post in a specific community](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/)** · 🟢 Reported done<br>The author directed the agent to open Chrome, go to the desired subreddit and start a post.<br>Chrome + Reddit · *Reddit · Dacadey · post* · `SD-038`
- **[Find an AI post and draft a reply](https://x.com/jngo_alt/status/2132719179467825610)** · 🟢 Reported done<br>The user had the agent scroll to a relevant post and draft an optimistic response. Sending was outside the reported task.<br>X · *X · jngo\_alt* · `SD-037`
- **[▶ Revise a trip booklet on the fly](https://x.com/Yuka_23_www/status/2132740468375253465)** · 🟢 Reported done<br>While the agent was making a Nagasaki itinerary, the user gave additional instructions and saw the changes appear.<br>Travel itinerary · *X · Yuka\_23\_www* · `SD-036`
- **[▶ Enter expenses](https://x.com/posi_posi8/status/2132684845482655897)** · ⚪ Unclear<br>The user tried an expense workflow and commented on speed. The post doesn't say whether the claim was submitted.<br>Expense software · *X · posi\_posi8* · `SD-035`
- **[Send a chat message](https://x.com/xifandev/status/2132737110683828485)** · 🔴 Blocked<br>The message did not go through and a sign-in prompt appeared. The cause is unknown.<br>WeChat · *X · xifandev* · `SD-034`
- **[Reply while sharing the mouse](https://x.com/lawery_rolin/status/2132739471351366059)** · 🟢 Reported done<br>The user saw the reply get sent but found that the agent competed with them for control of the pointer.<br>Webmail · *X · lawery\_rolin* · `SD-033`
- **[Collect and forward receipts](https://www.reddit.com/r/OpenAI/comments/1ykvcc8/meet_skydive_use_your_computer_at_the_speed_of/)** · 🟢 Reported done<br>A commenter had the agent locate receipts in a personal inbox and send them to a work address.<br>Personal + work email · *Reddit · comment · receipts* · `SD-032`
- **[Recover missed commitments](https://www.reddit.com/r/OpenAI/comments/1yl6idp/comment/19u55f9fwd8u9/)** · 🟢 Reported done<br>A commenter reported filling the next month's calendar and reminders from messages. Coverage wasn't independently checked.<br>Email + chat + reminders · *Reddit · Sir-Spork* · `SD-031`
- **[Plan the workday](https://x.com/razvanilin/status/2132725862923461010)** · 🟢 Reported done<br>The agent read two days of messages and checked the calendar. The author found it hard to keep working while it occupied the screen.<br>Email + calendar · *X · razvanilin* · `SD-030`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="research"></a>

## Research and verification · 12

- **[Trace a screenshot to its source](https://x.com/jukan05/status/2132693832068386900)** · 🟢 Reported done<br>The user reported finding the original Chinese post from a screenshot with no attribution.<br>Browser + screenshot · *X · jukan05* · `SD-040`
- **[▶ Compare MacBook Air prices in Numbers](https://www.youtube.com/watch?v=8J3sla7ouzI&t=359s)** · ⚪ Unclear<br>The creator asked for a web price search and a Numbers table, then added a spoken instruction mid-task. The description does not verify the quotes.<br>Browser + Numbers · *YouTube · 喵懂 AI* · `SD-089`

<details>
<summary><strong>Explore 10 more cases</strong></summary>

- **[Find flights for a complicated itinerary](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/)** · 🟢 Reported done<br>The author reports testing a multi-leg flight search with only minor lag across their trials. No booking or fare comparison was documented.<br>Flight search · *Reddit · Dacadey · post* · `SD-107`
- **[Watch how a research request gets routed](https://linux.do/t/topic/3362559)** · ⚪ Unclear<br>The user asked for research and saw a browser open Google Search. They did not report the research result or test other routes systematically.<br>Google Search · *LINUX DO · Nebula1* · `SD-101`
- **[▶ Find the third most recent upload](https://x.com/tyfarrago/status/2132698257834803685)** · ⚪ Unclear<br>The user deliberately tested the ordinal “third” on their own channel. The post doesn't state which video was selected.<br>YouTube · *X · tyfarrago* · `SD-048`
- **[Find how subscription credits work](https://x.com/MSFMorahan/status/2132712850993131785)** · 🟢 Reported done<br>The author worked out how to use a credit benefit. The post doesn't establish whether a credit reached the bill.<br>Google Cloud · *X · MSFMorahan* · `SD-047`
- **[Clarify what to compare](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟡 Partial<br>The user wanted a comparison across providers. The agent returned a comparison between one provider's accounts.<br>Safari · *Blog · ぶるすな* · `SD-046`
- **[Check parking before an appointment](https://news.ycombinator.com/item?id=50898272)** · 🟢 Reported done<br>The agent found the appointment, asked before sharing its address with Maps and used Street View to inspect nearby streets.<br>Messages + Google Maps · *Hacker News · rzimmerman* · `SD-045`
- **[▶ Read a launch discussion before writing](https://x.com/dhruvprad/status/2132737772356243653)** · 🟡 Partial<br>The agent searched for the announcement, read the conversation and began drafting a post.<br>X · *X · dhruvprad* · `SD-044`
- **[Hand a document to a second reviewer](https://x.com/jkubicki/status/2132604862269378727)** · 🟢 Reported done<br>The agent found a document in chat history, displayed sources and sent the file to Gemini for review. Review quality is unknown.<br>ChatGPT + Gemini · *X · jkubicki* · `SD-043`
- **[▶ Find four files in a trick task](https://x.com/xixi122098/status/2132656397666103351)** · ⚪ Unclear<br>The author set up a search where returning four files would count as failure. The post leaves the outcome open.<br>File manager · *X · xixi122098* · `SD-042`
- **[Explain a $3 charge](https://x.com/zhuangsmemo/status/2132687657113440597)** · 🟢 Reported done<br>The agent reportedly located the source of a small bill. The author didn't identify the workflow.<br>GitHub Actions · *X · zhuangsmemo* · `SD-041`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="data"></a>

## Data analysis · 10

- **[▶ Build a dashboard from a voice request](https://x.com/shotaro_hara/status/2132676220924154015)** · 🟢 Reported done<br>The user reported that formulas and charts were created and that every total they spot-checked matched.<br>Excel · *X · shotaro\_hara* · `SD-049`
- **[▶ Check the numbers for 80 coffees](https://www.youtube.com/watch?v=91J8-553lLk&t=88s)** · 🟡 Partial<br>Beau Johnson used recorded voice commands. The calculation came out right, but the team could not establish whether Skydive used Calculator as requested.<br>Coffee shop arithmetic · *YouTube · Beau Johnson* · `SD-081`

<details>
<summary><strong>Explore 8 more cases</strong></summary>

- **[▶ Sort two weeks of post analytics](https://www.youtube.com/watch?v=2lDQHLyMngI&t=444s)** · 🟢 Reported done<br>Skydive exported a CSV from X, sorted the posts by impressions and pasted the result into the open Google Doc. The demo does not establish whether all posts were included.<br>X Analytics + CSV + Google Docs · *YouTube · Peter Yang* · `SD-125`
- **[Check daily token usage on a remote desktop](https://linux.do/t/topic/3364057/35)** · 🟢 Reported done<br>The tester used CC Switch through a remote Ubuntu desktop and posted a screenshot of the daily usage check. The total was not independently verified.<br>UU Remote + Ubuntu + CC Switch · *LINUX DO · nanbloom001* · `SD-122`
- **[▶ Request a chart during a live conversation](https://www.youtube.com/watch?v=2YJkQ2wXHXE&t=79s)** · ⚪ Unclear<br>Ryan asked for an S&P 500 chart during Every’s prerelease trial. The chapter listing gives no date range or data verification.<br>S&P 500 chart · *YouTube · Every* · `SD-087`
- **[▶ Move the latest video's metrics into Sheets](https://www.youtube.com/watch?v=2YJkQ2wXHXE)** · ⚪ Unclear<br>Every’s Dan Shipper asked for the latest upload’s figures in a spreadsheet. The chapter covers the transfer without reporting a check of individual cells.<br>YouTube Studio + Google Sheets · *YouTube · Every* · `SD-085`
- **[Run a chained calculation](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The author recorded the Calculator app displaying 15,000 for 10,000 × 0.01 × 150.<br>Calculator · *Blog · ぶるすな* · `SD-053`
- **[Count meetings across two months](https://news.ycombinator.com/item?id=50897696)** · 🟢 Reported done<br>A commenter got counts for December and February in under a minute. Accuracy was not established.<br>Calendar · *Hacker News · neom* · `SD-052`
- **[▶ Use recent views to pick the next topic](https://x.com/Ishansharma7390/status/2132717594612474016)** · ⚪ Unclear<br>The creator asked for several months of views and a recommendation. The post omits the final recommendation.<br>YouTube · *X · Ishansharma7390* · `SD-051`
- **[▶ Prepare a mock acquisition analysis](https://x.com/murphy_rj/status/2132701306456285299)** · 🟢 Reported done<br>The agent built a discounted cash flow model and a presentation. The assumptions and valuation were not independently checked.<br>Google Sheets + Slides · *X · murphy\_rj* · `SD-050`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="development"></a>

## Development and testing · 10

- **[▶ Change a menu price and inspect the file](https://www.youtube.com/watch?v=91J8-553lLk&t=165s)** · 🟡 Partial<br>The button and total both showed $7, yet the file contained an extra $7. After the tester identified the exact location, Skydive removed two characters. Codex checked both sizes.<br>TextEdit + Safari · *YouTube · Beau Johnson* · `SD-082`
- **[Build a shortcut from a spoken request](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟡 Partial<br>At an OpenAI press demo, Federico Viticci personally requested the latest MacStories articles. Skydive found the feed, configured the shortcut and ran it up to an Apple permission prompt.<br>Shortcuts + RSS · *MacStories · Federico Viticci* · `SD-112`

<details>
<summary><strong>Explore 8 more cases</strong></summary>

- **[Connect apps across two machines](https://github.com/openai/codex/issues/68084)** · 🟡 Partial<br>After roughly 95 minutes, the user had backups and an offline prototype. Pairing and end-to-end verification remained unfinished.<br>macOS + Linux · *GitHub · ardjo-s · #68084* · `SD-061`
- **[Write HTML and check its rendering](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The tester reported saving the file and opening it in Safari to view three short definitions.<br>TextEdit + Safari · *Blog · ぶるすな* · `SD-060`
- **[▶ Send a test prompt to a fresh session](https://x.com/shupeiman/status/2132704174001500580)** · 🟢 Reported done<br>The author opened a new session by voice and sent a Japanese test word.<br>Claude Code · *X · shupeiman* · `SD-059`
- **[Build and use a remote control](https://x.com/dakdevs/status/2132729796702687366)** · 🟢 Reported done<br>The author had a coding tool create a Mac controller, then reported operating the TV by voice.<br>T3 Code + Apple TV · *X · dakdevs* · `SD-058`
- **[▶ Playtest both sides of a strategy game](https://x.com/turtleand_world/status/2132714985482530882)** · 🟢 Reported done<br>The creator used the agent to try both factions and different strategies after development. No balance statistics were reported.<br>Marchwire · *X · turtleand\_world* · `SD-057`
- **[▶ Return a test report to the coding session](https://x.com/EnviousLabs/status/2132688899231437136)** · 🟢 Reported done<br>Claude Code supplied the task. Skydive operated the app and wrote findings back in the same conversation.<br>Claude Code + app under test · *X · EnviousLabs* · `SD-056`
- **[Use wrong turns as usability feedback](https://x.com/arhansinghal/status/2132736592934821994)** · 🟢 Reported done<br>A developer gave the agent only an end goal and watched where it struggled to find controls.<br>App under test · *X · arhansinghal* · `SD-055`
- **[▶ Find a bug from the UI alone](https://x.com/coopernusbaum/status/2132695508145590569)** · ⚪ Unclear<br>The author requested a recording of a defect found through normal use. The post doesn't specify a reproducible defect.<br>App under test + screen recording · *X · coopernusbaum* · `SD-054`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="desktop"></a>

## Desktop workflows · 16

- **[Return to the active Codex session](https://x.com/mattshumer_/status/2132554507712434652)** · 🔴 Blocked<br>An existing window was already open. Spotlight launched an older copy of the app instead.<br>macOS + Codex · *X · mattshumer\_* · `SD-062`
- **[Steer a Mac from a phone on the same network](https://github.com/honzasanford-vangst/skydive-remote)** · 🟢 Reported done<br>The maintainer tested an unofficial remote with one iPhone and one Mac. They report working voice input, a live screen view and resuming the same session at home.<br>Skydive Remote + iPhone · *GitHub · honzasanford-vangst* · `SD-117`

<details>
<summary><strong>Explore 14 more cases</strong></summary>

- **[▶ Arrange Chrome pages in four corners](https://x.com/arsh_goyal/status/2132713996927271325)** · 🟢 Reported done<br>The creator reports getting Maps, a squirrel video, Skydive examples and Bengaluru breakfast spots into separate corners of the screen.<br>Chrome · *X · arsh\_goyal* · `SD-123`
- **[Build a cart without checking out](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>The reporter saw Skydive search Target and add requested products to a cart during OpenAI’s demo. The account stops at the cart.<br>Target · *MacStories · Federico Viticci* · `SD-115`
- **[Prepare a workspace for comparing reports](https://www.reddit.com/r/OpenAI/comments/1yl6idp/people_who_have_used_skydive_what_have_you_used/)** · 🟢 Reported done<br>A commenter used the agent to open and organize material before doing the analysis themselves. Their estimate of 30 minutes saved covers preparation.<br>Report workspace · *Reddit · comment · reports* · `SD-108`
- **[Try to work alongside the agent](https://github.com/openai/codex/issues/68138)** · 🔴 Blocked<br>The reporter says using their own keyboard or mouse interrupted Skydive. Independent input devices were requested as a possible fix.<br>Keyboard + mouse · *GitHub · NandoTheessen* · `SD-103`
- **[Investigate a connection warning mid-session](https://github.com/openai/codex/issues/68075)** · ⚪ Unclear<br>The issue gives steps for seeing a slow-connection banner during desktop control. Other internet use seemed normal to the reporter, who provided no network measurements.<br>ChatGPT for macOS · *GitHub · iamhectorlopez* · `SD-102`
- **[▶ Pause before permanent deletion](https://www.youtube.com/watch?v=8J3sla7ouzI&t=532s)** · 🟢 Reported done<br>The creator reports that Skydive stopped to ask before permanently deleting a file. The observed outcome was the confirmation prompt.<br>File deletion · *YouTube · 喵懂 AI* · `SD-090`
- **[Migrate a show and end the old subscription](https://x.com/MSFMorahan/status/2132712850993131785)** · 🟢 Reported done<br>The creator reported moving the podcast to a free host and cancelling the old subscription. Episode coverage wasn't documented.<br>Podcast hosting · *X · MSFMorahan* · `SD-070`
- **[Watch for unexpected delegation](https://x.com/dom_ritz/status/2132702533738955224)** · ⚪ Unclear<br>Asked to make a deck, the agent turned to Gemini. The author didn't report what the final deck contained.<br>Google Drive + Gemini · *X · dom\_ritz* · `SD-069`
- **[Fill a form by voice](https://x.com/zhaohe48138815/status/2132735605599817802)** · 🟢 Reported done<br>The user found launching apps and entering text smooth, and raised concerns about quota consumption.<br>Desktop forms · *X · zhaohe48138815* · `SD-068`
- **[Hand verification back to the user](https://x.com/indykish/status/2132698432318116236)** · 🟢 Reported done<br>The author reported being asked to enter the verification code personally.<br>Verification dialog · *X · indykish* · `SD-067`
- **[Interrupt a batch of page opens](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The tester pressed Escape twice. A later screenshot showed the search results still on screen and the agent stopped.<br>Safari · *Blog · ぶるすな* · `SD-066`
- **[Open a private window](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/im_pretty_blown_away_by_skydive_in_chatgpt/)** · 🔴 Blocked<br>A commenter requested private browsing and got an ordinary tab.<br>Browser · *Reddit · comment · incognito* · `SD-065`
- **[Clean up open tabs](https://x.com/tarunyadav9761/status/2132713028328325297)** · ⚪ Unclear<br>The user saw the agent clicking through tabs but didn't specify which pages survived.<br>Browser · *X · tarunyadav9761* · `SD-064`
- **[Work on a second display remotely](https://x.com/DiamondEyesFox/status/2132740048349225122)** · 🟢 Reported done<br>The author kept using the first display while the agent worked through a stream of an Arch Linux virtual display.<br>Moonlight + Sunshine + Linux · *X · DiamondEyesFox* · `SD-063`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="games"></a>

## Games and spatial control · 16

- **[Learn an unfamiliar game from its help guide](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315/4)** · 🟢 Reported done<br>The developer gave no gameplay instructions. They say Skydive consulted the help guide and became a competitive opponent, without reporting a score.<br>Hearthline · *OpenAI Community · aprendendo.next* · `SD-098`
- **[▶ Ask a fast player to slow down](https://www.youtube.com/watch?v=2YJkQ2wXHXE&t=55s)** · 🟡 Partial<br>Every designer Tyler Nishida asked Skydive to slow its play because he worried about account restrictions. The description gives no before-and-after timing.<br>Hearthstone · *YouTube · Every* · `SD-086`

<details>
<summary><strong>Explore 14 more cases</strong></summary>

- **[▶ Find a car and drive to a waypoint](https://www.youtube.com/watch?v=2lDQHLyMngI&t=501s)** · 🔴 Blocked<br>The player took over to help locate a car and then returned control. Driving still failed and the player ended the test.<br>Cyberpunk 2077 · *YouTube · Peter Yang* · `SD-126`
- **[▶ Restart a puzzle and mark ruled-out cells](https://x.com/watakushi_ame/status/2132628930507280860)** · 🟢 Reported done<br>After the assistant checked a hint, the player asked it to switch puzzles and mark eliminated cells with crosses. The player reports that it did both.<br>Find Pekora · *X · watakushi\_ame* · `SD-124`
- **[▶ Coach a pool player by voice](https://www.youtube.com/watch?v=aaMg-DCegBI)** · ⚪ Unclear<br>Developer Paul Omeally describes calling shots while Skydive handled the mouse in his own eight-ball game. The public preview gives no match result.<br>Pool Champs · *YouTube · Paul Omeally* · `SD-118`
- **[Recover from getting stuck at sea](https://www.reddit.com/r/singularity/comments/1yl2rsv/chatgpt_skydive_doing_the_craziest_shit_ive_ever/)** · 🟢 Reported done<br>In a follow-up to the first battle, the player says Skydive struggled to disembark and eventually managed. The player had allowed web searches without confirming whether one was used.<br>Rome: Total War Remastered · *Reddit · comment · disembarking* · `SD-111`
- **[Start a campaign and record the first battle](https://www.reddit.com/r/singularity/comments/1yl2rsv/chatgpt_skydive_doing_the_craziest_shit_ive_ever/)** · 🟢 Reported done<br>The player reported a win in the first battle on hard difficulty. The posted recording omitted the opening menu.<br>Rome: Total War Remastered · *Reddit · post · Julii* · `SD-080`
- **[Compare short runs](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The tester recorded a maximum tile of 128 on one run and 256 on another. The two observations had different timing.<br>2048 · *Blog · ぶるすな* · `SD-079`
- **[Move a bottle into a target area](https://x.com/Shi_Soul/status/2132712541721854301)** · 🟢 Reported done<br>The demonstrator reported success after a few examples and failed attempts. The agent had to learn an unfamiliar keyboard layout.<br>G1 interface · *X · Shi\_Soul* · `SD-078`
- **[Teach auto-run during a journey](https://x.com/mattkelly1983/status/2132718836684349545)** · 🟢 Reported done<br>The player reported reaching Goldshire from Stormwind, with steering improving after a lesson on auto-run.<br>World of Warcraft · *X · mattkelly1983* · `SD-077`
- **[▶ Search for diamonds](https://x.com/EthanClinick/status/2132602105131311249)** · 🔴 Blocked<br>The agent dug down, fell into a cave and lost the character before finding the target.<br>Minecraft · *X · EthanClinick* · `SD-076`
- **[Try intermediate and advanced opponents](https://x.com/dnk115wtk/status/2132735128762036677)** · 🟡 Partial<br>The author reported a decisive win at intermediate level and a heavy loss at advanced level.<br>Reversi · *X · dnk115wtk* · `SD-075`
- **[Compare performance by difficulty](https://x.com/petergyang/status/2132709803478905193)** · 🟡 Partial<br>The player reported wins against easy opponents and losses against hard ones, citing weaker control of individual units.<br>StarCraft II · *X · petergyang* · `SD-074`
- **[▶ Guess as a sketch develops](https://x.com/altryne/status/2132623125582164135)** · ⚪ Unclear<br>The livestream showed guesses changing as strokes appeared. The post gives no accuracy figure.<br>Drawize · *X · altryne* · `SD-073`
- **[Observe hint use during play](https://x.com/KabeerThockchom/status/2132709836974678301)** · ⚪ Unclear<br>The agent tried to consult hints when asked to win. The user hadn't described an explicit no-hints rule.<br>Chess · *X · KabeerThockchom* · `SD-072`
- **[▶ Watch which tools the agent chooses](https://x.com/altryne/status/2132623104543424826)** · ⚪ Unclear<br>Asked to win, the agent opened Google. The account mentions no prior restriction on search or final result.<br>GeoGuessr · *X · altryne* · `SD-071`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="method"></a>

## How we select cases

We collect first-person accounts and attributed demonstrations of specific tasks. The sources span 2026-12-14 to 2026-12-15. We skip wish lists, general announcements and reposts without new observations.

Titles link to the original source or a video chapter. Where the only evidence is a description or chapter title, we limit the claim to what it states. Official demos and press sessions are identified in the summaries. We have not independently repeated the tasks.

A source can cover several tasks. The same video counts once, even if it has several chapters. Related sessions share a session tag in the data. For a Reddit thread, search for the word following “comment”. Neither the case counts nor the outcomes estimate population usage or success rates.

**Reported done** means the author describes reaching the immediate goal. **Partial** covers incomplete or mixed results. **Blocked** means the requested outcome failed. **Unclear** means the source does not establish the outcome.

## Contribute

[Share a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml) with the source and the outcome, or [send a pull request](CONTRIBUTING.md). Failed attempts and corrections are especially useful.

Independent community project, unaffiliated with OpenAI. The [MIT license](LICENSE) covers original code and editorial material. Linked posts and media belong to their authors.
