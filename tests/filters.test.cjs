/* Run after python3 tools/build_site.py. The test uses the exact data served to visitors. */
const {test} = require("node:test");
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {join} = require("node:path");
const Library = require("../site/filters.js");

const html = readFileSync(join(__dirname, "../_site/index.html"), "utf8");
const data = JSON.parse(html.match(/id="dataset">([^<]+)<\/script>/)[1]);
const idx = Library.index(data);
const read = fields => Library.read(new URLSearchParams(fields), idx);
const search = fields => Library.filter(idx, read(fields));
const ids = rows => rows.map(r => r.id).sort();

test("recordings, tasks and written cases use different denominators", () => {
  const result = search({});
  assert.equal(result.cards.length, Object.keys(data.videos).length);
  assert.equal(new Set(result.cards.map(r => r.parent)).size, result.cards.length);
  assert.deepEqual(ids([...result.videos.values()].flat()), ids(data.cases.filter(r => r.parent)));
  assert.deepEqual(ids(search({view: "cases"}).cards), ids(data.cases));
  assert.deepEqual(ids(search({platform: "post"}).cards), ids(data.cases.filter(r => !r.parent)));
});

test("each group, category and task returns the same records as the source", () => {
  for (const group of data.groups) {
    assert.deepEqual(ids(search({group: group.id}).rows), ids(data.cases.filter(r => group.categories.includes(r.category))));
    for (const category of group.categories) {
      const rows = data.cases.filter(r => r.category === category);
      assert.deepEqual(ids(search({category}).rows), ids(rows));
      for (const topic of Object.keys(data.categories[category].topics)) {
        assert.deepEqual(ids(search({category, topic}).rows), ids(rows.filter(r => r.topic === topic)));
      }
    }
  }
});

test("combining chapters never substitutes another task or seek point", () => {
  const result = search({category: "travel", q: "YLgachxBf2Q"});
  assert.equal(result.cards.length, 1);
  assert.deepEqual(ids(result.rows), ["SD-248", "SD-611"]);
  for (const [id, second] of [["SD-248",224],["SD-611",361]]) {
    const row = result.rows.find(x => x.id === id);
    assert.equal(row.parent, "SD-248");
    assert.equal(new URL(row.watch).searchParams.get("t"), second + "s");
  }
  const single = search({q: "SD-611"}).cards;
  assert.deepEqual(ids(single), ["SD-611"]);
  assert.equal(single[0].start, 361);
  const manual = search({q: "SD-228"}).cards[0];
  assert.equal(manual.watch, data.videos[manual.parent].url);
  assert.ok(manual.start > 0);
});

test("tracks separate practitioner work, demos and the evidence backlog", () => {
  const demo = search({track: "demo"}), field = search({track: "field"}), archive = search({track: "archive"});
  assert.deepEqual(ids([...demo.rows, ...field.rows, ...archive.rows]), ids(data.cases));
  assert.equal(field.rows.length, field.cards.length);
  assert.ok(field.rows.some(r => !r.parent));
  assert.ok(field.rows.some(r => r.status === "blocked"));
  assert.ok(archive.rows.every(r => r.track === "archive"));
  assert.ok(!demo.rows.some(r => r.status === "unknown" || r.source.unavailable));
  assert.deepEqual(ids(search({track: "demo", basis: "sample"}).cards), ids(demo.rows.filter(r => r.sample)));
  assert.deepEqual(ids(search({track: "demo", basis: "reported"}).cards), ids(demo.rows.filter(r => !r.parent)));
  assert.deepEqual(ids(search({track: "demo", basis: "recorded"}).cards), ids(demo.rows.filter(r => r.parent)));
  assert.deepEqual(ids(search({track: "field", basis: "recording"}).rows),
    ids(field.rows.filter(r => r.field.basis === "recording")));
  assert.ok(search({track: "field", q: "项目顾问"}).cards.some(r => r.id === "SD-104"));
  assert.equal(read({track:"field", basis:"sample"}).basis, "");
  assert.equal(read({track:"toString", basis:"recording"}).track, "");
  for (const track of ["demo", "field", "archive"]) {
    for (const view of ["videos", "cases"]) {
      const state = read({track, view, lang: "zh"});
      assert.deepEqual(Library.read(Library.params(state), idx), state);
      assert.equal(Library.appCounts(idx, state).counts.get(""), search({track, view}).cards.length);
    }
  }
});

