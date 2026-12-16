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
  assert.match(briefing.reference[2], /[?&]t=787s$/);
});

test("all website links in both languages open existing selections", () => {
  for (const lang of ["en", "zh"]) {
    const suffix = lang === "zh" ? ".zh-CN.md" : ".md";
    for (const stem of ["README", "VIDEOS", "APPS", "CONTRIBUTING"]) {
      const markdown = readFileSync(join(__dirname, "..", stem + suffix), "utf8");
      const targets = markdown.match(/https:\/\/wanli-lee\.github\.io\/awesome-skydive\/\?[^)\s]+/g);
      assert.ok(targets, stem + suffix);
      for (const target of targets) {
        const params = new URL(target).searchParams;
        const state = read(params);
        assert.equal(state.lang, lang);
        for (const [key, value] of params) {
          if (key === "pick") assert.equal(value, "apps");
          else assert.equal(state[key], value, target);
        }
        assert.ok(Library.filter(idx, state).cards.length > 0, target);
      }
    }
  }
});
