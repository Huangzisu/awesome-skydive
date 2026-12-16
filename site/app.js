(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const data = JSON.parse($("dataset").textContent);
  const idx = Library.index(data);
  const trackCounts = { "": data.cases.length, demo: 0, field: 0, archive: 0 };
  for (const row of data.cases) trackCounts[row.track]++;
  const proposing = new URLSearchParams(location.search).get("submit") === "pr";
  let translateProposal;
  const toast = $("toast");
  const repo = "https://github.com/Wanli-Lee/awesome-skydive";
  const locale = navigator.language?.startsWith("zh") ? "zh" : "en";
  const readUrl = () => Library.read(new URLSearchParams(location.search), idx, locale);
  const pageSize = 16;
  let state = readUrl(), results, shown, slide = 0, timer, activeCard = null;
  let appCounts, allCounts;
  let dark = matchMedia("(prefers-color-scheme: dark)").matches;
  try {
    const saved = localStorage.getItem("awesome-skydive-theme");
    if (saved) dark = saved === "dark";
  } catch { /* Local storage may be disabled. */ }
  const t = (en, zh) => state.lang === "zh" ? zh : en;
  const label = pair => t(...pair);
  const txt = value => String(value ?? "").replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
  const sourceLink = url => `href="${txt(url)}" target="_blank" rel="noopener noreferrer"`;
  const file = name => `${repo}/blob/main/${name}${t("", ".zh-CN")}.md`;
  const time = s => [Math.floor(s / 3600) || null, Math.floor(s % 3600 / 60), s % 60]
    .filter(n => n !== null).map((n, i) => i ? String(n).padStart(2, "0") : n).join(":");
  const title = row => txt(row[state.lang].title);
  const moment = row => Library.moment(data, state.collection, row);
  const categoryName = row => data.categories[row.category][state.lang];
  const paths = {
    play: "M6 4.5L19 12 6 19.5Z", back: "m14 6-6 6 6 6", next: "m10 6 6 6-6 6",
    arrow: "M5 12h14m-6-6 6 6-6 6", jump: "M7 17 17 7M7 7h10v10",
    close: "m6 6 12 12M18 6 6 18", link: "m10 14 4-4m-6.5.5-2 2a4 4 0 0 0 6 6l2-2m3-3 2-2a4 4 0 0 0-6-6l-2 2",
    sun: "M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5M19 19l-1.5-1.5M5 19l1.5-1.5M19 5l-1.5 1.5M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0",
    moon: "M20.5 14.5A9.1 9.1 0 0 1 9.5 3.4 9 9 0 1 0 20.5 14.5Z",
    apps: "M3 3h7v7H3zm11 0h7v7h-7zM3 14h7v7H3zm11 0h7v7h-7z",
    sliders: "M3 7h4m4 0h10M3 17h10m4 0h4M7 5h4v4H7zM13 15h4v4h-4z",
    book: "M4 3h16v18H4zM8 8h8m-8 4h8m-8 4h5", video: "M3 4h18v16H3zM10 9l5 3-5 3Z",
    chevron: "m6 9 6 6 6-6", check: "m4 13 5 5L20 6"
  };
  const icon = name => `<svg class="glyph ${name}" aria-hidden="true" viewBox="0 0 24 24"><path d="${paths[name]}"/></svg>`;
  const buttonLabel = (element, name) => {
    element.setAttribute("aria-label", name);
    element.title = name;
  };
  const status = row => `<span class="status ${row.status}">${txt(label(data.status[row.status]))}</span>`;
  const platform = video => video.platform === "Blog" ? t("In article", "文内录屏") :
    (video.platform === "Bilibili" ? t("Bilibili", "B 站") : video.platform);
  const watchLabel = video => video.platform === "Blog" ? t("Watch in the original post", "打开原文看录屏") :
    video.platform === "X" ? t("Open post on X", "打开 X 原帖") :
    t(`Watch on ${platform(video)}`, `去 ${platform(video)} 观看`);
  const env = row => row.environment ? txt(label(data.environments[row.environment])) : "";
  const posted = row => row.source.unavailable
    ? t("Source unavailable", "原帖暂不可用") + " · " + txt(row.source.unavailable)
    : txt(row.source.platform);
  const moreThanOne = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;

  function theme() {
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    $("theme").innerHTML = icon(dark ? "sun" : "moon");
    buttonLabel($("theme"), dark ? t("Light theme", "浅色模式") : t("Dark theme", "深色模式"));
  }

  function translate() {
    document.documentElement.lang = t("en", "zh-CN");
    document.title = t("Awesome Skydive · Community demos", "Awesome Skydive · 社区演示与案例");
    document.querySelectorAll("[data-en]").forEach(el => { el.textContent = el.dataset[state.lang]; });
    $("language").textContent = t("中文", "EN");
    $("reading").href = $("reads").href = file("READING");
    $("repo").href = $("github-footer").href = repo;
    $("contribute").href = $("submit").href = `?lang=${state.lang}&submit=pr`;
    buttonLabel($("contribute"), t("Submit via PR", "通过 PR 投稿"));
    $("method").href = file("README") + "#method";
    $("home").href = "?lang=" + state.lang;
    $("share").innerHTML = icon("link");
    buttonLabel($("share"), t("Copy this selection", "复制筛选链接"));
    $("filters").innerHTML = icon("sliders") + `<span class="wide">${t("Filters", "筛选")}</span>`;
    buttonLabel($("filters"), t("Jump to filters", "跳到筛选器"));
    $("search").placeholder = t("App, task or creator", "搜索应用、任务或作者");
    buttonLabel($("search"), t("Search apps, tasks or creators", "搜索应用、任务或作者"));
    $("app-search").placeholder = t("Search by name, e.g. Excel", "输入名称，例如 Excel");
    buttonLabel($("app-search"), $("app-search").placeholder);
    const all = t("All app groups", "全部用途");
    buttonLabel($("app-section"), all);
    $("app-section").innerHTML = option("", all) + data.appGroups.map(g => option(g.id, g[state.lang])).join("");
    $("picker").querySelector(".close").innerHTML = icon("close");
    buttonLabel($("picker").querySelector(".close"), t("Close", "关闭"));
    $("cat-icon").innerHTML = icon("sliders");
    theme();
  }

  function cue(row, spotlight = false) {
    const video = data.videos[row.parent];
    if (!video) return "";
    const tokens = [];
    if (video.attachment) tokens.push(t(`Clip ${video.attachment}`, `第 ${video.attachment} 段`));
    const {start} = moment(row);
    if (start) {
      // The spotlight can highlight a later exchange. Keep the full chapter in the case notes.
      const focus = spotlight && video.platform === "X" && data.guides[row.id];
      const at = time(focus ? focus.steps[0][0] : start);
      if (video.platform === "X" || video.platform === "Blog") tokens.push(t(`Seek to ${at}`, `手动定位 ${at}`));
      else if (video.timing === "transcript") tokens.push(t(`Around ${at}`, `约 ${at}`));
      else tokens.push(t(`From ${at}`, `从 ${at} 开始`));
    }
    return tokens.join(" · ");
  }

  // A post can open on an unrelated desktop, or show a different task in its preview.
  // In those cases show a labeled, time-coded guide and keep the original link.
  function sceneGuide(guide, video) {
    const steps = guide.steps.map(([second, en, zh]) => {
      const mark = video.timing === "transcript" ? "≈" : "";
      return `<span class="guide-step"><time>${mark}${time(second)}</time>${txt(t(en, zh))}</span>`;
    }).join("");
    return `<span class="scene-guide"><strong>${txt(label(guide.title))}</strong>${steps}</span>`;
  }

  function artwork(row, featured = false) {
    const video = data.videos[row.parent];
    const host = video.platform === "Blog" && row.source.platform !== "Blog"
      ? row.source.platform : platform(video);
    const guide = data.guides[row.id];
    const picture = !guide && video.poster
      ? `<img src="${txt(video.poster)}" alt="" width="480" height="270" ${featured ? 'fetchpriority="high"' : 'loading="lazy"'} decoding="async">` : "";
    const preview = guide ? sceneGuide(guide, video) :
      `<span class="fallback" aria-hidden="true">${icon("video")}<b>${txt(row.tags[0])}</b></span>${picture}`;
    const source = video.platform === "Blog" && row.source.platform === "Blog"
      ? platform(video) : t(`From ${host}`, `来源 ${host}`);
    return `<a class="art${guide ? ' guided' : ''}" ${sourceLink(moment(row).watch)}>
      <span class="sr">${t("Watch", "观看")} ${title(row)} · </span>
      ${preview}
      <span class="art-labels">
        <span class="brand-tag">${txt(source)}</span>
        ${guide ? `<span class="guide-label">${t("Clip guide", "片段导览")}</span>` : ""}
        <span class="runtime">${t("Length", "全长")} ${time(video.seconds)}</span>
      </span>
      ${guide ? "" : `<span class="play-circle">${icon("play")}</span>`}</a>`;
  }

  // Leave the original link usable when an external host declines the preview.
  document.addEventListener("error", event => {
    if (event.target.matches?.(".art img")) event.target.remove();
  }, true);

  function featured() {
    const spot = data.spotlights[slide], row = idx.byID.get(spot.id);
    // Stack inactive copy in the same grid cell. The pager stays put when a title wraps.
    const descriptions = data.spotlights.map((item, index) => {
      const [name, intro] = item[state.lang];
      return `<div${index === slide ? "" : ' aria-hidden="true"'}><h2>${txt(name)}</h2><p>${txt(intro)}</p></div>`;
    }).join("");
    const video = data.videos[row.parent];
    const prev = t("Previous demo", "上一条演示"), next = t("Next demo", "下一条演示");
    $("featured").hidden = false;
    $("featured").setAttribute("aria-label", t("Featured demos", "精选演示"));
    $("featured").innerHTML = `<div class="feature-copy">
      <div class="eyebrow"><i></i>${t("COMMUNITY SPOTLIGHT", "社区精选")} <span> / </span> ${txt(cue(row, true) || "OpenAI Skydive")}</div>
      <div class="feature-descriptions">${descriptions}</div>
      <div class="feature-actions">
        <a class="primary" ${sourceLink(moment(row).watch)}>${icon("play")}${txt(watchLabel(video))}</a>
        <button class="feature-info" data-case="${row.id}">${t("Case notes", "实测详情")} ${icon("arrow")}</button>
      </div>
      <div class="pager"><button id="prev" aria-label="${prev}">${icon("back")}</button>
        <span>${String(slide + 1).padStart(2, "0")} <em>/</em> ${String(data.spotlights.length).padStart(2, "0")}</span>
        <button id="next" aria-label="${next}">${icon("next")}</button>
        <small>${txt(video.credit)}</small>
      </div></div>${artwork(row, true)}`;
  }

  function changeSlide(key) {
    const n = data.spotlights.length;
    slide = (slide + (key === "prev" ? -1 : 1) + n) % n;
    featured();
    $(key).focus({preventScroll: true});
  }

  const option = (key, name) => `<option value="${txt(key)}">${txt(name)}</option>`;

  function select(key, placeholder, html, visible = true) {
    const input = $(key);
    input.parentElement.hidden = !visible;
    input.parentElement.classList.toggle("chosen", Boolean(state[key]) && key !== "order");
    buttonLabel(input, placeholder);
    input.innerHTML = (key === "order" ? "" : option("", placeholder)) + html;
    input.value = state[key];
  }

  function libraries() {
    const group = $("tracks");
    group.setAttribute("aria-label", t("Case library", "选择案例库"));
    const names = [
      ["", t("All", "全部")], ["demo", t("Public demos", "公开 Demo")],
      ["field", t("Real-world work", "真实业务实测")]
    ];
    if (state.track === "archive") names.push(["archive", t("Archive", "待核")]);
    group.innerHTML = names.map(([key, name]) =>
      `<button data-track="${key}" aria-pressed="${state.track === key}">${name} <span>${trackCounts[key]}</span></button>`
    ).join("");
    const note = $("track-note");
    if (state.track === "field") note.textContent = t(
      "Practitioners doing their own work. Each entry identifies their role, the result and what the source confirms.",
      "从业者处理自己的真实工作。逐条说明岗位、实际结果和证据能确认到哪一步。");
    else if (state.track === "demo") note.textContent = t(
      "Demo entries have indexed videos. For Reported entries, check the author’s text, images or audio. Both can include test data.",
      "Demo 条目已收录视频。Reported 以图文或音频为依据，原帖可能另附视频。两类都允许测试数据。");
    else if (state.track === "archive") note.textContent = t(
      "Kept for reference. The source, steps or outcome need more evidence.",
      "保留原编号供查阅，来源、操作或结果仍需补证。");
    else note.innerHTML = t("Library totals count tasks. Includes ", "两库按任务计数，全部记录还包括 ") +
      `<button class="text" data-track="archive">${t(moreThanOne(trackCounts.archive, "archived case"),
        trackCounts.archive + " 条待核记录")}</button>`;
    select("basis", state.track === "demo" ? t("All demos", "全部演示") : t("Any evidence", "全部证据"),
      state.track === "demo" ? option("recorded", t("Demo · video", "Demo · 有录屏")) +
        option("reported", t("Reported · no indexed video", "Reported · 图文或音频")) +
        option("sample", t("Sample data", "测试数据")) :
        Object.entries(data.evidence).map(([k, names]) => option(k, label(names))).join(""),
      state.track === "field" || state.track === "demo");
  }

  function evidence(row, detail = false) {
    const mark = row.field ? t("Real-world", "真实业务") + " · " + label(row.field.role) :
      row.track === "archive" ? t("Archive · Needs evidence", "待补证") :
      (row.kind === "reported" ? t("Reported", "图文或音频记录") : t("Demo", "操作演示")) +
        (row.sample ? t(" · Sample data", " · 测试数据") : "");
    const profile = detail && row.field?.role_url ?
      ` <a class="text" ${sourceLink(row.field.role_url)}>${t("Role and affiliation", "岗位与机构")} ↗</a>` : "";
    const scope = detail && row.field ?
      `<div class="scope"><strong>${txt(label(data.evidence[row.field.basis]))}</strong> ${txt(label(row.field.scope))}${profile}</div>` : "";
    return `<div class="track-mark ${row.track}">${txt(mark)}</div>${scope}`;
  }

  function controls() {
    libraries();
    $("search").value = state.q;
    const groupList = [{id:"", en:"All", zh:"全部"}, ...data.groups];
    $("groups").innerHTML = groupList.map(group =>
      `<button data-group="${group.id}" aria-pressed="${group.id === state.group}">${txt(group[state.lang])}</button>`
    ).join("");
    const catOptions = data.groups.filter(g => !state.group || state.category || state.group === g.id).map(g => {
      const options = g.categories.map(key => option(key, data.categories[key][state.lang])).join("");
      return `<optgroup label="${txt(g[state.lang])}">${options}</optgroup>`;
    }).join("");
    select("category", t("All categories", "全部场景"), catOptions);
    const topics = data.categories[state.category]?.topics || {};
    select("topic", t("All tasks", "全部子主题"),
      Object.entries(topics).map(([k, names]) => option(k, label(names))).join(""), Boolean(state.category));
    select("env", t("All environments", "真机与仿真"),
      Object.entries(data.environments).map(([k, names]) => option(k, label(names))).join(""), state.category === "robotics");
    select("outcome", t("Any outcome", "全部结果"),
      Object.entries(data.status).map(([k, names]) => option(k, label(names))).join(""));
    const sources = [["YouTube","YouTube"], ["X","X"], ["Bilibili",t("Bilibili","B 站")], ["Blog",t("Embedded video","文内录屏")]];
    if (state.view === "cases") sources.push(["post", t("No indexed video", "未收录视频")]);
    select("platform", t("Video platform", "视频平台"), sources.map(([v, l]) => option(v, l)).join(""));
    const originals = [...idx.sources].sort((a,b) => b[1] - a[1] || a[0].localeCompare(b[0]));
    select("source", t("Original source", "原始来源"),
      originals.map(([name]) => option(name, name)).join(""), state.view === "cases" || Boolean(state.source));
    select("collection", t("All collections", "全部专题"),
      option("live", t("Live interaction", "实时互动精选")) + option("review", t("Visual review", "查图与审查精选")) +
      option("work", t("Work picks · mixed", "工作精选 · 含演示")));
    select("order", t("Sort", "排序"), option("featured", t("Curated first", "精选优先")) +
      option("recent", t("Recently added", "最近收录")) + option("short", t("Shortest videos", "短片优先")));
    const appName = state.app || data.appGroups.find(g => g.id === state.appGroup)?.[state.lang] || t("All apps", "全部应用");
    $("apps").innerHTML = icon("apps") + `<span>${txt(appName)}</span>` + icon("chevron");
    $("apps").classList.toggle("chosen", Boolean(state.app || state.appGroup));
    buttonLabel($("apps"), appName);
  }

  function card(row) {
    const video = data.videos[row.parent];
    const count = video && state.view === "videos" ? results.videos.get(row.parent).length : 0;
    const where = video ? txt(platform(video)) : posted(row);
    const by = video ? video.credit : row.source.credit;
    const chapter = video ? cue(row) : "";
    const more = count > 1 ? t(moreThanOne(count, "task"), `${count} 个任务`) : "";
    const links = [chapter, more].filter(Boolean).join(" · ");
    const badge = env(row) || txt(categoryName(row));
    const cover = video ? artwork(row) : `<div class="report-line">${icon("book")} ${where}</div>`;
    const note = !video || state.view === "cases" || state.collection ? `<p>${txt(row[state.lang].summary)}</p>` : "";
    const labelText = t("Case notes", "看结果");
    return `<article class="card ${video ? "recording" : "report"}" data-row="${row.id}">
      ${cover}
      <div class="card-body">
        <div class="meta"><span>${badge}</span>${status(row)}</div>
        ${evidence(row)}
        <h3><button class="card-title" data-case="${row.id}">${title(row)}</button></h3>
        ${note}
        ${links ? `<div class="cue">${txt(links)}</div>` : ""}
        <div class="by"><span title="${txt(by)}">${txt(by)}</span>
          <button class="text" data-case="${row.id}">${labelText} ${icon("arrow")}</button></div>
      </div></article>`;
  }

  function drawCards(more = false) {
    const start = more ? shown : 0;
    shown = Math.min(start + pageSize, results.cards.length);
    if (!more) $("grid").replaceChildren();
    $("grid").insertAdjacentHTML("beforeend", results.cards.slice(start, shown).map(card).join(""));
    $("more").hidden = shown >= results.cards.length;
    $("more").textContent = t("Show more", "加载更多") + ` · ${shown} / ${results.cards.length}`;
    if (more) $("grid").children[start]?.querySelector(".card-title").focus({preventScroll: true});
  }

  function refresh() {
    results = Library.filter(idx, state);
    const n = results.videos.size, m = results.rows.length;
    const tasks = results.rows.filter(r => r.parent).length;
    $("views").innerHTML = [
      ["videos", t("Videos", "视频"), n],
      ["cases", t("Cases", "案例"), m]
    ].map(([key, name, count]) =>
      `<button data-view="${key}" aria-pressed="${key === state.view}">${name} <span>${count}</span></button>`
    ).join("");
    $("total").textContent = state.view === "videos"
      ? t(`${moreThanOne(n, "video")} · ${moreThanOne(tasks, "task")} with footage`, `${n} 条原片 · 涵盖 ${tasks} 个任务`)
      : t(`${moreThanOne(m, "case")} · ${tasks} with footage`, `${m} 条案例 · 其中 ${tasks} 条有视频`);
    $("empty").hidden = Boolean(results.cards.length);
    if (!results.cards.length) {
      const posts = m && state.view === "videos";
      $("empty").innerHTML = `<h2>${posts ? t("Matching cases have no indexed video", "找到相关案例，暂未收录视频") :
        t("No matches found", "没有符合条件的记录")}</h2><p>${posts ?
        t("You can still read the original reports and see what happened.", "打开案例可以查看原文和实际结果。") :
        t("Try a different app or remove a filter.", "可以试试其他应用，或减少筛选条件。")}</p>
        <button class="primary" ${posts ? 'data-view="cases"' : 'data-reset'}>${posts ? t(`See ${moreThanOne(m, "case")}`, `查看 ${m} 条案例`) :
        t("Clear filters", "清除筛选")}</button>`;
    }
    $("clear").disabled = !Library.fields.some(key => state[key]) && state.order === "featured";
    drawCards();
  }

  function pickApps() {
    const q = Library.normalize($("app-search").value);
    const group = data.appGroups.find(g => g.id === $("app-section").value);
    const apps = (group?.items || [...idx.apps.keys()]).filter(name => allCounts.counts.has(name) && (!q ||
      [name, ...(idx.aliases.get(name) || [])].some(a => Library.normalize(a).includes(q))));
    apps.sort((a,b) => Number(Library.normalize(b) === q) - Number(Library.normalize(a) === q) ||
      (appCounts.counts.get(b) || 0) - (appCounts.counts.get(a) || 0) ||
      allCounts.counts.get(b) - allCounts.counts.get(a) || a.localeCompare(b));
    const render = (key, name, isGroup = false) => {
      const store = isGroup ? "groups" : "counts";
      const count = appCounts[store].get(key), total = allCounts[store].get(key);
      const caption = count ?? t(moreThanOne(total, "case"), `${total} 条案例`);
      const selected = isGroup ? key === state.appGroup : !state.appGroup && key === state.app;
      return `<button data-${isGroup ? "app-group" : "app"}="${txt(key)}" aria-pressed="${selected}"><span>${txt(name)}</span>
        <small>${selected ? icon("check") : ""}${caption}</small></button>`;
    };
    $("app-count").textContent = t(moreThanOne(apps.length, "interface"), `${apps.length} 个界面`) + " · " +
      (state.view === "videos" ? t("Video counts, or cases if no video", "数字为原片数，无视频时显示案例数") :
        t("Case counts", "数字为案例数"));
    const top = group && apps.length ? render(group.id, t("All in this group", "查看该用途的全部应用"), true) :
      render("", t("All apps","全部应用"));
    $("app-results").innerHTML = (!q ? top : "") +
      (apps.length ? apps.map(name => render(name, name)).join("") :
        `<p>${t("No matching apps. Try removing a filter.", "没有匹配的应用，可以试试减少筛选条件。")}</p>`);
    $("app-results").scrollTop = 0;
  }

  function showCase(row) {
    const video = data.videos[row.parent];
    const dialog = $("details");
    let chapters = "";
    if (video) {
      const list = idx.byVideo.get(row.parent);
      const inView = results.videos.get(row.parent) || [];
      const matching = inView.includes(row) && inView.length < list.length;
      if (list.length > 1) {
        const subset = matching ? list.filter(x => inView.includes(x)) : list;
        const taskButton = item => `<button data-case="${item.id}" aria-pressed="${item.id === row.id}">
            <time>${moment(item).start ? time(moment(item).start) : t("Full", "全片")}</time>
            <span>${title(item)}</span></button>`;
        chapters = `<div class="chapters"><h3>${matching ? t("Matching tasks", "筛选命中的任务") :
          t("Tasks in this video", "同一原片的任务")}</h3>${subset.map(taskButton).join("")}`;
        if (matching) {
          chapters += `<details><summary>${t("Other tasks in this recording", "这条原片中的其他任务")} · ${list.length - subset.length}</summary>
            ${list.filter(x => !inView.includes(x)).map(taskButton).join("")}</details>`;
        }
        chapters += "</div>";
      }
    }
    const action = video
      ? `<a class="primary" ${sourceLink(moment(row).watch)}>${icon("play")}${txt(watchLabel(video))}</a>` : "";
    const source = row.source.unavailable
      ? `<span class="muted">${posted(row)}</span>`
      : video?.url === row.source.url ? "" :
        `<a class="${video ? "text" : "primary"}" ${sourceLink(row.source.url)}>${t("Original post", "原始记录")} ${icon("jump")}</a>`;
    const reference = row.reference || row.replay;
    const ref = reference ? `<a class="text" ${sourceLink(reference[2])}>${txt(t(reference[0], reference[1]))} ↗</a>` : "";
    const videoBy = video && video.url !== row.source.url ? `<p class="muted">${t("Recording by", "录屏作者")} ${txt(video.credit)}</p>` : "";
    const topic = label(data.categories[row.category].topics[row.topic]);
    const timing = video ? [time(video.seconds), cue(row)].filter(Boolean).join(" · ") : "";
    const posterLink = data.guides[row.id] && video?.poster ?
      ` · <a class="text" ${sourceLink(video.poster)}>${t("Original thumbnail", "原片封面")} ↗</a>` : "";
    dialog.innerHTML = `<div class="modal-top">
        <span>${row.id} <span class="slash">/</span> ${txt(categoryName(row))}</span>
        <button data-copy class="icon" aria-label="${t("Copy case link", "复制案例链接")}">${icon("link")}</button>
        <button data-close class="icon close" aria-label="${t("Close", "关闭")}" autofocus>${icon("close")}</button></div>
      <div class="case-body">
        <div class="meta"><span>${txt(topic)}${env(row) ? " · " + env(row) : ""}</span>${status(row)}</div>
        <h2 id="case-title">${title(row)}</h2>
        <div class="author">${txt(row.source.credit)} · ${txt(row.source.platform)} · ${txt(row.source.date)}</div>
        ${video ? artwork(row, true) : ""}
        ${video ? `<div class="timing">${t("Length", "片长")} ${txt(timing)}${posterLink}</div>` : ""}
        ${videoBy}
        <p class="summary">${txt(row[state.lang].summary)}</p>
        ${evidence(row, true)}
        <div class="tags">${row.tags.map(tag => `<button data-use-app="${txt(tag)}">${txt(tag)} ${icon("arrow")}</button>`).join("")}</div>
        <div class="case-actions">${action}${source}${ref}</div>
        ${row.searchTitle ? `<p class="muted source-hint">${t("If the link fails, sign in to Xiaohongshu and search for", "若原帖打不开，可登录小红书后搜索")}
          <bdi>${txt(row.searchTitle)}</bdi></p>` : ""}
        ${chapters}
        <a class="correction" ${sourceLink(repo + "/issues/new?template=correction.yml&case=" + row.id)}>
          ${t("Suggest a correction or report a broken link", "反馈勘误或失效链接")} ↗</a>
      </div>`;
    if (!dialog.open) dialog.showModal();
    dialog.scrollTop = 0;
    dialog.querySelector("[data-close]").focus({preventScroll: true});
  }

  function updateUrl(push = false) {
    if (location.protocol === "file:") return;
    const url = new URL(location.href);
    url.search = Library.params(state);
    url.hash = "";
    if (push) history.pushState({ detail: true }, "", url);
    else history.replaceState(history.state, "", url);
  }

  function openCase(id, target) {
    const push = !state.id;
    if (push) activeCard = target;
    state.id = id;
    updateUrl(push);
    showCase(idx.byID.get(id));
  }

  function closeCase() {
    if (history.state?.detail) {
      history.back();
      return;
    }
    state.id = "";
    $("details").close();
    updateUrl();
    activeCard?.focus({preventScroll: true});
  }

  function update(changes, {typing = false} = {}) {
    const next = {...state, ...changes};
    if (next.view === "videos" && next.platform === "post") next.platform = "";
    if (changes.basis === "reported") {
      next.platform = "";
      next.view = "cases";
    } else if (changes.view === "videos" && next.basis === "reported") next.basis = "";
    if (changes.basis === "recorded" && next.platform === "post") next.platform = "";
    if (changes.platform && (next.basis === "reported" || next.basis === "recorded")) next.basis = "";
    state = Library.read(new URLSearchParams(next), idx);
    updateUrl();
    if (!typing) controls();
    refresh();
  }

  function reset() {
    const keep = {lang: state.lang, view: state.view};
    state = Library.read(new URLSearchParams(keep), idx);
    update({});
  }

  async function copySelection() {
    const url = new URL(location.protocol === "file:" ? data.site : location.href);
    url.search = Library.params(state);
    url.hash = "";
    try {
      await navigator.clipboard.writeText(url.href);
      ($("details").open ? $("details") : document.body).append(toast);
      toast.textContent = t("Link copied", "链接已复制");
      toast.hidden = false;
      clearTimeout(timer);
      timer = setTimeout(() => { toast.hidden = true; document.body.append(toast); }, 2000);
    } catch {
      window.prompt(t("Copy this link", "复制链接"), url.href);
    }
  }

  document.addEventListener("click", event => {
    const target = event.target.closest("button");
    if (!target) return;
    const keys = target.dataset;
    if (target.id === "more") drawCards(true);
    if (target.id === "filters") {
      $("library").scrollIntoView();
      $("library").focus({preventScroll: true});
    }
    if (keys.case) openCase(keys.case, target);
    if ("track" in keys) {
      update({track: keys.track, basis: "", view: "cases"});
      $("tracks").querySelector("[aria-pressed=true]").focus({preventScroll: true});
    }
    if (keys.view) {
      update({view: keys.view});
      document.querySelector(`[data-view="${keys.view}"]`).focus({preventScroll:true});
    }
    if ("group" in keys) {
      update({group: keys.group, category: "", topic: "", env: ""});
      document.querySelector(`[data-group="${keys.group}"]`).focus({preventScroll:true});
    }
    if ("reset" in keys || target.id === "clear") reset();
    if ("app" in keys || "appGroup" in keys) {
      $("picker").close();
      const available = keys.appGroup ? appCounts.groups.has(keys.appGroup) : appCounts.counts.has(keys.app);
      update({app: keys.app || "", appGroup: keys.appGroup || "", view: available ? state.view : "cases"});
    }
    if (keys.useApp) {
      const app = keys.useApp;
      $("details").close();
      if (location.protocol !== "file:") history.replaceState(null, "", location.href);
      state = Library.read(new URLSearchParams({lang: state.lang, view: "cases", app}), idx);
      update({});
      $("library").scrollIntoView();
    }
    if ("close" in keys) {
      if ($("picker").open) $("picker").close();
      else closeCase();
    }
    if ("copy" in keys || target.id === "share") copySelection();
    if (["prev", "next"].includes(target.id)) changeSlide(target.id);
    if (target.id === "language") {
      state.lang = t("zh", "en");
      translate();
      if (proposing) {
        if (location.protocol !== "file:") history.replaceState(null, "", $("contribute").href);
        translateProposal();
      } else {
        featured(); update({});
      }
    }
    if (target.id === "theme") {
      dark = !dark;
      theme();
      try { localStorage.setItem("awesome-skydive-theme", dark ? "dark" : "light"); } catch { /* Private mode. */ }
    }
    if (target.id === "apps") {
      $("app-search").value = "";
      $("app-section").value = state.appGroup;
      appCounts = Library.appCounts(idx, state);
      allCounts = state.view === "cases" ? appCounts : Library.appCounts(idx, {...state, view: "cases"});
      pickApps();
      $("picker").showModal();
    }
  });

  translate();
  if (proposing) {
    translateProposal = mountProposal({$, data, idx, t, label, repo, file, state, option, txt});
    return;
  }
  for (const key of ["basis", "category", "topic", "env", "outcome", "platform", "source", "order", "collection"]) {
    $(key).addEventListener("change", event => {
      const change = {[key]: event.target.value};
      if (key === "category") Object.assign(change, {group: "", topic: "", env: ""});
      update(change);
    });
  }
  $("search").addEventListener("input", event => update({q: event.target.value}, {typing:true}));
  $("app-search").addEventListener("input", pickApps);
  $("app-section").addEventListener("change", pickApps);
  $("app-search").addEventListener("keydown", event => {
    if (event.key === "Enter" && !event.isComposing) {
      event.preventDefault();
      document.querySelector("#app-results button")?.click();
    }
  });
  document.addEventListener("keydown", event => {
    if (event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey &&
        !event.target.matches("input,select,textarea") && !document.querySelector("dialog[open]")) {
      event.preventDefault();
      $("search").focus();
    }
  });
  $("details").addEventListener("cancel", event => { event.preventDefault(); closeCase(); });
  for (const dialog of [$("picker"), $("details")]) {
    dialog.addEventListener("click", event => {
      if (event.target !== dialog) return;
      const b = dialog.getBoundingClientRect();
      if (event.clientX < b.left || event.clientX > b.right || event.clientY < b.top || event.clientY > b.bottom) {
        if (dialog === $("picker")) dialog.close();
        else closeCase();
      }
    });
  }
  window.addEventListener("popstate", () => {
    const prev = state;
    state = readUrl();
    if (state.id) showCase(idx.byID.get(state.id));
    else {
      $("details").close();
      activeCard?.focus({preventScroll: true});
    }
    if (Object.keys(state).some(k => k !== "id" && state[k] !== prev[k])) {
      translate(); featured(); controls(); refresh();
    }
  });
  featured();
  controls();
  refresh();
  if (state.id) showCase(idx.byID.get(state.id));
  else {
    const pickApp = new URLSearchParams(location.search).get("pick") === "apps";
    if (pickApp || Library.fields.some(k => state[k]) || state.view === "cases") $("library").scrollIntoView();
    if (pickApp) {
      updateUrl();
      $("apps").click();
    }
  }
})();