test("app and group counts cover all chapters, even when several use the same app", () => {
  for (const fields of [{}, {view: "cases"}, {category:"travel"}, {outcome: "partial", view:"cases"}]) {
    const {counts, groups} = Library.appCounts(idx, read({...fields, app: "Excel"}));
    assert.equal(counts.get(""), search(fields).cards.length);
    for (const app of idx.apps.keys()) {
      assert.equal(counts.get(app) || 0, search({...fields, app}).cards.length, app);
    }
    for (const {id:appGroup} of data.appGroups) {
      assert.equal(groups.get(appGroup) || 0, search({...fields, appGroup}).cards.length, appGroup);
    }
  }
  assert.deepEqual(ids(search({app: "X"}).rows), ids(data.cases.filter(r => r.tags.includes("X"))));
  assert.ok(search({q: "Microsoft Excel"}).rows.some(r => r.tags.includes("Excel")));
  assert.ok(search({q: "晓辉博士 酒店"}).rows.some(r => r.id === "SD-611"));
});

test("share links round trip in either language and ignore unknown values", () => {
  for (const fields of [
    {lang: "zh", category: "robotics", topic: "grasp", env: "hardware", id: "SD-228"},
    {lang: "en", view: "cases", q: "Tom & 林 / +", source: "Hacker News", order: "recent"},
    {group: "technical", appGroup: "desktop", order: "short"},
    {platform: "YouTube", collection: "live", outcome: "partial", app: "Google Maps"},
    {platform: "post"}
  ]) {
    const state = read(fields);
    assert.deepEqual(read(Library.params(state)), state);
  }
  assert.deepEqual(read({category:"__proto__", topic:"constructor", env:"hardware",
    app:"<img>", view:"all", collection:"toString", id:"SD--", source:"not-a-source"}), read({}));
  assert.equal(read({q:"a".repeat(500)}).q.length, 180);
  assert.equal(read({category:"robotics", group:"creative"}).group, "technical");
});

test("hardware, provenance, collections, outcome and sort apply before deduplication", () => {
  for (const env of Object.keys(data.environments)) {
    const matches = search({category: "robotics", env}).rows;
    assert.deepEqual(ids(matches), ids(data.cases.filter(x => x.environment === env)));
  }
  for (const [collection, cases] of Object.entries(data.collections)) {
    assert.deepEqual(ids(search({collection}).rows), [...cases].sort());
  }
  const result = search({source: "Reddit", view:"cases", app:"Excel"});
  assert.ok(result.cards.length);
  assert.ok(result.cards.every(r => r.source.platform === "Reddit" && r.tags.includes("Excel")));
  const short = search({order:"short", outcome:"partial", platform:"YouTube"});
  assert.ok(short.cards.length);
  assert.ok(short.cards.every(r => r.status === "partial" && data.videos[r.parent].platform === "YouTube"));
  const times = short.cards.map(r => data.videos[r.parent].seconds);
  assert.deepEqual(times, [...times].sort((a, b) => a - b));
});

test("curated views seek to the demonstrated moment without changing the full catalog", () => {
  for (const [collection, cases] of Object.entries(data.collections)) {
    const rows = search({collection}).rows;
    assert.deepEqual(rows.map(row => row.id), cases);
    for (const row of rows.filter(r => r.parent)) {
      const video = data.videos[row.parent];
      const cue = Library.moment(data, collection, row);
      assert.ok(cue.start >= 0 && cue.start < video.seconds);
      if (["X", "Blog"].includes(video.platform)) assert.equal(cue.watch, video.url);
      assert.equal(Library.moment(data, "", row).watch, row.watch);
    }
  }
  const windows = idx.byID.get("SD-350");
  assert.match(Library.moment(data, "live", windows).watch, /[?&]t=1419s$/);
  assert.match(windows.watch, /[?&]t=1315s$/);
  const briefing = idx.byID.get("SD-113");
  assert.equal(briefing.parent, undefined);
  assert.match(briefing.replay[2], /[?&]t=787s$/);
});

test("work examples keep written reports and label embedded clips by their publisher", () => {
  const work = {collection: "work", view: "cases"};
  const written = ids(search({...work, platform: "post"}).cards);
  for (const id of ["SD-880", "SD-881", "SD-882", "SD-883", "SD-885"]) {
    assert.ok(written.includes(id), id);
  }
  const clips = search({...work, view: "videos", source: "LinkedIn"}).cards;
  for (const [id, second, time] of [["SD-884", 11, "0:11"], ["SD-886", 64, "1:04"]]) {
    const row = clips.find(item => item.id === id);
    assert.ok(row, id);
    const cue = Library.moment(data, "work", row);
    assert.equal(cue.start, second);
    assert.equal(cue.watch, row.source.url);
    assert.ok(data.guides[id].steps.some(step => step[0] === second));
    for (const name of ["README.md", "README.zh-CN.md"]) {
      const markdown = readFileSync(join(__dirname, "..", name), "utf8");
      assert.ok(markdown.includes(`[▶ LinkedIn · ${time}](${row.source.url})`), name);
    }
  }
});

