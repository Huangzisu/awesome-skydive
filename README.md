# ![Awesome Skydive](assets/awesome-skydive.svg)

**English** / [简体中文](README.zh-CN.md) · [Submit a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml) · [Get the data](data/cases.jsonl)

A community collection of [OpenAI Skydive](https://openai.com/index/meet-skydive/) use cases, demos and firsthand reports.

**[234 cases](#topics)** · **[93 videos](VIDEOS.md)** · **[17 reads](READING.md)** · [12 failures](#blocked) · [🤖 Robotics](#robotics)

<a name="realtime"></a>

## Demos where timing matters

| Live demo | What to watch for |
|---|---|
| **[🎙️ Catch “um”](https://x.com/altryne/status/2132623111292145728)**<br>X · 0:45 | It tags the wrong speaker first. Alex says it caught his “um” 13 minutes later, even after a game. |
| **[🎥 Live replies](https://x.com/altryne/status/2132623132573958642)**<br>X · 0:35 | A viewer doubts the demo works. Skydive spots that very comment and answers aloud through ElevenLabs. |
| **[✊ Keep score](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)**<br>MacStories report | At an OpenAI demo, two people play rock-paper-scissors on camera. Skydive overlays the score and explains each round. [DLO launch replay · 13:07](https://www.youtube.com/watch?v=1vI-rvDVx7o&t=787s) |
| **[🤖 Switch blocks](https://x.com/aravindr93/status/2132662449820336511)**<br>X · 1:56 | At 1:17 the simulated arm has the red block. The operator asks for yellow instead. Watch it put red back at 1:23 and add yellow to the tower by 1:43. |
| **[🎧 DJ duet](https://x.com/_julianschiavo/status/2132605618137727013)**<br>X · 2:50 | The DJ and Skydive share the decks. Watch the two waveforms and track names change as the music plays. |
| **[🎮 StarCraft II](https://www.youtube.com/watch?v=2lDQHLyMngI&t=40s)**<br>YT ↗ 0:40 | Peter Yang shows a win against the computer. He reports losses on hard difficulty and points to weak control of individual units. |

**[▶ Watch the guess change](https://x.com/altryne/status/2132623125582164135)**　At 0:08 it types *wine glass*. A few strokes later it tries *hourglass*. At 0:12 the game accepts it.

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/_julianschiavo/status/2132605618137727013" title="@_julianschiavo"><img src="https://pbs.twimg.com/amplify_video_thumb/2132605426957250560/img/d4ZSqeWYwNh5VgUa.jpg" alt="Mix a DJ set · @_julianschiavo" width="300"></a><br>
<a href="https://x.com/_julianschiavo/status/2132605618137727013" title="@_julianschiavo"><strong>▶ Mix a DJ set</strong></a><br>
<code>2:50</code> X
</td>
<td width="33%" valign="top">
<a href="https://x.com/CarolMonroe/status/2132719276532412538" title="@CarolMonroe"><img src="https://pbs.twimg.com/amplify_video_thumb/2132719019354370048/img/fbCzMZyI7XvYo-SC.jpg" alt="Make the cat more orange · @CarolMonroe" width="300"></a><br>
<a href="https://x.com/CarolMonroe/status/2132719276532412538" title="@CarolMonroe"><strong>▶ Make the cat more orange</strong></a><br>
<code>1:20</code> X
</td>
<td width="33%" valign="top">
<a href="https://x.com/ValsAI/status/2132614118645612799" title="@ValsAI"><img src="https://pbs.twimg.com/amplify_video_thumb/2132613603245359104/img/vj723uoH9dEhhKsa.jpg" alt="Improvise in Minecraft · @ValsAI" width="300"></a><br>
<a href="https://x.com/ValsAI/status/2132614118645612799" title="@ValsAI"><strong>▶ Improvise in Minecraft</strong></a><br>
<code>1:00</code> X
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=NrH3L3r-aTo&amp;t=10090s" title="Ray Fernando"><img src="https://i.ytimg.com/vi/NrH3L3r-aTo/mqdefault.jpg" alt="Rename a live stream · Ray Fernando" width="300"></a><br>
<a href="https://www.youtube.com/watch?v=NrH3L3r-aTo&amp;t=10090s" title="Ray Fernando"><strong>↗ Rename a live stream</strong></a><br>
<code>2:48:10</code>
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=2lDQHLyMngI&amp;t=40s" title="Peter Yang"><img src="https://i.ytimg.com/vi/2lDQHLyMngI/mqdefault.jpg" alt="Play StarCraft II · Peter Yang" width="300"></a><br>
<a href="https://www.youtube.com/watch?v=2lDQHLyMngI&amp;t=40s" title="Peter Yang"><strong>↗ Play StarCraft II</strong></a><br>
<code>0:40</code>
</td>
<td width="33%" valign="top">
<a href="https://www.youtube.com/watch?v=1vI-rvDVx7o&amp;t=2996s" title="DLO Brands"><img src="https://i.ytimg.com/vi/1vI-rvDVx7o/mqdefault.jpg" alt="Ask for a draft first · DLO Brands" width="300"></a><br>
<a href="https://www.youtube.com/watch?v=1vI-rvDVx7o&amp;t=2996s" title="DLO Brands"><strong>↗ Ask for a draft first</strong></a><br>
<code>49:56</code>
</td>
</tr>
</table>

↗ opens a YouTube chapter · [Three short clips](VIDEOS.md#moments) · [All videos](VIDEOS.md)

<a name="cua"></a>

## What changed since OpenAI’s first CUA?

OpenAI’s [original computer-using agent](https://openai.com/index/computer-using-agent/) worked from successive screenshots. [Skydive](https://openai.com/index/meet-skydive/) keeps receiving desktop video and speech while it acts. Watch what happens when the next instruction depends on what just appeared.

- **Change your mind.** [Carol compares two photos](https://x.com/CarolMonroe/status/2132719276532412538) and says her cat is more orange. At 0:20, watch the color mixer.
- **Follow the speaker.** [An ElevenLabs narration plays](https://x.com/altryne/status/2132623139884654826). Watch the blue arrow at 0:17 and the green one at 0:20.
- **Find the limit.** [Moving obstacles](https://x.com/sir_lemmings/status/2132713458151903379) keep coming. At 1:06 the counter shows five failures on level one.

[OpenAI tested GPT‑6.1 Terra in both interfaces](https://openai.com/index/meet-skydive/). An OSWorld 2.1 task took about 11 minutes with the existing ChatGPT computer use feature and 2 with Skydive, at similar accuracy. The 17× figure measures time to react and click on the Default tier.

### From the community

- [A reporter sets a live challenge](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/) · MacStories · Federico Viticci
- [Which jobs benefit from staying at the keyboard?](https://notes.nicolasdeville.com/ai/skydive/) · Nic’s notes · Nicolas Deville
- [A Twitch stream and a microphone in one input](https://github.com/OnlyTerp/skydive-audio-routing) · OnlyTerp · GitHub

[Browse all 17 articles and guides →](READING.md)

<a name="topics"></a>

## Browse by task

| Interact and create | Research and control |
|---|---|
| [Live monitoring](#live) · 13 | [Research and verification](#research) · 15 |
| [🤖 Robotics & Embodied AI](#robotics) · 11 | [Data analysis](#data) · 14 |
| [On-screen guidance](#guidance) · 12 | [Development and testing](#development) · 18 |
| [Design and diagrams](#design) · 32 | [Desktop workflows](#desktop) · 27 |
| [Audio and video](#media) · 24 | [Games and spatial control](#games) · 40 |
| [Office and communication](#office) · 28 | [How we select cases](#method) |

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
- **[▶ Cross a field of moving dots](https://x.com/sir_lemmings/status/2132713458151903379)** · The task is to steer the red square between moving obstacles. The failure count reaches five by 1:06. The creator says the agent never cleared level one. · *X · sir\_lemmings*
- **[Keep up with a moving snake](https://x.com/a_uselis/status/2132728311348330811)** · In the same post the author says Skydive could not keep up with Snake in real time. The attached footage shows Sudoku, so the Snake result rests on the written account. · *X · a\_uselis*
- **[Type in Skydive over a full-screen app](https://github.com/openai/codex/issues/68142)** · The reporter says the input candidate panel disappeared in full screen and returned after exiting. The issue names the tested macOS and Skydive builds. · *GitHub · zherunliu*
- **[Keep up with a fast browser game](https://www.reddit.com/r/singularity/comments/1ykzqc1/comment/19u4r7b9exyub/)** · A tester said Snake.io moved too fast for the agent and that it could barely play Minecraft. No recording or details were shared. · *Reddit · topical\_soup*
- **[Text a group of clients](https://www.reddit.com/r/ChatGPT/comments/1yl6mb1/questions_about_skydive/)** · Asked to send texts to several clients, the agent moved quickly through tabs and messages and seemed to write each one. None were actually sent, and the user found the drafts hasty. · *Reddit · Bubbly\_Sort849*

<a name="live"></a>

## Live monitoring · 13

- **[▶ Point along with a narration](https://x.com/altryne/status/2132623139884654826)** · 🟢 Reported done<br>ElevenLabs reads the explanation. Watch the blue arrow mark the earlier models around 0:17, then a green arrow point to Skydive at 0:20.<br>ElevenLabs + browser · *X · altryne* · `SD-002`
- **[Keep score as two people play](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>At the same OpenAI briefing, the reporter saw Skydive score rock-paper-scissors over a live camera feed and overlay explanations on each round.<br>Photo Booth · *MacStories · Federico Viticci* · `SD-113`

<details>
<summary><strong>Explore 11 more cases</strong></summary>

- **[Capture a red sail and a whale tail together](https://www.xiaohongshu.com/explore/6b20dad500000000130076e0)** · 🟢 Reported done<br>Across three rounds with 24 images, the author reports that Skydive caught all six matches with no extra shots. The fastest round changed images every 1.8 seconds.<br>Browser photo game · *Xiaohongshu · AI拯救打工人（幻觉版）* · `SD-222`
- **[▶ Take a screenshot on an OK sign](https://www.youtube.com/watch?v=xnoo6TJWm2Q&t=318s)** · 🟢 Reported done<br>The agent waited for the author to make an OK sign to the webcam, then captured that frame. When asked about the mirrored text behind him, it read the main phrase but said the smaller text was too small.<br>Camera + screenshot tool · *YouTube · AI超元域* · `SD-209`
- **[Diagram a spoken explanation as it unfolds](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/)** · 🟢 Reported done<br>TechCrunch’s Tim Fernholz describes the OpenAI presenters explaining the product while Skydive drew a diagram of their explanation. No independent lag measurement was given.<br>Flowchart · *TechCrunch · Tim Fernholz* · `SD-170`
- **[▶ Rename a broadcast while it is still live](https://www.youtube.com/watch?v=NrH3L3r-aTo&t=10090s)** · 🟢 Reported done<br>Ray Fernando’s stream was already underway when he got Skydive. His chapter notes record the title change at 2:48:10.<br>Livestream dashboard · *YouTube · Ray Fernando* · `SD-159`
- **[▶ Follow a playful request on a call](https://x.com/altryne/status/2132623147262472317)** · 🟡 Partial<br>The hosts asked Skydive to choose a participant and then explain the choice. Around 0:13 the overlay circles Alex’s name. The clip does not establish the reasoning.<br>Video call · *X · altryne* · `SD-146`
- **[▶ Mix a live stream with a microphone](https://x.com/OnlyTerp/status/2132732334587662343)** · 🟢 Reported done<br>OnlyTerp used OBS and BlackHole to feed the stream and their voice into one input. Distinguishing two overlapping speakers was left for a later test.<br>Twitch + OBS + BlackHole · *X · OnlyTerp* · `SD-131`
- **[Revise an email as it is dictated](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>The reporter watched the OpenAI presenter continue talking while Skydive opened a draft, filled the recipient and revised the body. No delivery confirmation was described.<br>Gmail · *MacStories · Federico Viticci* · `SD-116`
- **[Handle a bystander's voice](https://x.com/NosuKeno123/status/2132740056876241232)** · 🟡 Partial<br>A colleague's session reacted to the author's voice. The post describes no subsequent message being sent.<br>Shared workspace · *X · NosuKeno123* · `SD-005`
- **[Check a live question against last quarter](https://x.com/jukan05/status/2132693832068386900)** · 🟢 Reported done<br>During an Oracle call, the user asked whether the same question had come up on the previous call.<br>Earnings call + transcripts · *X · jukan05* · `SD-004`
- **[▶ Answer a viewer aloud](https://x.com/altryne/status/2132623132573958642)** · 🟢 Reported done<br>A viewer doubted the demo was working. The agent spotted the comment and answered it through a speech synthesizer.<br>Live chat + ElevenLabs · *X · altryne* · `SD-003`
- **[▶ Tag a speaker's filler words](https://x.com/altryne/status/2132623111292145728)** · 🟡 Partial<br>The first label landed on the wrong person. After a game and a conversation, the agent caught the original speaker saying “um” again.<br>Video calls · *X · altryne* · `SD-001`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="robotics"></a>

## 🤖 Robotics & Embodied AI · 11

<table>
<tr>
<td width="33%" valign="top">
<a href="https://x.com/nikhilabm/status/2132725993974743377" title="@nikhilabm"><img src="https://pbs.twimg.com/amplify_video_thumb/2132725800466280448/img/_cQFP7l9UsDveGau.jpg" alt="Pack a gift box · @nikhilabm" width="300"></a><br>
<a href="https://x.com/nikhilabm/status/2132725993974743377" title="@nikhilabm"><strong>▶ Pack a gift box</strong></a><br>
<code>2:00</code> X · Real robots
</td>
<td width="33%" valign="top">
<a href="https://x.com/aravindr93/status/2132662449820336511" title="@aravindr93"><img src="https://pbs.twimg.com/amplify_video_thumb/2132662273659539456/img/kMQVcTLRrQF3yRQo.jpg" alt="Switch to yellow · @aravindr93" width="300"></a><br>
<a href="https://x.com/aravindr93/status/2132662449820336511" title="@aravindr93"><strong>▶ Switch to yellow</strong></a><br>
<code>1:56</code> X · Simulation
</td>
<td width="33%" valign="top">
<a href="https://x.com/YusenTheBot/status/2132692381476753865" title="@YusenTheBot"><img src="https://pbs.twimg.com/amplify_video_thumb/2132691009842941952/img/klsT4dNJxVJTxLGY.jpg" alt="Retry a failed boot · @YusenTheBot" width="300"></a><br>
<a href="https://x.com/YusenTheBot/status/2132692381476753865" title="@YusenTheBot"><strong>▶ Retry a failed boot</strong></a><br>
<code>1:00</code> X · Simulation
</td>
</tr>
</table>

### Real robots · 3

- **[▶ Pack a Christmas gift box with two arms](https://x.com/nikhilabm/status/2132725993974743377)** · 🟢 Reported done<br>At 0:53 a wrist camera shows candy just ahead of the gripper. At 1:44 the arms reach for the lid. By 1:58 the lid is on the box. Nikhil Abraham says Skydive corrected a mistake along the way.<br>Dual-arm robot · *X · nikhilabm* · `SD-226`
- **[▶ Drop an orange block into a cardboard box](https://x.com/joshgruenstein/status/2132690652102037679)** · 🟢 Reported done<br>Four camera views share a screen with the arm controls. At 1:04 the gripper holds the block over the box. In the last second it opens and the block lands inside. Josh Gruenstein describes this as the first attempt at normal speed.<br>Sonny · 6-DOF control · *X · joshgruenstein* · `SD-219`
- **[▶ Draw an elephant’s trunk on paper](https://x.com/runtimesi/status/2132733325467082883)** · 🟢 Reported done<br>At 0:16 a caption describes a correction after feedback. Two outlines are visible by 0:30. Runtime reports a 106-second run. Part of this 32-second edit plays at 50×.<br>Runtime · robot arm · *X · runtimesi* · `SD-227`

### Simulation · 8

- **[▶ Switch from red to yellow mid-grasp](https://x.com/aravindr93/status/2132662449820336511)** · 🟢 Reported done<br>At 1:17 the operator asks for yellow while the arm is holding red. It puts red down at 1:23. By 1:43 yellow is on the tower. The author says voice exchanges play at normal speed and other footage at 2×.<br>Panda Bench · *X · aravindr93* · `SD-228`
- **[▶ Recover from a failed server boot](https://x.com/YusenTheBot/status/2132692381476753865)** · 🟢 Reported done<br>The simulator offers preset assembly actions. At 0:50 the power-on test flags a disconnected lead. Both connections register at 0:54. At 0:59 all 17 checks pass and the GPU is online.<br>Robot Use · Server assembly · *X · YusenTheBot* · `SD-229`
- **[Carry a bottle to the green platform](https://x.com/Shi_Soul/status/2132712541721854301)** · [▶ Clip 2](https://x.com/Shi_Soul/status/2132712395860762666) · 🟢 Reported done<br>The simulated G1 grips the red bottle at 0:24. At 1:06 the bottle stands upright on the green platform. The author mentions giving examples and several failed attempts. Separate controllers handle walking and hand motion.<br>Unitree G1 · *X · Shi\_Soul* · `SD-078`

<details>
<summary><strong>Explore 5 more cases</strong></summary>

- **[▶ Pack the brick first, then the ball](https://x.com/DJiafei/status/2132760093397492181)** · 🟢 Reported done<br>The task specifies the order. The left gripper carries the brick at 1:12. At 2:21 one item is in the box and the other gripper holds the ball. At 2:40 the simulator shows 2/2 and marks the task complete.<br>MolmoAct2 · YAM · *X · DJiafei* · `SD-230`
- **[▶ Stack green on red](https://x.com/PLUS_W8VE/status/2132810554477867477)** · Clip 1 · 🟢 Reported done<br>The right arm lifts the green block and aligns it over the red one at 1:03. RoboTwin confirms the stack in the final frame. The author also reports failed attempts.<br>RoboTwin 2.0 · *X · PLUS\_W8VE* · `SD-231`
- **[▶ Center a cup on a coaster](https://x.com/PLUS_W8VE/status/2132810554477867477)** · Clip 2 · 🟢 Reported done<br>The front view shows the cup hovering above the coaster at 1:18. It touches down at 1:26. RoboTwin confirms placement at 1:28.<br>RoboTwin 2.0 · *X · PLUS\_W8VE* · `SD-232`
- **[▶ Open a drawer and put a cube inside](https://x.com/PLUS_W8VE/status/2132810554477867477)** · Clip 3 · 🟡 Partial<br>One arm opens the drawer by 0:33. At 0:49 the cube is still outside. The clip ends with time left on the clock.<br>RoboTwin 2.0 · *X · PLUS\_W8VE* · `SD-233`
- **[▶ Sort cylinders into the brown tray](https://x.com/aravindr93/status/2132662449820336511)** · 🟡 Partial<br>At 0:17 the tray already holds a purple cylinder. The arm places an orange one at 0:48. The request switches to stacking at 0:52 without a final count of the cylinders.<br>Panda Bench · *X · aravindr93* · `SD-234`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md#robotics)

<a name="guidance"></a>

## On-screen guidance · 12

- **[Show where to switch to dark mode](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The agent circled the control, added an arrow and left the Mac in light mode.<br>System Settings · *Blog · ぶるすな* · `SD-006`
- **[Try to follow the session with a screen reader](https://www.reddit.com/r/ChatGPT/comments/1ykxdpf/skydive_could_be_openais_biggest_breakthrough_for/)** · 🔴 Blocked<br>One commenter tested spoken feedback and reported hearing no reply and being unable to use VoiceOver with it. The post does not identify a specific build or configuration.<br>VoiceOver · *Reddit · comment · VoiceOver* · `SD-109`

<details>
<summary><strong>Explore 10 more cases</strong></summary>

- **[Point out a button and leave the click to the user](https://www.xiaohongshu.com/explore/6b20dad500000000130076e0)** · 🟢 Reported done<br>The author asked to do the clicking. Skydive circled the requested button on screen. The post does not identify the app or the button.<br>On-screen annotations · *Xiaohongshu · AI拯救打工人（幻觉版）* · `SD-223`
- **[▶ Translate a website and mark key points on screen](https://www.youtube.com/watch?v=w_qSAdzX8Xw&t=845s)** · 🟢 Reported done<br>The creator had the agent translate a product website with a browser extension, then draw highlights on the screen to mark the key points.<br>Browser translation extension + screen annotations · *YouTube · NiceKate AI* · `SD-214`
- **[▶ Decorate an on-screen note with stars](https://www.youtube.com/watch?v=N3xrBrjz9Ck&t=471s)** · ⚪ Unclear<br>During a morning livestream, the host asked for an "article unsaved" note on screen, then for blue text, a frame and stars. She also asked it to make the note blink and noted a problem when she moved the screen herself.<br>Screen annotations + TextEdit · *YouTube · カレーちゃんのAI道場【切り抜き】* · `SD-204`
- **[Find where to change a Siri shortcut](https://bsky.app/profile/cee.wtf/post/3n4osvfy5s22v)** · 🟢 Reported done<br>The author watched the agent move quickly through several accessibility settings and work out how to change the Siri shortcut in about 30 seconds.<br>macOS Accessibility settings + Siri · *Bluesky · cee.wtf* · `SD-186`
- **[▶ Ask the agent to build a speaking voice](https://www.youtube.com/watch?v=xPQhHj4Gprw&t=696s)** · 🟢 Reported done<br>During a livestream Max Blade asked for speech output at 11:36 and reports hearing it at 17:14. The creator built an add-on during the session.<br>Speech output · *YouTube · Max Blade* · `SD-152`
- **[▶ Read on-screen replies aloud](https://x.com/BenjaminBadejo/status/2132640651036512478)** · 🟡 Partial<br>Benjamin Badejo built a separate reader for Skydive’s visible replies. The author reports a later fix for a bug present in this recording.<br>Skydive Speech · *X · BenjaminBadejo* · `SD-140`
- **[▶ Mark key price levels by voice](https://x.com/manan_0308/status/2132683311378247786)** · 🟢 Reported done<br>The user had the agent annotate an NVIDIA chart embedded in a post.<br>X + chart · *X · manan\_0308* · `SD-010`
- **[Highlight what matters in a chart](https://x.com/jukan05/status/2132693832068386900)** · 🟢 Reported done<br>The agent marked points of interest directly on a chart from an analyst report.<br>Research chart · *X · jukan05* · `SD-009`
- **[▶ Learn how gradients work](https://x.com/helloitsaustin/status/2132560653336670636)** · ⚪ Unclear<br>The user requested a walkthrough. The post leaves open whether they could repeat the steps independently.<br>Figma · *X · helloitsaustin* · `SD-008`
- **[Navigate a page in another language](https://x.com/miyayu_jp/status/2132724754104955261)** · 🟢 Reported done<br>A Japanese speaker used on-screen arrows to understand an English site's current state and where to go next.<br>Browser · *X · miyayu\_jp* · `SD-007`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="design"></a>

## Design and diagrams · 32

- **[▶ Correct the color of a cat mid-edit](https://x.com/CarolMonroe/status/2132719276532412538)** · 🟢 Reported done<br>Comparing the two photos, Carol says her cat looks more orange in real life. At 0:20 the orange channel is on screen. She then checks a second photo.<br>Lightroom · *X · CarolMonroe* · `SD-128`
- **[▶ Change the brief before approving a design](https://www.youtube.com/watch?v=1vI-rvDVx7o&t=2996s)** · 🟡 Partial<br>DLO Brands starts the clock at 47:38, asks to see a concept first at 49:56 and approves it at 51:12. The presenter asks for revisions at 56:12 and describes taking over parts of the task.<br>Adobe Illustrator · *YouTube · DLO Brands* · `SD-147`

<details>
<summary><strong>Explore 30 more cases</strong></summary>

- **[Change only the right-hand cover](https://www.xiaohongshu.com/explore/6b20dad500000000130076e0)** · 🟢 Reported done<br>Two covers had the same title in the mobile preview. The author says Skydive retitled the right one, restored its orange background and reduced the font size from 150 to 120. The left cover stayed unchanged.<br>Cover editor · *Xiaohongshu · AI拯救打工人（幻觉版）* · `SD-221`
- **[Add a smile to just one porthole](https://www.xiaohongshu.com/explore/6b20dad500000000130076e0)** · 🟢 Reported done<br>Skydive used an existing highlight as one eye. The author compared the two submarine drawings and found all 1,314 changed pixels inside the middle porthole.<br>Browser drawing canvas · *Xiaohongshu · AI拯救打工人（幻觉版）* · `SD-220`
- **[▶ Paint a dog without AI tools](https://www.youtube.com/watch?v=SHD-oLTA5EY&t=10s)** · 🟡 Partial<br>Told not to use AI, the agent made a square Photoshop canvas and painted a golden retriever with the brush tool. The creator called the dog rough, then had it save, reopen and close the file.<br>Photoshop · *YouTube · Harrison Painter* · `SD-212`
- **[▶ Draw Sam Altman and revise while drawing](https://www.youtube.com/watch?v=0Wa6txiaHvY&t=342s)** · 🟢 Reported done<br>The creator had the agent draw Sam Altman by hand and gave corrections while the drawing was still in progress.<br>Drawing app · *YouTube · 旁白君 AI 实验室* · `SD-211`
- **[▶ Draw a scene with three requests at once](https://www.youtube.com/watch?v=v3l6L27cjy8&t=120s)** · 🟡 Partial<br>Asked for two houses, a tree and a river, the agent drew the tree and river but needed a reminder for the houses. The creator then added a meteor and kept the 1:48 real-time recording, including two network stalls.<br>On-screen drawing · *YouTube · pointer pointer* · `SD-206`
- **[▶ Make a postcard from calligraphy and an old photo](https://www.youtube.com/watch?v=qQ_fy13uMpI&t=1256s)** · 🟢 Reported done<br>Working step by step, the agent pulled calligraphy and a childhood photo from Google Photos and cut out the lettering and seal in Affinity. It added a gradient, repaired spots on the old photo, compared layouts and exported a PNG.<br>Google Photos + Affinity · *YouTube · じゅりん│AIビジネス活用塾* · `SD-205`
- **[Model a pet cat from a photo](https://www.bilibili.com/video/BV1GdUczeEYm)** · 🟡 Partial<br>The agent found the author's cat in Photos and drew it in Freeform, then built a 3D model in Blender with fur and blue eyes. Its own note said the head still looked cartoonish and fell short of the photo.<br>Photos + Freeform + Blender · *Bilibili · 酒念你么* · `SD-195`
- **[Simulate an image sensor pixel array](https://www.bilibili.com/video/BV1eLUAzzEhj)** · 🟢 Reported done<br>From one prompt, the agent downloaded LTspice and built a simplified 4×4 pixel array. It ran simulations and compared column outputs under different light currents. The team stresses that this was an idealized model, not a validated chip design.<br>LTspice + Final Cut Pro · *Bilibili · 6霉硬币CUJOH* · `SD-191`
- **[Add a Santa hat to a hand-drawn cat](https://bsky.app/profile/gluonspring.bsky.social/post/3n4oynnnppk27)** · 🟢 Reported done<br>The author drew on an iPad, and the sketch synced to Freeform on the Mac. The agent picked out the new cat on a busy board, named it and drew a Santa hat on it.<br>Freeform (iPad + Mac) · *Bluesky · gluonspring.bsky.social* · `SD-183`
- **[Restore a cutout's missing legs](https://www.v2ex.com/t/1264890)** · 🟢 Reported done<br>The agent fetched an installer over AirDrop and set up Photoshop. It then cut out a portrait. When the Photoshop repair fell short, it switched to ChatGPT image editing and brought the result back to save.<br>AirDrop + Photoshop + ChatGPT image editing · *V2EX · JimLee0921* · `SD-172`
- **[Set the drawn clock to the current time](https://www.techradar.com/ai-platforms-assistants/openais-skydive-is-so-much-more-than-voice-control-for-your-mac-and-its-demo-nearly-brought-me-to-tears)** · 🟢 Reported done<br>In OpenAI’s launch demonstration an engineer asks for a clock displaying the current time. Lance Ulanoff reports seeing the Illustrator result. Continuous ticking was not established.<br>Adobe Illustrator · *TechRadar · Lance Ulanoff* · `SD-169`
- **[Get unstuck on an Illustrator layer](https://www.reddit.com/r/OpenAI/comments/1ykvcc8/meet_skydive_use_your_computer_at_the_speed_of/)** · 🟢 Reported done<br>A commenter says Skydive resolved a layer issue that had interrupted their work. They do not identify the setting or steps involved.<br>Adobe Illustrator · *Reddit · comment · Illustrator* · `SD-166`
- **[▶ Draw a banana in a cowboy hat](https://www.youtube.com/watch?v=HsvhH4tyEyQ&t=168s)** · ⚪ Unclear<br>The author starts with a freehand sketch and switches to drawing a sports logo from memory at 6:25. The description provides no comparison with a reference.<br>Freehand drawing · *YouTube · Matt Johnston* · `SD-156`
- **[▶ Sculpt and texture a penguin](https://www.youtube.com/watch?v=HsvhH4tyEyQ&t=964s)** · 🟢 Reported done<br>The creator launches Blender, then shows sculpting and texturing at 16× playback before revealing the result. The edit cannot establish real-time sculpting speed.<br>Blender · *YouTube · Matt Johnston* · `SD-155`
- **[▶ Redraw a profile picture from a reference](https://www.youtube.com/watch?v=p-o3cCNQhPc)** · ⚪ Unclear<br>The creator asks for a pixel-for-pixel copy and compares it with the source at 1:51. The description does not establish an exact match.<br>Profile photo · *YouTube · Lennox Saint* · `SD-149`
- **[▶ Sort model icons by feel](https://x.com/Angaisb_/status/2132649080178233367)** · 🟢 Reported done<br>The creator asked for a subjective ranking. The icons move between rows. The author explicitly cut thinking pauses from this 17-second edit.<br>Tier list · *X · Angaisb\_* · `SD-145`
- **[▶ Sketch a talk as the speaker dictates](https://x.com/oguzsai/status/2132606925095252092)** · 🟢 Reported done<br>One side carries a transcript, the other diagrams the speaker’s points. The creator says the later handoff to Codex for editing and ElevenLabs for narration happened after recording stopped.<br>Canvas + Codex + ElevenLabs · *X · oguzsai* · `SD-135`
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
- **[Design a pantry drawer](https://x.com/phorne96/status/2132700324087603483)** · 🟢 Reported done<br>From measurements, the user got a model, a wood cut list and a hardware list. Physical fit remains unverified.<br>FreeCAD · *X · phorne96* · `SD-013`
- **[Revise slides while they are being built](https://x.com/nicekate8888/status/2132674477700071797)** · [▶ Watch](https://www.youtube.com/watch?v=w_qSAdzX8Xw&t=84s) · 🟢 Reported done<br>The user rejected a dark theme, requested another revision and had a generated image inserted into the deck.<br>Keynote + ChatGPT · *X · nicekate8888* · `SD-012`
- **[Change your mind mid-edit](https://x.com/mocchalera/status/2132645852724469818)** · 🟢 Reported done<br>The user asked to enlarge an object, redirected the edit to the one on the right, then requested an undo.<br>Photoshop · *X · mocchalera* · `SD-011`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="media"></a>

## Audio and video · 24

- **[▶ Share a DJ set with Skydive](https://x.com/_julianschiavo/status/2132605618137727013)** · 🟢 Reported done<br>The DJ plays alongside Skydive. Watch both waveforms and the track labels as the mix changes. The clip gives no measure of beat alignment.<br>DJ decks · *X · \_julianschiavo* · `SD-127`
- **[▶ Build a beat without touching the piano roll](https://x.com/jadenarthurgray/status/2132615112842436676)** · 🟡 Partial<br>The musician tried arranging a beat by voice. They found it slower than playing by hand because they struggled to name moves they usually make by ear.<br>FL Studio · *X · jadenarthurgray* · `SD-136`

<details>
<summary><strong>Explore 22 more cases</strong></summary>

- **[Record and trim the benchmark demo](https://www.xiaohongshu.com/explore/6b20e051000000000d00574b)** · 🟢 Reported done<br>Rain. says Skydive also recorded and trimmed the 47-second demo. The post does not name the editor.<br>Screen recording + video editing · *Xiaohongshu · Rain.* · `SD-218`
- **[▶ Add matching affiliate links to video drafts](https://www.youtube.com/watch?v=dRMOgEB-HiA&t=222s)** · 🟢 Reported done<br>The creator used the agent on his real review workflow: find the right channel, open draft product reviews, match each product on Amazon and paste affiliate links. It also updated titles and descriptions, with sign-ins, course corrections and approvals visible.<br>YouTube Studio + Amazon · *YouTube · WhatAboutSaaS* · `SD-207`
- **[▶ End the video by stopping OBS](https://www.youtube.com/watch?v=mldRfElO4dA&t=126s)** · 🟢 Reported done<br>At the end of a day-one test video, the creator handed it the closing. It delivered a message to viewers, opened OBS and stopped the recording.<br>OBS · *YouTube · Terp Tech* · `SD-201`
- **[Record, trim and post a video](https://www.reddit.com/r/OpenAI/comments/1yl11q4/skydive_made_this_video_trimmed_it_shortened_it/)** · 🟢 Reported done<br>By voice, the agent started a screen recording, recorded the user's voice in Logic Pro, trimmed the clip, and posted it to Reddit with a title. The posted video is the result.<br>Screen recording + Logic Pro + Safari + Reddit · *Reddit · py-net* · `SD-178`
- **[Help mix a song](https://www.reddit.com/r/singularity/comments/1yl2rsv/comment/19u5bczrwvshv/)** · ⚪ Unclear<br>A commenter used the agent to help mix a track in Logic Pro and was enthusiastic. Which mixing steps it handled, and the result, aren't described.<br>Logic Pro · *Reddit · Imaginary\_Hedgehog39* · `SD-175`
- **[▶ Reorder clips in a live edit](https://www.youtube.com/watch?v=XiEGjUuuzh8&t=239s)** · ⚪ Unclear<br>Brock Mesarich asks Skydive to move clips on a CapCut timeline. The creator lists this as a live test and gives no export result.<br>CapCut · *YouTube · Brock Mesarich* · `SD-157`
- **[▶ Move the mouse during a video edit](https://www.youtube.com/watch?v=p-o3cCNQhPc&t=449s)** · 🟡 Partial<br>Lennox Saint starts the edit at 6:52, moves the mouse at 7:29 and resumes at 8:58. The chapter list includes feedback and a second export. It gives no final quality check.<br>DaVinci Resolve · *YouTube · Lennox Saint* · `SD-148`
- **[Find a frame by a visual detail](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>In the press demo, Skydive scrubbed through a video for a person in sunglasses, then continued looking for a clearer frame before stopping.<br>QuickTime Player · *MacStories · Federico Viticci* · `SD-114`
- **[Browse videos hands-free](https://www.reddit.com/r/OpenAI/comments/1yl6idp/comment/19u559g5hmxvp/)** · 🟢 Reported done<br>The commenter reports using Skydive to scroll through online videos while their hands are occupied. They give no playback or search details.<br>Web video · *Reddit · YakAcceptable5635* · `SD-106`
- **[▶ Return to hands-free video editing](https://www.youtube.com/watch?v=HyCI00V-rDA)** · 🟢 Reported done<br>In OpenAI’s own film, Steve Way tries editing by voice with filmmaker Danny Kurtzman. The film documents their experience and gives no editing speed comparison.<br>Premiere Pro · *YouTube · OpenAI* · `SD-097`
- **[▶ Time an arrow to a specific scene](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=1074s)** · 🟢 Reported done<br>The presenter adjusted an arrow’s size, angle and duration, then applied explanatory speech bubbles to more than one scene.<br>Filmora · *YouTube · AI共創イノベーション* · `SD-095`
- **[▶ Cut silence and add chapter titles](https://www.youtube.com/watch?v=TJ3qG4S9fY0&t=613s)** · 🟡 Partial<br>The walkthrough covers removing silence, styling the opening title and adding headings and transitions. It does not document a final export.<br>Filmora · *YouTube · AI共創イノベーション* · `SD-094`
- **[▶ Play Christmas songs and enlarge the lyrics](https://www.youtube.com/watch?v=dR-TKhsj-Cw)** · ⚪ Unclear<br>After scheduling a ski trip, the creator asked for Christmas classics and a larger lyrics view. The timing reported for the calendar applies only to that earlier step.<br>Spotify · *YouTube · 學習玩家😊樂尼老師* · `SD-092`
- **[▶ Trim six seconds from a video copy](https://www.youtube.com/watch?v=91J8-553lLk&t=369s)** · 🟡 Partial<br>Skydive trimmed and played a duplicate. A later export attempted by Codex drew a compatibility error from QuickTime.<br>QuickTime Player · *YouTube · Beau Johnson* · `SD-083`
- **[▶ Turn a comparison into a video](https://x.com/ytaro_re/status/2132637634711421017)** · 🟢 Reported done<br>The author compared heights from several sites, edited the research process into a video and posted about it.<br>Browser + Premiere Pro + X · *X · ytaro\_re* · `SD-028`
- **[▶ Change tempo mid-song](https://x.com/altryne/status/2132623118292443409)** · ⚪ Unclear<br>At 0:20 Peter calls for a faster tempo mid-song. The post gives no measurement of the change in tempo.<br>Virtual piano · *X · altryne* · `SD-027`
- **[▶ Start a music track](https://x.com/davenotik/status/2132613836007981367)** · 🟡 Partial<br>The agent opened Live and began working on a track. The post stops there.<br>Ableton Live · *X · davenotik* · `SD-026`
- **[Edit an existing video](https://x.com/HarrisonPainter/status/2132648032617320547)** · [▶ Watch](https://www.youtube.com/watch?v=SHD-oLTA5EY&t=87s) · 🟢 Reported done<br>The creator reported editing a personal video with a few voice instructions. The exact cuts are unspecified.<br>DaVinci Resolve · *X · HarrisonPainter* · `SD-025`
- **[▶ Edit a screen recording by voice](https://x.com/KCG3D/status/2132619506459787302)** · 🟢 Reported done<br>The creator reported editing the full video by voice across two apps and noted some imperfections.<br>Screen Studio + Premiere Pro · *X · KCG3D* · `SD-024`
- **[▶ Prepare a video upload](https://x.com/danielvoTech/status/2132723418479067563)** · ⚪ Unclear<br>The creator tried uploading and setting the title, description and thumbnail. Publication status is unclear.<br>YouTube Studio · *X · danielvoTech* · `SD-023`
- **[▶ Turn a phone recording into a tutorial](https://x.com/jkubicki/status/2132604862269378727)** · 🟢 Reported done<br>The author filmed the screen with a phone, then had the agent add screenshots and text overlays in iMovie.<br>iPhone + iMovie · *X · jkubicki* · `SD-022`
- **[▶ Cut B-roll into an existing project](https://x.com/Ishansharma7390/status/2132717848091132293)** · 🟢 Reported done<br>The agent picked clips from Downloads, imported them, made cuts and exported a video.<br>Final Cut Pro · *X · Ishansharma7390* · `SD-021`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="office"></a>

## Office and communication · 28

- **[Turn spoken hours into signed timesheets](https://www.reddit.com/r/OpenAI/comments/1yl2aei/comment/19u4wa92r5n43/)** · 🟢 Reported done<br>The commenter dictated hours across two weeks. Skydive reportedly reused the prior workbook and file naming convention, filled and signed the sheets, and drafted the usual email. The user pressed Tab to approve sending.<br>Excel + email · *Reddit · britjumper* · `SD-104`
- **[▶ Turn minutes into follow-up work](https://x.com/shota7180/status/2132650935478628674)** · 🟢 Reported done<br>The agent pulled decisions and deadlines from the minutes, drafted an email and added the next meeting to the calendar.<br>Word + Gmail + Google Calendar · *X · shota7180* · `SD-029`

<details>
<summary><strong>Explore 26 more cases</strong></summary>

- **[Build slides to explain JEPA](https://www.xiaohongshu.com/explore/6b20d460000000000401b6c6)** · 🟢 Reported done<br>Zager reported getting a deck quickly but found the slides too plain. The post does not assess the accuracy of the explanation.<br>Presentation editor · *Xiaohongshu · Zager* · `SD-224`
- **[▶ Take a test labeled "AI-resistant"](https://www.youtube.com/watch?v=fcrek1lgrFI&t=641s)** · ⚪ Unclear<br>After spotting an "AI-resistant" label on an office test, the creator had the agent take that test. The available description does not report the score or whether it passed.<br>Online test · *YouTube · Avenox* · `SD-208`
- **[▶ Write a blog post while redesigning slides](https://www.youtube.com/watch?v=tTJOMX8Z2hs&t=350s)** · 🟢 Reported done<br>The creator had the agent change a PowerPoint lecture deck’s design while writing a Naver blog post. Some steps, including a Photoshop login and system permissions, still needed the user. The creator says the post was published.<br>PowerPoint + Naver Blog · *YouTube · AI 겸임교수 이종범* · `SD-203`
- **[▶ Send a KakaoTalk message and clear unread chats](https://www.youtube.com/watch?v=tTJOMX8Z2hs&t=302s)** · 🟢 Reported done<br>In a Korean first-use test, the creator had the agent send a KakaoTalk message by voice and mark every unread conversation as read.<br>KakaoTalk · *YouTube · AI 겸임교수 이종범* · `SD-202`
- **[▶ Fill construction paperwork in Procore](https://www.youtube.com/watch?v=fOp5dhU0GQg)** · 🟢 Reported done<br>A construction user had the agent write an RFI with every field filled, a daily log and a timecard. It also marked a row in a panel schedule and linked it to an RFI.<br>Procore · *YouTube · Rahul Vaishnav* · `SD-199`
- **[Text a group of clients](https://www.reddit.com/r/ChatGPT/comments/1yl6mb1/questions_about_skydive/)** · 🔴 Blocked<br>Asked to send texts to several clients, the agent moved quickly through tabs and messages and seemed to write each one. None were actually sent, and the user found the drafts hasty.<br>Messaging · *Reddit · Bubbly\_Sort849* · `SD-179`
- **[Check and send WeChat messages](https://linux.do/t/topic/3362519)** · 🟢 Reported done<br>The author asked what a contact had recently sent on WeChat, and the agent answered almost instantly. It also sent a message right away. The author noted that the whole Pro 200 allowance covers only about ten hours of use.<br>WeChat for Mac · *LINUX DO · N70* · `SD-173`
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

## Research and verification · 15

- **[Trace a screenshot to its source](https://x.com/jukan05/status/2132693832068386900)** · 🟢 Reported done<br>The user reported finding the original Chinese post from a screenshot with no attribution.<br>Browser + screenshot · *X · jukan05* · `SD-040`
- **[▶ Compare MacBook Air prices in Numbers](https://www.youtube.com/watch?v=8J3sla7ouzI&t=359s)** · ⚪ Unclear<br>The creator asked for a web price search and a Numbers table, then added a spoken instruction mid-task. The description does not verify the quotes.<br>Browser + Numbers · *YouTube · 喵懂 AI* · `SD-089`

<details>
<summary><strong>Explore 13 more cases</strong></summary>

- **[▶ Put a year of CPI figures into Excel](https://www.youtube.com/watch?v=w_qSAdzX8Xw&t=711s)** · 🟢 Reported done<br>The agent searched China's monthly CPI figures, checked them against the statistics bureau and entered 12 months into Excel. It then annotated the bureau's chart with the high and low points.<br>Google + Excel + NBS website · *YouTube · NiceKate AI* · `SD-213`
- **[Research a part while walking](https://www.reddit.com/r/OpenAI/comments/1ykxh1q/comment/19u4mjw7k1ykl/)** · 🟢 Reported done<br>On a walking pad, a user had the agent find a GaN motor controller, check a Codex project and help draft a Reddit reply.<br>Browser + Codex · *Reddit · robert-at-pretension* · `SD-181`
- **[▶ Research Skydive and diagram it in the same session](https://www.youtube.com/watch?v=u8V8nS4QzQs)** · ⚪ Unclear<br>Kevin Farugia directs a browser search and a flowchart in Excalidraw, then reviews the work. The description does not assess the diagram’s accuracy.<br>Chrome + Excalidraw · *YouTube · Kevin Farugia AI Automation* · `SD-162`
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

## Data analysis · 14

- **[▶ Build a dashboard from a voice request](https://x.com/shotaro_hara/status/2132676220924154015)** · 🟢 Reported done<br>The user reported that formulas and charts were created and that every total they spot-checked matched.<br>Excel · *X · shotaro\_hara* · `SD-049`
- **[▶ Point to a flagged payment in an audit](https://x.com/lindenxma/status/2132727866882466001)** · 🟢 Reported done<br>Linden’s co-creator reports six working papers from 358 files. Around 0:52 the speaker singles out a yellow cell for review. The figures were not independently audited.<br>Linden · *X · lindenxma* · `SD-130`

<details>
<summary><strong>Explore 12 more cases</strong></summary>

- **[▶ Draw lines on a TradingView chart by voice](https://www.youtube.com/watch?v=0Wa6txiaHvY&t=74s)** · 🟢 Reported done<br>The creator used voice commands to have the agent draw lines on a TradingView price chart.<br>TradingView · *YouTube · 旁白君 AI 实验室* · `SD-210`
- **[▶ Measure a room and draft a bid](https://www.youtube.com/watch?v=fOp5dhU0GQg)** · 🟢 Reported done<br>The agent opened a construction takeoff app on its own and measured a room. It then prepared a proposal, a budget sheet and a bid letter. The accuracy of the measurements and figures was not checked.<br>Takeoff software + documents · *YouTube · Rahul Vaishnav* · `SD-200`
- **[▶ Transfer channel views to a document](https://www.youtube.com/watch?v=XiEGjUuuzh8&t=300s)** · ⚪ Unclear<br>The presenter asks for YouTube view counts in Google Docs and then switches to X at 5:32. No reconciliation of the two sources is shown in the chapter notes.<br>YouTube + Google Docs · *YouTube · Brock Mesarich* · `SD-158`
- **[▶ Sort two weeks of post analytics](https://www.youtube.com/watch?v=2lDQHLyMngI&t=444s)** · 🟢 Reported done<br>Skydive exported a CSV from X, sorted the posts by impressions and pasted the result into the open Google Doc. The demo does not establish whether all posts were included.<br>X Analytics + CSV + Google Docs · *YouTube · Peter Yang* · `SD-125`
- **[Check daily token usage on a remote desktop](https://linux.do/t/topic/3364057/35)** · 🟢 Reported done<br>The tester used CC Switch through a remote Ubuntu desktop and posted a screenshot of the daily usage check. The total was not independently verified.<br>UU Remote + Ubuntu + CC Switch · *LINUX DO · nanbloom001* · `SD-122`
- **[▶ Request a chart during a live conversation](https://www.youtube.com/watch?v=2YJkQ2wXHXE&t=79s)** · ⚪ Unclear<br>Ryan asked for an S&P 500 chart during Every’s prerelease trial. The chapter listing gives no date range or data verification.<br>S&P 500 chart · *YouTube · Every* · `SD-087`
- **[▶ Move the latest video's metrics into Sheets](https://www.youtube.com/watch?v=2YJkQ2wXHXE)** · ⚪ Unclear<br>Every’s Dan Shipper asked for the latest upload’s figures in a spreadsheet. The chapter covers the transfer without reporting a check of individual cells.<br>YouTube Studio + Google Sheets · *YouTube · Every* · `SD-085`
- **[▶ Check the numbers for 80 coffees](https://www.youtube.com/watch?v=91J8-553lLk&t=88s)** · 🟡 Partial<br>Beau Johnson used recorded voice commands. The calculation came out right, but the team could not establish whether Skydive used Calculator as requested.<br>Coffee shop arithmetic · *YouTube · Beau Johnson* · `SD-081`
- **[Run a chained calculation](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The author recorded the Calculator app displaying 15,000 for 10,000 × 0.01 × 150.<br>Calculator · *Blog · ぶるすな* · `SD-053`
- **[Count meetings across two months](https://news.ycombinator.com/item?id=50897696)** · 🟢 Reported done<br>A commenter got counts for December and February in under a minute. Accuracy was not established.<br>Calendar · *Hacker News · neom* · `SD-052`
- **[▶ Use recent views to pick the next topic](https://x.com/Ishansharma7390/status/2132717594612474016)** · ⚪ Unclear<br>The creator asked for several months of views and a recommendation. The post omits the final recommendation.<br>YouTube · *X · Ishansharma7390* · `SD-051`
- **[▶ Prepare a mock acquisition analysis](https://x.com/murphy_rj/status/2132701306456285299)** · 🟢 Reported done<br>The agent built a discounted cash flow model and a presentation. The assumptions and valuation were not independently checked.<br>Google Sheets + Slides · *X · murphy\_rj* · `SD-050`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="development"></a>

## Development and testing · 18

- **[▶ Turn an app walkthrough into a build brief](https://x.com/nicbstme/status/2132679570008760400)** · 🟢 Reported done<br>The author says Skydive explored Notes, wrote requirements, then tested and revised a second app with Claude Code. A short side-by-side comparison cannot establish full feature parity.<br>Notes + Claude Code · *X · nicbstme* · `SD-133`
- **[Build a shortcut from a spoken request](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟡 Partial<br>At an OpenAI press demo, Federico Viticci personally requested the latest MacStories articles. Skydive found the feed, configured the shortcut and ran it up to an Apple permission prompt.<br>Shortcuts + RSS · *MacStories · Federico Viticci* · `SD-112`

<details>
<summary><strong>Explore 16 more cases</strong></summary>

- **[Review a PCB and share the findings](https://www.bilibili.com/video/BV1pzUczLEYN)** · 🟡 Partial<br>The agent read the earlier DRC results, examined the schematic and searched for a display part's datasheet, but found none. It marked three items to check on the board and noted that passing DRC doesn't prove the board works. It then sent a screenshot to a WeChat group.<br>JLC EDA + Chrome + WeChat · *Bilibili · CY-CHENYUE* · `SD-194`
- **[Change a setting in a two-day-old app](https://bsky.app/profile/aly.gg/post/3n4nxt57lf227)** · 🟢 Reported done<br>The author asked it to change a specific setting in their own app, whose macOS release was about two days old. It finished the task in about ten seconds.<br>Developer's own macOS app · *Bluesky · aly.gg* · `SD-187`
- **[Turn an audience suggestion into a web page](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>A guest suggested a fish-themed site during the OpenAI briefing. The reporter saw Skydive write HTML in TextEdit, save it and open a local preview in Chrome.<br>TextEdit + Chrome · *MacStories · Federico Viticci* · `SD-168`
- **[▶ Ask Claude Code for a live thumbnail](https://www.youtube.com/watch?v=NrH3L3r-aTo&t=12565s)** · ⚪ Unclear<br>Ray Fernando’s chapter at 3:29:25 records Skydive operating Claude Code to make a thumbnail. Publication of that image is not established.<br>Claude Code · *YouTube · Ray Fernando* · `SD-161`
- **[▶ Switch between chess and building a game](https://www.youtube.com/watch?v=xPQhHj4Gprw&t=1159s)** · ⚪ Unclear<br>The creator labels the chapter as coding a game during a chess match. It does not show that both tasks ran independently or that the game shipped.<br>Chess + game development · *YouTube · Max Blade* · `SD-153`
- **[▶ Ask for a second balloon while watching a preview](https://www.youtube.com/watch?v=KmiMBQhGaac&t=121s)** · ⚪ Unclear<br>Carol directs Codex through Skydive and asks for a second balloon at 2:12. The chapter listing does not establish the final layout.<br>Codex + live preview · *YouTube · Carol Monroe* · `SD-151`
- **[▶ Carry suggestions into a GitHub edit](https://x.com/mustafaergisi/status/2132631802858856933)** · 🟢 Reported done<br>The author reports a commit after asking ChatGPT for advice. The clip shows the editor and commit dialog. It gives no test results.<br>ChatGPT + GitHub · *X · mustafaergisi* · `SD-134`
- **[▶ Change a menu price and inspect the file](https://www.youtube.com/watch?v=91J8-553lLk&t=165s)** · 🟡 Partial<br>The button and total both showed $7, yet the file contained an extra $7. After the tester identified the exact location, Skydive removed two characters. Codex checked both sizes.<br>TextEdit + Safari · *YouTube · Beau Johnson* · `SD-082`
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

## Desktop workflows · 27

- **[Watch the voice state on a physical display](https://github.com/ddrager/dive-bar)** · 🟢 Reported done<br>The developer documents a hardware button and shows ready and active voice states on the actual device. The low-credit warning uses simulated data.<br>BUSY Bar + Dive Bar · *GitHub · ddrager* · `SD-165`
- **[Steer a Mac from a phone on the same network](https://github.com/honzasanford-vangst/skydive-remote)** · 🟢 Reported done<br>The maintainer tested an unofficial remote with one iPhone and one Mac. They report working voice input, a live screen view and resuming the same session at home.<br>Skydive Remote + iPhone · *GitHub · honzasanford-vangst* · `SD-117`

<details>
<summary><strong>Explore 25 more cases</strong></summary>

- **[Stop an app from opening at login](https://bsky.app/profile/cee.wtf/post/3n4osvfy5s22v)** · 🟢 Reported done<br>The author used it for a short request to stop an app from launching at startup and found that the quick task used very little of the allowance.<br>macOS settings · *Bluesky · cee.wtf* · `SD-185`
- **[Rename and file downloads on a remote Windows PC](https://bsky.app/profile/bergmayer.net/post/3n4odwvpfac2b)** · 🟢 Reported done<br>Working through a Remote Desktop window, the agent renamed files in the Windows Downloads folder to match the naming in another folder and moved them there.<br>Remote Desktop + Windows File Explorer · *Bluesky · bergmayer.net* · `SD-184`
- **[Place a few online orders](https://www.reddit.com/r/OpenAI/comments/1ykv9x8/comment/19u4r8qe2v82p/)** · 🟢 Reported done<br>In a ten-minute trial, a user had the agent navigate websites, fill out forms and place several orders. Which sites and what was bought aren't stated.<br>Shopping websites · *Reddit · betahost* · `SD-182`
- **[Find a file in email when Excel fails](https://www.reddit.com/r/OpenAI/comments/1ykvcc8/comment/19u4rygjj24jm/)** · 🟢 Reported done<br>A recent workbook would not open in Excel. Without being asked, the agent searched the user's email for the file and opened that copy within about three seconds.<br>Excel + email · *Reddit · Mental-Attempt-3020* · `SD-174`
- **[Retune voice commands after false triggers](https://news.ycombinator.com/item?id=50898361)** · 🟡 Partial<br>While the user had hiccups, the agent mistook them for a snap command and sent emails too early. The user disabled that command and added one that scrolls when the mouse wheel moves.<br>Voice commands + email · *Hacker News · nerevarthelame* · `SD-171`
- **[Type in Skydive over a full-screen app](https://github.com/openai/codex/issues/68142)** · 🔴 Blocked<br>The reporter says the input candidate panel disappeared in full screen and returned after exiting. The issue names the tested macOS and Skydive builds.<br>macOS input methods · *GitHub · zherunliu* · `SD-164`
- **[Restart listening with a wake word](https://www.reddit.com/r/ChatGPT/comments/1yl488j/i_made_a_wake_word_for_skydive_because_it_uses_up/)** · 🟢 Reported done<br>The author built a separate menu-bar app. After saying the wake word they wait for the microphone to activate before asking a question. They note that other voices can trigger it.<br>Hey Skydive · *Reddit · Common\_Metal\_2104* · `SD-163`
- **[▶ Rearrange a workday across desktops](https://www.youtube.com/watch?v=KmiMBQhGaac&t=32s)** · 🟢 Reported done<br>Carol Monroe describes organizing terminal and chat windows by voice before trying mouse takeover at 0:50.<br>Terminal + Discord + Slack · *YouTube · Carol Monroe* · `SD-150`
- **[▶ Organize a folder while the user watches](https://x.com/mustafaergisi/status/2132601841338790333)** · 🟢 Reported done<br>The clip starts with loose files and ends with folders for images, invoices, notes and other material. No complete file audit is shown.<br>Finder · *X · mustafaergisi* · `SD-141`
- **[▶ Talk to a Mac from an iPhone](https://x.com/rileybrown/status/2132711970751082558)** · 🟢 Reported done<br>The creator paired a remote view of the Mac with a separate app that forwards speech. The recording shows the Mac responding while the creator watches from the phone.<br>Screens 5 + Mac Mic · *X · rileybrown* · `SD-139`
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
- **[Return to the active Codex session](https://x.com/mattshumer_/status/2132554507712434652)** · 🔴 Blocked<br>An existing window was already open. Spotlight launched an older copy of the app instead.<br>macOS + Codex · *X · mattshumer\_* · `SD-062`

</details>

[↑ Categories](#topics) · [Video index](VIDEOS.md)

<a name="games"></a>

## Games and spatial control · 40

- **[▶ Guess as a sketch develops](https://x.com/altryne/status/2132623125582164135)** · 🟢 Reported done<br>At 0:08 the typed guess is a wine glass. Two seconds later the extra strokes suggest an hourglass, and the guess changes. By 0:12 the game accepts it.<br>Drawize · *X · altryne* · `SD-073`
- **[▶ Cross a field of moving dots](https://x.com/sir_lemmings/status/2132713458151903379)** · 🔴 Blocked<br>The task is to steer the red square between moving obstacles. The failure count reaches five by 1:06. The creator says the agent never cleared level one.<br>The World’s Hardest Game · *X · sir\_lemmings* · `SD-129`

<details>
<summary><strong>Explore 38 more cases</strong></summary>

- **[Try the Chrome dinosaur game](https://www.xiaohongshu.com/explore/6b20d460000000000401b6c6)** · ⚪ Unclear<br>Zager said Skydive struggled with the dinosaur game. The post gives no score or description of where it went wrong.<br>Chrome Dino · *Xiaohongshu · Zager* · `SD-225`
- **[Click targets as they change position](https://www.xiaohongshu.com/explore/6b20e051000000000d00574b)** · ⚪ Unclear<br>In the same recording, the remaining target count drops from 16 to 1. The author gave no final average in the caption.<br>Human Benchmark · Aim Trainer · *Xiaohongshu · Rain.* · `SD-217`
- **[Wait for the screen to turn green](https://www.xiaohongshu.com/explore/6b20e051000000000d00574b)** · ⚪ Unclear<br>Rain. tried the color-change test with Fast mode off. The author noted network delay and gave no numerical result in the post text.<br>Human Benchmark · Reaction Time · *Xiaohongshu · Rain.* · `SD-216`
- **[▶ Coach the agent through a cat-and-stars web game](https://www.youtube.com/watch?v=w_qSAdzX8Xw&t=562s)** · ⚪ Unclear<br>By voice, the creator directed the agent as it played a web game in which a kitten looks for stars. The description does not say whether it finished the level.<br>Browser game · *YouTube · NiceKate AI* · `SD-215`
- **[Clear a Wuthering Waves event and edit the clip](https://www.bilibili.com/video/BV1LFUKz7EHk)** · 🟢 Reported done<br>Through spoken conversation, the agent played through a limited-time event in Wuthering Waves. The uploader says it also made the screen recording and edited the published video.<br>Wuthering Waves · *Bilibili · 飞行雪绒回来了* · `SD-198`
- **[Play a match of Mahjong Soul](https://www.bilibili.com/video/BV1EDUNzWEkC)** · 🟢 Reported done<br>The uploader posted an uncut 11-minute recording of the agent playing a Riichi mahjong match in Mahjong Soul. The title says it played defensively and even used a bit of cunning.<br>Mahjong Soul · *Bilibili · LuckyOrz轩皥* · `SD-197`
- **[Run daily chores in Zenless Zone Zero by voice](https://www.bilibili.com/video/BV12dUPzcEdm)** · 🟢 Reported done<br>Speaking every instruction, the author had the agent claim the monthly card, drink coffee and play the scratch card, then turn off auto-battle and farm drive discs itself. On a second run the author added the rule that the character must not take damage. The agent finished with a ten-pull. The author edited out some waiting time.<br>Zenless Zone Zero (cloud gaming in a browser) · *Bilibili · 蕾哈娜* · `SD-196`
- **[Play a mobile autobattler through iPhone Mirroring](https://www.bilibili.com/video/BV15FUKz7EZs)** · 🟡 Partial<br>The agent opened Teamfight Tactics mobile through iPhone Mirroring, started a match and bought units. Its own status note admitted it had failed to place units before a fight began.<br>iPhone Mirroring + TFT mobile · *Bilibili · DK弥彦* · `SD-193`
- **[Fly an FPV drone around two peaks](https://www.bilibili.com/video/BV1AAUNz4E2s)** · 🟡 Partial<br>Using keyboard controls in a browser simulator, the agent flew to the left peak and then the right one before heading back. It overshot a turn and cut the throttle, recovered, and passed over the dock without landing on it. The video was posted by the simulator’s own account.<br>FPVSIM (browser) · *Bilibili · FPVSIM* · `SD-192`
- **[Run Blue Archive dailies](https://www.bilibili.com/video/BV1xqUNzAEUB)** · 🟡 Partial<br>In a 16-minute session, the agent buffed the right character on the first team of a challenge. It struggled with later teams. The session used 6% of the author's weekly allowance on a Pro plan.<br>Blue Archive · *Bilibili · 超绝最可爱白蓝酱* · `SD-190`
- **[Clear Slay the Spire on Ascension 2](https://www.bilibili.com/video/BV1s6UNzcECN)** · 🟢 Reported done<br>The uploader posted a 40-minute run in which the agent played on its own. The title says it cleared Ascension 2. The author picked a low level because he rarely plays the game himself.<br>Slay the Spire · *Bilibili · nnzbw* · `SD-189`
- **[Play an hour of Civilization VI](https://www.bilibili.com/video/BV1zGUNzJEBG)** · 🟡 Partial<br>The agent picked Russia and played about 100 turns. It ended with three cities, single-digit science and culture, and a capital that didn't grow for 50 turns. The author then had Skydive edit the recording.<br>Civilization VI · *Bilibili · Osc7* · `SD-188`
- **[Fight police in GTA 6](https://www.reddit.com/r/ChatGPT/comments/1yl956z/i_let_openai_skydive_loose_in_gta_6_it_killed_the/)** · 🟢 Reported done<br>Told in advance that this was a video game, the agent fought off police and then a SWAT team. The author pointed out on-screen safety checks before some actions. Moderators later removed the post, so the video may no longer be viewable.<br>GTA 6 · *Reddit · f00d4tehg0dz* · `SD-180`
- **[Keep up with a fast browser game](https://www.reddit.com/r/singularity/comments/1ykzqc1/comment/19u4r7b9exyub/)** · 🔴 Blocked<br>A tester said Snake.io moved too fast for the agent and that it could barely play Minecraft. No recording or details were shared.<br>Snake.io + Minecraft · *Reddit · topical\_soup* · `SD-177`
- **[Fight a 20-unit battle](https://www.reddit.com/r/singularity/comments/1yl2rsv/comment/19u4yxta4tuyp/)** · 🟢 Reported done<br>A player reported a win in a full 20-against-20 battle that took about 15 minutes. A screenshot was attached.<br>Medieval II: Total War · *Reddit · Nikolor* · `SD-176`
- **[Call out moves in 2048](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · 🟢 Reported done<br>At an OpenAI briefing, Federico Viticci saw the browser opening as the request was made. Skydive then moved tiles as the presenter called out directions. No final score was reported.<br>2048 + Chrome · *MacStories · Federico Viticci* · `SD-167`
- **[▶ Try the developer’s game with a mouse](https://www.youtube.com/watch?v=NrH3L3r-aTo&t=12240s)** · ⚪ Unclear<br>The developer gives Skydive mouse control of Moon Goons during the stream. The description supplies no score or match result.<br>Moon Goons · *YouTube · Ray Fernando* · `SD-160`
- **[▶ Play the developer’s puzzle game by voice](https://www.youtube.com/watch?v=HsvhH4tyEyQ&t=544s)** · 🟡 Partial<br>Matt Johnston tries his own game Ellie, then calls out a reasoning problem at 11:46. The description gives no solved-level count.<br>Ellie · *YouTube · Matt Johnston* · `SD-154`
- **[▶ Adapt to a target outside reach](https://x.com/ValsAI/status/2132614118645612799)** · 🟢 Reported done<br>In Vals AI’s run, the player checks the inventory and uses an egg to draw the iron golem closer. The clip ends with iron in the inventory.<br>Minecraft · *X · ValsAI* · `SD-144`
- **[▶ Play the agent through an endgame](https://x.com/rhonin/status/2132625655229739243)** · 🟢 Reported done<br>The player reports winning a full game against Skydive. The short clip shows the endgame. A single game cannot establish a rating.<br>Chess · *X · rhonin* · `SD-143`
- **[▶ Change games with a stopwatch running](https://x.com/pallavmac/status/2132662892088418518)** · 🟡 Partial<br>The presenter films a phone timer beside the Mac. It passes a minute on a multi-board word game and approaches two minutes on Krillion. The recording gives no combined score.<br>NYT Games + Krillion · *X · pallavmac* · `SD-142`
- **[Keep up with a moving snake](https://x.com/a_uselis/status/2132728311348330811)** · 🔴 Blocked<br>In the same post the author says Skydive could not keep up with Snake in real time. The attached footage shows Sudoku, so the Snake result rests on the written account.<br>Snake · *X · a\_uselis* · `SD-138`
- **[▶ See how the agent solves a Sudoku](https://x.com/a_uselis/status/2132728311348330811)** · 🟡 Partial<br>The clip switches from a web solver to the puzzle grid. The author says playback is doubled. The result cannot establish unaided puzzle solving.<br>Sudoku · *X · a\_uselis* · `SD-137`
- **[▶ Direct a phone game from the Mac](https://x.com/ishuagra02/status/2132622712229310728)** · 🟢 Reported done<br>The creator reports winning by voice through iPhone Mirroring. The clip labels this a voice-directed retry, so it does not establish a win on the first attempt.<br>Clash Royale + iPhone Mirroring · *X · ishuagra02* · `SD-132`
- **[▶ Find a car and drive to a waypoint](https://www.youtube.com/watch?v=2lDQHLyMngI&t=501s)** · 🔴 Blocked<br>The player took over to help locate a car and then returned control. Driving still failed and the player ended the test.<br>Cyberpunk 2077 · *YouTube · Peter Yang* · `SD-126`
- **[▶ Restart a puzzle and mark ruled-out cells](https://x.com/watakushi_ame/status/2132628930507280860)** · 🟢 Reported done<br>After the assistant checked a hint, the player asked it to switch puzzles and mark eliminated cells with crosses. The player reports that it did both.<br>Find Pekora · *X · watakushi\_ame* · `SD-124`
- **[▶ Coach a pool player by voice](https://www.youtube.com/watch?v=aaMg-DCegBI)** · ⚪ Unclear<br>Developer Paul Omeally describes calling shots while Skydive handled the mouse in his own eight-ball game. The public preview gives no match result.<br>Pool Champs · *YouTube · Paul Omeally* · `SD-118`
- **[Recover from getting stuck at sea](https://www.reddit.com/r/singularity/comments/1yl2rsv/chatgpt_skydive_doing_the_craziest_shit_ive_ever/)** · 🟢 Reported done<br>In a follow-up to the first battle, the player says Skydive struggled to disembark and eventually managed. The player had allowed web searches without confirming whether one was used.<br>Rome: Total War Remastered · *Reddit · comment · disembarking* · `SD-111`
- **[Learn an unfamiliar game from its help guide](https://community.openai.com/t/meet-skydive-use-your-computer-at-the-speed-of-thought/1431315/4)** · 🟢 Reported done<br>The developer gave no gameplay instructions. They say Skydive consulted the help guide and became a competitive opponent, without reporting a score.<br>Hearthline · *OpenAI Community · aprendendo.next* · `SD-098`
- **[▶ Ask a fast player to slow down](https://www.youtube.com/watch?v=2YJkQ2wXHXE&t=55s)** · 🟡 Partial<br>Every designer Tyler Nishida asked Skydive to slow its play because he worried about account restrictions. The description gives no before-and-after timing.<br>Hearthstone · *YouTube · Every* · `SD-086`
- **[Start a campaign and record the first battle](https://www.reddit.com/r/singularity/comments/1yl2rsv/chatgpt_skydive_doing_the_craziest_shit_ive_ever/)** · 🟢 Reported done<br>The player reported a win in the first battle on hard difficulty. The posted recording omitted the opening menu.<br>Rome: Total War Remastered · *Reddit · post · Julii* · `SD-080`
- **[Compare short runs](https://bluesnyaiper.com/chatgpt-skydive-guide/)** · 🟢 Reported done<br>The tester recorded a maximum tile of 128 on one run and 256 on another. The two observations had different timing.<br>2048 · *Blog · ぶるすな* · `SD-079`
- **[Teach auto-run during a journey](https://x.com/mattkelly1983/status/2132718836684349545)** · 🟢 Reported done<br>The player reported reaching Goldshire from Stormwind, with steering improving after a lesson on auto-run.<br>World of Warcraft · *X · mattkelly1983* · `SD-077`
- **[▶ Search for diamonds](https://x.com/EthanClinick/status/2132602105131311249)** · 🔴 Blocked<br>The agent dug down, fell into a cave and lost the character before finding the target.<br>Minecraft · *X · EthanClinick* · `SD-076`
- **[Try intermediate and advanced opponents](https://x.com/dnk115wtk/status/2132735128762036677)** · 🟡 Partial<br>The author reported a decisive win at intermediate level and a heavy loss at advanced level.<br>Reversi · *X · dnk115wtk* · `SD-075`
- **[Compare performance by difficulty](https://x.com/petergyang/status/2132709803478905193)** · [▶ Watch](https://www.youtube.com/watch?v=2lDQHLyMngI&t=40s) · 🟡 Partial<br>The player reported wins against easy opponents and losses against hard ones, citing weaker control of individual units.<br>StarCraft II · *X · petergyang* · `SD-074`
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
