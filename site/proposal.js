/* Prepare a single JSON file. The repository validates it again with tools/submit.py. */
const Proposal = (() => {
  const clean = s => String(s || "").replace(/\s+/g, " ").trim();
  const normalTitle = s => s.toLowerCase().replace(/[^\p{L}\p{N}_]/gu, "");
  const hostOf = u => u.hostname.toLowerCase().replace(/^www\./, "");
  const plain = value => Boolean(value) && !/[<>|]|\]\(|!\[/.test(value);
  const require = (test, reason) => { if (!test) throw new Error(reason); };

  function marker(u) {
    const raw = u.searchParams.get("t") || u.searchParams.get("start") || u.hash.match(/^#t=(.+)$/)?.[1] || "";
    if (/^\d+$/.test(raw)) return raw;
    const units = raw.match(/^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?$/);
    if (!units || !raw) return "";
    return String(Number(units[1] || 0)*3600 + Number(units[2] || 0)*60 + Number(units[3] || 0));
  }

  // Match common sharing variants without fetching the URL or contacting a third party.
  function parseSource(input) {
    let u;
    try { u = new URL(input.trim()); } catch { throw new Error("url"); }
    require(u.protocol === "https:" && !u.username && !u.password && !/[\s<>\\()|]/.test(input.trim()) &&
      !["localhost","127.0.0.1","[::1]"].includes(u.hostname), "url");
    const host = hostOf(u);
    const path = u.pathname.replace(/\/+$/, "");
    const parts = path.split("/");
    if (["x.com","twitter.com","mobile.twitter.com"].includes(host)) {
      const match = path.match(/^\/([a-z0-9_]+)\/status\/([0-9]+)(?:\/(?:photo|video)\/[0-9]+)?$/i);
      require(match, "x");
      return {platform:"X", credit:"@" + match[1], url:`https://x.com/${match[1]}/status/${match[2]}`, key:"x:" + match[2]};
    }
    if (["youtu.be","youtube.com","m.youtube.com"].includes(host)) {
      const id = u.searchParams.get("v") || parts.at(-1);
      require(/^[\w-]{11}$/.test(id), "youtube");
      return {platform:"YouTube", url:"https://www.youtube.com/watch?v=" + id, key:"yt:" + id, start:marker(u)};
    }
    if (["bilibili.com","m.bilibili.com"].includes(host)) {
      const id = path.match(/^\/video\/(BV[A-Za-z0-9]{10})$/)?.[1], part = u.searchParams.get("p") || "1";
      require(id && /^[1-9]\d*$/.test(part), "bilibili");
      return {platform:"Bilibili", url:"https://www.bilibili.com/video/" + id + (part === "1" ? "" : "?p=" + part),
        key:`bili:${id}:${part}`, start:marker(u)};
    }
    require(host !== "b23.tv" && host !== "t.co", "short");
    for (const key of [...u.searchParams.keys()]) {
      if (/^(utm_|fbclid$|gclid$)/.test(key)) u.searchParams.delete(key);
    }
    let key;
    if (host === "redd.it") key = "reddit:" + parts[1];
    if (["reddit.com","old.reddit.com","m.reddit.com"].includes(host) && parts.includes("comments")) {
      const post = parts.slice(parts.indexOf("comments") + 1);
      const comment = post.length >= 3 ? post.at(-1) : u.searchParams.get("comment");
      key = "reddit:" + post[0] + (comment ? ":" + comment : "");
    }
    const query = new URLSearchParams(u.searchParams);
    query.sort();
    return {url:u.href, key:key || host + path + "?" + query, host};
  }

  function index(data) {
    const related = new Map(), recordings = new Map(), hosts = new Map();
    function add(map, url, id) {
      let source;
      try { source = parseSource(url); } catch { return; }
      if (!map.has(source.key)) map.set(source.key, new Set());
      map.get(source.key).add(id);
    }
    for (const row of data.cases) {
      add(related, row.source.url, row.id);
      hosts.set(hostOf(new URL(row.source.url)), row.source.platform);
      if (row.parent) add(related, data.videos[row.parent].url, row.id);
      if (row.reference) add(related, row.reference[2], row.id);
    }
    for (const [id, video] of Object.entries(data.videos)) add(recordings, video.url, id);
    return {related, recordings, hosts};
  }

  function inspect(input, lookup) {
    const source = parseSource(input);
    const matches = [...(lookup.related.get(source.key) || [])];
    const recordings = [...(lookup.recordings.get(source.key) || [])];
    const suggested = source.platform || lookup.hosts.get(source.host) || source.host;
    return {...source, suggested, matches, recordings};
  }

  function seconds(input, required = false) {
    const raw = clean(input);
    if (!raw && !required) return 0;
    require(/^\d+(?::[0-5]\d){0,2}$/.test(raw), "time");
    const value = raw.split(":").reduce((total, part) => total * 60 + Number(part), 0);
    require(Number.isSafeInteger(value) && (!required || value > 0), "time");
    return value;
  }

  // Keep all draft text out of the GitHub URL, including unpublished title and source.
  function fileName(row) {
    let hash = 2166136261;
    for (const c of row.source.url + "\n" + row.en.title) hash = Math.imul(hash ^ c.charCodeAt(0), 16777619);
    return `${row.category}-${row.topic}-${(hash >>> 0).toString(16).padStart(8,"0")}.json`;
  }

  function prepare(fields, idx, lookup) {
    const info = inspect(fields.url, lookup);
    const {data} = idx;
    const category = fields.category, topic = fields.topic;
    const has = (obj, key) => Object.prototype.hasOwnProperty.call(obj, key);
    require(has(data.categories, category) && has(data.categories[category].topics, topic), "category");
    const text = key => {
      const value = clean(fields[key]);
      require(plain(value), "plain");
      return value;
    };
    const platform = info.platform || text("platform");
    require(plain(info.url) && !info.url.includes("](") && !info.url.includes("!["), "url");
    require(info.platform || !["YouTube","X","Bilibili"].includes(platform), "platform");
    const date = clean(fields.date);
    const stamp = new Date(date);
    require(/^\d{4}-\d{2}-\d{2}$/.test(date) && !date.startsWith("0000") &&
      Number.isFinite(stamp.getTime()) && stamp.toISOString().slice(0,10) === date, "date");
    require(has(data.status, fields.status), "status");
    const row = {
      category, topic, apps: text("apps"), status: fields.status,
      en: {title:text("enTitle"), summary:text("enSummary")},
      zh: {title:text("zhTitle"), summary:text("zhSummary")},
      source: {platform, credit:info.credit || text("credit"), date, url:info.url}
    };
    require(row.apps.split(" + ").every(part => part.trim()), "plain");
    if (category === "robotics") {
      require(has(data.environments, fields.environment), "environment");
      row.environment = fields.environment;
    }
    if (info.matches.length) {
      for (const id of info.matches) {
        const past = idx.byID.get(id);
        if (parseSource(past.source.url).key !== info.key) continue;
        require(["en","zh"].every(lang => normalTitle(past[lang].title) !== normalTitle(row[lang].title)), "duplicate");
      }
      require(info.matches.includes(fields.closest) && /[\p{L}\p{N}]/u.test(clean(fields.distinct)), "distinct");
      row.distinct = fields.closest + " — " + text("distinct");
    }
    const timed = platform === "YouTube" || platform === "Bilibili";
    if (timed || fields.video) {
      const attachment = Number(fields.attachment || 1);
      require(Number.isSafeInteger(attachment) && attachment > 0, "attachment");
      const parent = info.recordings.find(id => timed || (data.videos[id].attachment || 1) === attachment);
      const start = timed || platform === "X" ? seconds(fields.start) : 0;
      if (parent) {
        const recording = data.videos[parent];
        require(recording.platform !== "Blog", "embedded");
        require(start < recording.seconds, "start");
        row.source.url = recording.url;
        row.video = {of:parent, start};
      } else {
        const duration = seconds(fields.duration, true);
        require(start < duration, "start");
        row.video = {seconds:duration};
        if (timed || start) row.video.start = start;
        if (platform === "YouTube" && fields.observed) row.video.timing = "observed";
        if (!timed && attachment > 1) row.video.attachment = attachment;
        if (!timed && platform !== "X") row.video.embedded = true;
      }
    }
    return {file:fileName(row), body:JSON.stringify(row, null, 2) + "\n"};
  }
  return {inspect, index, prepare, seconds};
})();

if (typeof module !== "undefined") module.exports = Proposal;
