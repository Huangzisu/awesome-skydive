# Reading about Skydive

[← All cases](README.md) · [Videos](VIDEOS.md) · [简体中文](READING.zh-CN.md)

**21 English sources.** Each link describes what to look for. Several writers attended the same briefing. Analysis and untested tutorials are excluded from the case count.

[Firsthand accounts and press demos](#field) / [How the interaction changes](#analysis) / [Build notes and walkthroughs](#practice)

<a name="field"></a>

## Firsthand accounts and press demos

**[A reporter sets a live challenge](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · MacStories · Federico Viticci<br>Viticci asks for an RSS shortcut. The editor opens before he finishes speaking. Read to the Apple permission prompt.

**[When do you say “stop”?](https://every.to/vibe-check/vibe-check-open-ai-skydive)** · Every · Katie Parrott<br>A tiny design change illustrates why timing matters. Every tested a preview build. The opening example is a thought experiment.

**[Draw a clock that tells the time](https://www.techradar.com/ai-platforms-assistants/openais-skydive-is-so-much-more-than-voice-control-for-your-mac-and-its-demo-nearly-brought-me-to-tears)** · TechRadar · Lance Ulanoff<br>A recap of OpenAI’s livestream. An engineer asks for the drawing in Illustrator to match the time on the Mac.

**[A video editor returns to the timeline](https://www.axios.com/2026/12/14/openai-skydive-speech-computing)** · Axios · Ina Fried<br>Fried recounts the Steve Way and Danny Kurtzman film shown at the briefing and asks who gains when editing no longer requires a mouse.

**[Sketch the explanation as it happens](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/)** · TechCrunch · Tim Fernholz<br>During the launch, engineers explain the product while it diagrams what they say. The report also covers the motivation behind the accessibility work.

**[How does it know who is speaking to it?](https://venturebeat.com/orchestration/openai-unveils-skydive-a-persistent-audio-visual-agent-that-controls-your-entire-computer-by-voice-in-near-realtime)** · VentureBeat · Carl Franzen<br>Another account of the same press briefing. Follow the questions about nearby conversation, permissions and data handling.

**[What a day of writing by voice feels like](https://www.axios.com/2026/12/15/openai-skydive-review-future-computing)** · Axios · Ina Fried<br>Fried and her editor describe the strain of speaking for hours and the few times she reached for the keyboard. Axios discloses a business relationship with OpenAI.

<a name="analysis"></a>

## How the interaction changes

**[Which jobs benefit from staying at the keyboard?](https://notes.nicolasdeville.com/ai/skydive/)** · Nic’s notes · Nicolas Deville<br>Deville compares his own background browser workflow with steering a foreground app by voice. He leaves performance outside the demos open.

**[What happens between clicks?](https://dev.to/paullovelace/openai-skydive-lets-chatgpt-drive-your-mac-17x-faster-responses-pro-only-3154)** · DEV Community · Paul Lovelace<br>A developer’s explanation of the time spent waiting between screenshots, with a separate look at the cost of keeping a session open.

**[Faster than you can watch](https://vanja.io/chatgpt-skydive/)** · vanja.io<br>Walk through the launch film, then compare what the speed tests measure with the mistakes they miss. Includes a suggested first session.

**[What the Mac app reveals](https://www.ayautomate.com/blog/openai-skydive)** · AY Automate · Boulanouar Walid<br>The author inspected an installed build and cross-referenced public documentation. Treat the client-side findings as version-specific observations.

**[Why two latency numbers can mean different things](https://tokenstrom.com/posts/skydive-for-free-the-open-source-clones-compared-and-where-local-hits/)** · Tokenstrom<br>A review of open-source alternatives distinguishes finding a target, reacting to a spoken command and completing a task. It uses project documentation and reported results.

**[What happens after you leave?](https://brightaifuture.com/discoveries/openai-skydive-google-gemini-agent)** · Bright Editorial<br>A comparison of foreground control and delegated background work. The authors separate vendor demos from unanswered questions about stopping and completion.

**[Where is the mouse while the agent types?](https://www.aydesign.ai/blog/ai-agent-user-interface-skydive)** · AY Designs Team<br>The team spotted a second pointer inside a text box while the Mac arrow sat elsewhere. They separate the screen capture from their inference about which pointer Skydive controlled.

<a name="practice"></a>

## Build notes and walkthroughs

**[A Twitch stream and a microphone in one input](https://github.com/OnlyTerp/skydive-audio-routing)** · OnlyTerp · GitHub<br>The author tested OBS and BlackHole on a Mac. The write-up explains why mixing two speakers does not identify which one is giving instructions.

**[A physical button for a voice session](https://github.com/ddrager/dive-bar)** · ddrager · GitHub<br>The maintainer shows a BUSY Bar indicating actual session states and explicitly labels the simulated quota warning.

**[Hand a UI task back to the coding session](https://github.com/Envious-Labs-LLC/skydive-skill)** · Envious Labs · GitHub<br>The authors describe a round trip from Claude Code to Skydive and back. They document the tested build and dependence on English menus.

**[First show the menu, then resize the image](https://flaviocopes.com/skydive/)** · Flavio Copes<br>A proposed Preview exercise. Copes explicitly says he had not tried it at publication. Useful for separating guidance from execution.

**[Which tool should handle the task?](https://felloai.com/chatgpt-skydive/)** · Fello AI · Lenka Vojtechova<br>A desk guide comparing foreground control, background windows and cloud tasks. The author discloses that her team lacked access at publication.

**[Check where dictation will land](https://github.com/ethangoble/wispr-flow-for-skydive)** · ethangoble · GitHub<br>This Wispr Flow guide uses a preview to check which text box has focus before recording. It explains why switching windows too soon can send text to the wrong app.

**[How far did the simulated microwave door open?](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/README.en.md)** · MuQY1818 · GitHub<br>The MuJoCo walkthrough shows how to check the door angle in the run log. The example image comes from a scripted test. An autonomous Skydive run remains unverified.

[How Skydive differs from early CUA](README.md#cua) · [Suggest a read](CONTRIBUTING.md)
