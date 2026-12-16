/* Render the contributor's draft locally. No OAuth, GitHub writes or background uploads. */
function mountProposal({$, data, idx, t, label, repo, file, state, option, txt}) {
  const form = $("draft");
  const field = name => form.elements.namedItem(name);
  const lookup = Proposal.index(data);
  let download, source;
  const errors = {
    url: ["Enter a public HTTPS link without credentials.", "请填写不含登录凭证的公开 HTTPS 链接。"],
    x: ["Use the original X status URL with the author’s handle.", "请填写包含作者账号的 X 原帖链接。"],
    youtube: ["Use a YouTube watch link or a youtu.be video link.", "请填写 YouTube 原片或 youtu.be 视频链接。"],
    bilibili: ["Use the video’s BV link, including the part number if needed.", "请填写 B 站 BV 原链，分 P 视频保留分集号。"],
    short: ["Paste the final public URL instead of the shortened link.", "请打开短链接后粘贴完整原链。"],
    platform: ["Check the platform against the source link.", "请核对平台与原始链接是否一致。"],
    category: ["Choose a category and a matching task.", "请选择场景和对应的子主题。"],
    environment: ["Choose real hardware or simulation.", "请选择真机或仿真。"],
    date: ["Use the date the source was published.", "请填写原帖发布日期。"],
    time: ["Use seconds, m:ss or h:mm:ss. Duration must be positive.", "时间请填秒数、分:秒或时:分:秒。时长需大于零。"],
    start: ["The start time must be before the end of the recording.", "起点须早于原片结束时间。"],
    attachment: ["Use a positive whole number for the clip.", "片段序号须为正整数。"],
    embedded: ["This embedded clip is already listed. Link the existing case in a lead for review.", "文内的这段视频已收录。可用线索入口附上已有案例编号，由维护者核对。"],
    duplicate: ["This source already has that title. Check the existing case before submitting.", "同一来源已有同名任务，请先核对已有案例。"],
    distinct: ["Pick a related case and describe the different goal.", "请选择已有案例并说明这次的目标有何不同。"],
    plain: ["Fill in each field using plain text. Avoid HTML, table separators and Markdown links.", "请用纯文本填全各项。不要使用 HTML、表格分隔符或 Markdown 链接。"]
  };
  const errorText = key => label(errors[key] || errors.plain);
  const select = (name, html, fallback = "") => {
    const el = field(name), current = el.value;
    el.innerHTML = html;
    el.value = [...el.options].some(o => o.value === current) ? current : fallback;
  };
  const show = (id, visible) => {
    $(id).hidden = !visible;
    $(id).querySelectorAll("input,select").forEach(input => { input.disabled = !visible; });
  };
  const options = entries => Object.entries(entries).map(([value, names]) => option(value, label(names))).join("");
  const empty = () => option("", t("Choose…", "请选择"));
  const caseUrl = id => `?lang=${state.lang}&view=cases&id=${id}`;

  function tasks() {
    const category = field("category").value;
    const topics = data.categories[category]?.topics || {};
    const keys = Object.keys(topics);
    select("topic", empty() + options(topics), keys.length === 1 ? keys[0] : "");
    show("robot-kind", category === "robotics");
    field("environment").required = category === "robotics";
  }

  function clip() {
    const platform = source?.platform;
    const timed = ["YouTube", "Bilibili"].includes(platform);
    const active = timed || field("video").checked;
    const number = Number(field("attachment").value || 1);
    const parent = source?.recordings.find(id => timed || (data.videos[id].attachment || 1) === number);
    show("has-video", !timed);
    show("clip", active);
    show("clip-number", active && !timed);
    show("clip-length", active && !parent);
    show("clip-start", active && (timed || platform === "X"));
    show("observed", active && platform === "YouTube" && !parent);
    field("duration").required = active && !parent;
    $("clip-hint").textContent = parent
      ? t(`Reusing ${parent}. Enter the time of the new task, if known.`, `复用原片 ${parent}。可以填写新任务的起点。`)
      : t("Use seconds or m:ss. Leave the start blank if uncertain.", "可填秒数或分:秒，起点不确定时留空。");
  }

  function sourceFields() {
    const raw = field("url").value.trim();
    let error;
    try { source = Proposal.inspect(raw, lookup); }
    catch (e) { source = null; error = raw && errorText(e.message); }
    for (const [name, value, locked] of [["platform", source?.suggested, source?.platform], ["credit", source?.credit, source?.credit]]) {
      const el = field(name);
      if (locked || !el.value || el.value === el.dataset.auto) el.value = value || "";
      el.dataset.auto = value || "";
      el.readOnly = Boolean(locked);
    }
    const matches = source?.matches || [];
    const box = $("related");
    box.hidden = !(matches.length || error);
    box.textContent = error || "";
    show("difference", Boolean(matches.length));
    field("distinct").required = Boolean(matches.length);
    if (matches.length) {
      box.textContent = t("Already in the library. Check for a different task.", "这个来源已经收录，请先核对任务是否不同。");
      const links = matches.map(id => {
        const title = idx.byID.get(id)[state.lang].title;
        return `<a class="text" href="${caseUrl(id)}" target="_blank" rel="noopener">${id} · ${txt(title)} ↗</a>`;
      });
      box.insertAdjacentHTML("beforeend", links.join(""));
      select("closest", matches.map(id => option(id, id + " · " + idx.byID.get(id)[state.lang].title)).join(""), matches[0]);
    }
    clip();
  }

  function language() {
    document.title = t("Submit via PR", "通过 PR 投稿") + " · Awesome Skydive";
    const skip = document.querySelector(".skip");
    skip.href = "#draft";
    skip.textContent = t("Skip to the submission form", "跳到投稿表单");
    $("browse").href = $("home").href;
    $("pr-docs").href = file("CONTRIBUTING");
    $("submit").href = file("CONTRIBUTING");
    $("submit").textContent = t("Contributor guide ↗","贡献指南 ↗");
    $("copy-status").textContent = "";
    $("pr-error").hidden = true;
    select("category", empty() + data.groups.map(g =>
      `<optgroup label="${txt(g[state.lang])}">${g.categories.map(k => option(k, data.categories[k][state.lang])).join("")}</optgroup>`
    ).join(""));
    select("environment", empty() + options(data.environments));
    select("status", options(data.status), "unknown");
    tasks();
    sourceFields();
  }

  function clearPreview() {
    $("pr-error").hidden = true;
    if (!download) return;
    URL.revokeObjectURL(download);
    download = null;
    $("ready").hidden = true;
    $("copy-status").textContent = "";
    $("draft-json").value = "";
    $("new-file").removeAttribute("href");
    $("download-file").removeAttribute("href");
  }

  $("catalog-title").hidden = $("library").hidden = $("contribute").hidden = $("filters").hidden = true;
  $("proposal").hidden = false;
  $("compare").href = repo + "/compare";
  $("suggest").href = data.issue;
  $("platform-list").innerHTML = [...idx.sources.keys()].sort().map(v => option(v,v)).join("");
  $("app-list").innerHTML = [...idx.apps.keys()].sort().map(v => option(v,v)).join("");
  language();

  form.addEventListener("input", clearPreview);
  form.addEventListener("change", clearPreview);
  field("category").addEventListener("change", () => { field("topic").value = ""; tasks(); });
  field("url").addEventListener("input", () => {
    const previous = source;
    sourceFields();
    if (previous?.key !== source?.key) {
      field("attachment").value = "1";
      field("duration").value = "";
      field("observed").checked = field("video").checked = false;
      clip();
    }
    if (previous?.key !== source?.key || previous?.start !== source?.start) {
      field("start").value = source?.start || "";
    }
  });
  field("video").addEventListener("change", clip);
  field("attachment").addEventListener("input", clip);
  form.addEventListener("submit", event => {
    event.preventDefault();
    clearPreview();
    try {
      const result = Proposal.prepare(Object.fromEntries(new FormData(form)), idx, lookup);
      $("draft-path").textContent = "submissions/" + result.file;
      $("draft-json").value = result.body;
      download = URL.createObjectURL(new Blob([result.body], {type:"application/json"}));
      $("download-file").href = download;
      $("download-file").download = result.file;
      $("new-file").href = repo + "/new/main/submissions?filename=" + encodeURIComponent(result.file);
      $("ready").hidden = false;
      $("ready").focus({preventScroll:true});
      $("ready").scrollIntoView({block:"nearest"});
    } catch (error) {
      $("pr-error").textContent = errorText(error.message);
      $("pr-error").hidden = false;
      $("pr-error").scrollIntoView({block:"center"});
    }
  });
  $("copy-file").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText($("draft-json").value);
      $("copy-status").textContent = t("Copied. Paste it into the new file.", "已复制，粘贴到新文件即可。");
    } catch {
      $("draft-json").select();
      $("copy-status").textContent = t("Select Copy or press Ctrl/Cmd+C.", "请点拷贝或按 Ctrl/Cmd+C。");
    }
  });
  return language;
}
