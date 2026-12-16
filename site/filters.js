/* Pure URL and catalog operations, shared with the offline tests. */
const Library = (() => {
  const normalize = value => String(value).normalize("NFKC").toLowerCase().trim();
  const fields = ["track", "basis", "group", "category", "topic", "appGroup", "app", "outcome", "platform", "source", "env", "collection", "q"];
  const own = (obj, key) => Object.prototype.hasOwnProperty.call(obj, key);
  const defaults = { view: "videos", order: "featured", lang: "en" };

  function index(data) {
    const byID = new Map(), byVideo = new Map(), groups = new Map(), apps = new Map();
    const text = new Map(), platforms = new Map(), aliases = new Map();
    const appGroups = new Map(), sources = new Map();
    // Let other picks lead the grid directly below the opening spotlight.
    const picks = data.picks.filter(id => id !== data.spotlights[0].id);
    picks.splice(8, 0, data.spotlights[0].id);
    const ranking = new Map(picks.map((id, i) => [id, i]));
    for (const group of data.groups) for (const cat of group.categories) groups.set(cat, group.id);
    for (const group of data.appGroups) for (const app of group.items) appGroups.set(app, group.id);
    for (const [alias, app] of Object.entries(data.aliases)) {
      if (!aliases.has(app)) aliases.set(app, []);
      aliases.get(app).push(alias);
    }
    for (const row of data.cases) {
      const video = data.videos[row.parent];
      const category = data.categories[row.category];
      const group = data.groups.find(g => g.id === groups.get(row.category));
      byID.set(row.id, row);
      if (video) {
        if (!byVideo.has(row.parent)) byVideo.set(row.parent, []);
        byVideo.get(row.parent).push(row);
      }
      for (const tag of row.tags) apps.set(tag, 1 + (apps.get(tag) || 0));
      const source = row.source.platform;
      sources.set(source, 1 + (sources.get(source) || 0));
      platforms.set(row.id, video?.platform || "post");
      const search = [row.id, row.apps, row.source.platform, row.source.credit, row.source.url, row.searchTitle,
        row.category, row.topic, ...row.tags, ...row.tags.flatMap(t => aliases.get(t) || []),
        group.en, group.zh, category.en, category.zh, ...category.topics[row.topic],
        row.en.title, row.zh.title, row.en.summary, row.zh.summary,
        ...(row.field ? [...row.field.role, ...row.field.scope, ...data.evidence[row.field.basis]] : []),
        ...(row.sample ? ["sample data", "测试数据", "样例"] : []),
        ...(row.environment ? data.environments[row.environment] : []), video?.credit, video?.url];
      text.set(row.id, normalize(search.join(" ")));
    }
    for (const chapters of byVideo.values()) chapters.sort((a, b) => a.start - b.start);
    return { data, byID, byVideo, groups, apps, appGroups, sources, aliases, text, platforms, ranking };
  }

  function read(params, idx, language = "en") {
    const get = key => params.get(key) || "";
    const oneOf = (key, options, fallback = "") => options.includes(get(key)) ? get(key) : fallback;
    const {data} = idx;
    const category = own(data.categories, get("category")) ? get("category") : "";
    const topic = category && own(data.categories[category].topics, get("topic")) ? get("topic") : "";
    const group = idx.groups.get(category) || oneOf("group", data.groups.map(g => g.id));
    const env = category === "robotics" ? oneOf("env", Object.keys(data.environments)) : "";
    const track = oneOf("track", ["demo", "field", "archive"]);
    const basis = oneOf("basis", track === "field" ? Object.keys(data.evidence) :
      track === "demo" ? ["sample", "recorded", "reported"] : []);
    const view = get("platform") === "post" || basis === "reported" ? "cases" :
      oneOf("view", ["cases", "videos"], track ? "cases" : defaults.view);
    const app = idx.apps.has(get("app")) ? get("app") : "";
    const appGroup = app ? "" : oneOf("appGroup", data.appGroups.map(g => g.id));
    return {
      lang: oneOf("lang", ["en", "zh"], language), view, track, basis, group, category, topic, appGroup, app, env,
      source: idx.sources.has(get("source")) ? get("source") : "",
      platform: oneOf("platform", ["X", "YouTube", "Bilibili", "Blog", "post"]),
      q: get("q").slice(0, 180), outcome: oneOf("outcome", Object.keys(data.status)),
      collection: oneOf("collection", Object.keys(data.collections)),
      order: oneOf("order", ["featured", "recent", "short"], defaults.order),
      id: idx.byID.has(get("id")) ? get("id") : ""
    };
  }

  function params(state) {
    const result = new URLSearchParams();
    for (const key of ["lang", "view", ...fields, "order", "id"]) {
      if (key === "group" && state.category) continue;
      if (state[key] && (key === "lang" || (key === "view" && state.track) || state[key] !== defaults[key])) result.set(key, state[key]);
    }
    return result;
  }

  function filter(idx, state) {
    const {data} = idx;
    const words = normalize(state.q).split(/\s+/).filter(Boolean);
    const rows = data.cases.filter(row =>
      (!state.track || row.track === state.track) &&
      (!state.basis || (state.basis === "sample" ? row.sample : row.kind === state.basis || row.field?.basis === state.basis)) &&
      (!state.group || idx.groups.get(row.category) === state.group) &&
      (!state.category || row.category === state.category) &&
      (!state.topic || row.topic === state.topic) &&
      (!state.outcome || row.status === state.outcome) &&
      (!state.platform || idx.platforms.get(row.id) === state.platform) &&
      (!state.source || row.source.platform === state.source) &&
      (!state.env || row.environment === state.env) &&
      (!state.collection || data.collections[state.collection].includes(row.id)) &&
      (!state.app || row.tags.includes(state.app)) &&
      (!state.appGroup || row.tags.some(tag => idx.appGroups.get(tag) === state.appGroup)) &&
      words.every(word => idx.text.get(row.id).includes(word))
    );
    const priority = r => state.collection ? data.collections[state.collection].indexOf(r.id) : idx.ranking.get(r.id) ?? Infinity;
    const duration = r => data.videos[r.parent]?.seconds ?? Infinity;
    rows.sort((a, b) => {
      if (state.order === "featured" && priority(a) !== priority(b)) return priority(a) - priority(b);
      if (state.order === "short" && duration(a) !== duration(b)) return duration(a) - duration(b);
      return Number(b.id.slice(3)) - Number(a.id.slice(3));
    });
    // Match tasks first, then choose one representative per recording.
    const videos = new Map();
    for (const row of rows) {
      if (!row.parent) continue;
      if (!videos.has(row.parent)) videos.set(row.parent, []);
      videos.get(row.parent).push(row);
    }
    const cards = state.view === "cases" ? rows : [...videos.values()].map(matches => matches[0]);
    return { cards, videos, rows };
  }

  // Count a recording only once per app, including apps used in later chapters.
  function appCounts(idx, state) {
    const {rows, videos} = filter(idx, {...state, app: "", appGroup: ""});
    const counts = new Map(), groups = new Map();
    const add = tags => {
      for (const tag of new Set(tags)) counts.set(tag, 1 + (counts.get(tag) || 0));
      for (const key of new Set(tags.map(tag => idx.appGroups.get(tag)))) groups.set(key, 1 + (groups.get(key) || 0));
    };
    if (state.view === "videos") {
      for (const matches of videos.values()) add(matches.flatMap(row => row.tags));
      counts.set("", videos.size);
    } else {
      for (const row of rows) add(row.tags);
      counts.set("", rows.length);
    }
    return {counts, groups};
  }

  function moment(data, collection, row) {
    return data.cues[collection]?.[row.id] || row;
  }

  return { index, read, params, filter, appCounts, fields, normalize, moment };
})();

if (typeof module !== "undefined") module.exports = Library;