test("two work tasks in one recording retain their own app, chapter and result link", () => {
  const selection = {collection: "work", q: "wO_1vvuKN6U"};
  const video = search(selection);
  const cases = search({...selection, view: "cases"});
  assert.equal(video.cards.length, 1);
  assert.deepEqual(ids(video.videos.get(video.cards[0].parent)), ids(cases.cards));
  for (const [app, id, chapter, result] of [
    ["Hometax", "SD-853", 139, 192],
    ["Google Sheets", "SD-854", 200, 284],
  ]) {
    const [row] = search({...selection, app}).cards;
    assert.equal(row.id, id);
    assert.equal(row.parent, video.cards[0].parent);
    const cue = Library.moment(data, "work", row);
    assert.equal(cue.start, result);
    assert.equal(new URL(cue.watch).searchParams.get("t"), result + "s");
    assert.equal(new URL(row.watch).searchParams.get("t"), chapter + "s");
  }
});

test("one LinkedIn recording can show real work and a sample task without merging their evidence", () => {
  const query = {view: "videos", q: "7538637081728827410"};
  const all = search(query);
  assert.equal(all.cards.length, 1);
  assert.deepEqual(ids(all.rows), ["SD-1022", "SD-886"]);
  const [work] = search({...query, track: "field"}).rows;
  const [demo] = search({...query, track: "demo", basis: "sample"}).rows;
  assert.equal(work.id, "SD-886");
  assert.equal(demo.id, "SD-1022");
  assert.equal(work.parent, demo.parent);
  assert.equal(work.field.basis, "output");
  assert.equal(demo.field, undefined);
  assert.equal(demo.reference, undefined);
  assert.equal(demo.start, 231);
  assert.equal(demo.watch, work.source.url);
  assert.ok(data.guides[work.id].steps.every(([t]) => t < demo.start));
  assert.ok(data.guides[demo.id].steps.every(([t]) => t >= demo.start));
});

test("a clip can support a work account without covering another task in the same post", () => {
  const shared = {q: "skydive-and-claude-i-worked-on-a", view: "cases"};
  const work = search({...shared, track: "field", basis: "account"});
  const personal = search({...shared, track: "demo", basis: "reported"});
  assert.deepEqual(ids(work.rows), ["SD-445"]);
  assert.deepEqual(ids(personal.rows), ["SD-446"]);
  assert.equal(work.videos.size, 1);
  assert.equal(personal.videos.size, 0);
  assert.equal(work.rows[0].watch, work.rows[0].source.url);
  assert.equal(data.videos[work.rows[0].parent].seconds, 10);
  assert.equal(search({...shared, track: "field", basis: "recording"}).rows.length, 0);
});

test("a shared post labels both tasks but searches and counts the recording only once", () => {
  const selection = {q: "7538438479849050112", track: "demo", view: "videos"};
  const all = search(selection);
  assert.equal(all.cards.length, 1);
  assert.deepEqual(ids(all.rows), ["SD-1015", "SD-1016"]);
  const [paddle] = search({...selection, category: "shopping"}).rows;
  assert.equal(paddle.start, 62);
  assert.equal(paddle.watch, paddle.source.url);
  assert.ok(data.guides[paddle.id].steps.some(([second]) => second === 76));
});

test("Xiaohongshu notes can be found by their original titles without session parameters", () => {
  const notes = data.cases.filter(row => row.searchTitle);
  assert.ok(notes.some(row => row.id === "SD-1020"));
  for (const note of notes) {
    const url = new URL(note.reference[2]);
    assert.equal(note.source.platform, "Xiaohongshu");
    assert.equal(url.searchParams.get("keyword"), note.searchTitle);
    assert.ok([...url.searchParams.keys()].every(k => ["source", "keyword"].includes(k)));
    assert.ok(ids(search({view: "cases", q: note.searchTitle}).rows).includes(note.id));
  }
});

test("a workout log is discoverable by task and by the phone mirroring app", () => {
  const found = search({track: "demo", category: "sports", topic: "workouts", app: "iPhone Mirroring"});
  const clip = found.rows.find(row => row.id === "SD-1036");
  assert.ok(clip.tags.includes("WHOOP"));
  assert.ok(!clip.field);
  assert.equal(clip.parent, "SD-1036");
  assert.notEqual(clip.parent, idx.byID.get("SD-024").parent);
  assert.equal(data.videos[clip.parent].seconds, 104);
});

test("all website links in both languages open existing selections", () => {
  for (const lang of ["en", "zh"]) {
    const suffix = lang === "zh" ? ".zh-CN.md" : ".md";
    for (const stem of ["README", "VIDEOS", "APPS", "CONTRIBUTING", "FIELDWORK"]) {
      const markdown = readFileSync(join(__dirname, "..", stem + suffix), "utf8");
      const targets = markdown.match(/https:\/\/wanli-lee\.github\.io\/awesome-skydive\/\?[^)\s]+/g);
      assert.ok(targets, stem + suffix);
      for (const target of targets) {
        const params = new URL(target).searchParams;
        const state = read(params);
        assert.equal(state.lang, lang);
        for (const [key, value] of params) {
          if (key === "pick") assert.equal(value, "apps");
          else if (key === "submit") assert.equal(value, "pr");
          else assert.equal(state[key], value, target);
        }
        assert.ok(Library.filter(idx, state).cards.length > 0, target);
      }
    }
  }
});

const Proposal = require("../site/proposal.js");
const lookup = Proposal.index(data);

test("the PR form recognizes all primary sources and recording links", () => {
  for (const row of data.cases) {
    const urls = [row.source.url];
    if (row.parent) urls.push(data.videos[row.parent].url);
    if (row.reference) urls.push(row.reference[2]);
    for (const url of urls) {
      assert.ok(Proposal.inspect(url, lookup).matches.includes(row.id), row.id + " " + url);
    }
  }
  const inspect = url => Proposal.inspect(url, lookup);
  assert.ok(inspect("https://twitter.com/AlchainHust/status/2132725733269348396/video/1?s=20").matches.includes("SD-547"));
  assert.equal(inspect("https://youtu.be/YLgachxBf2Q?t=6m1s").start, "361");
  assert.notEqual(inspect("https://www.bilibili.com/video/BV1zzzzzzzzz?p=2").key,
    inspect("https://www.bilibili.com/video/BV1zzzzzzzzz").key);
  for (const url of ["http://example.org", "https://user:pass@example.org", "https://x.com/foo", "https://t.co/a"]) {
    assert.throws(() => inspect(url));
  }
});

test("PR drafts pass the same validation used for a real submission, without writing files", () => {
  const fields = {
    url:"https://youtu.be/YLgachxBf2Q?t=361", credit:"晓辉博士", date:"2026-12-15",
    start:"6:01", apps:"Google Maps", category:"travel", topic:"itinerary", status:"unknown",
    closest:"SD-611", distinct:"Local form check", enTitle:"Verify a sample draft",
    enSummary:"A local test", zhTitle:"校验投稿", zhSummary:"本地表单测试"
  };
  const create = changes => JSON.parse(Proposal.prepare({...fields, ...changes}, idx, lookup).body);
  for (const [change, reason] of [
    [{start:"0:70"}, /time/], [{start:"99:59:59"}, /start/], [{closest:"SD-000"}, /distinct/],
    [{date:"2026-02-30"}, /date/], [{enTitle:"<a>"}, /plain/], [{topic:"other-topic"}, /category/],
    [{enTitle:idx.byID.get("SD-611").en.title}, /duplicate/]
  ]) assert.throws(() => create(change), reason);
  const chapter = create({});
  const post = byPost("SD-884");
  function byPost(id) {
    const source = idx.byID.get(id).source;
    return create({...source, closest:id, start:"0:03", video:true});
  }
  assert.deepEqual(post.video, {of:"SD-884", start:3});
  const fresh = create({url:"https://example.org/demo", platform:"Blog", start:"", video:true, duration:"1:15"});
  assert.deepEqual(chapter.video, {of:"SD-248", start:361});
  assert.deepEqual(fresh.video, {seconds:75, embedded:true});
  assert.ok(!("distinct" in fresh));
  const {execFileSync} = require("node:child_process");
  execFileSync("python3", ["-c", `
import json, sys
from tools import render, submit
records = render.load()
submit.stage(records, render.load_videos(records), json.load(sys.stdin))
`], {cwd:join(__dirname, ".."), input:JSON.stringify({chapter, fresh, post})});
});
