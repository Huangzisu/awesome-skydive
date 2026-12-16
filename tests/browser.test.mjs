/* Exercise the deployed file in Chrome without contacting any creator or media CDN. */
import {after, before, test} from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {chromium} from "playwright-core";

const html = readFileSync(new URL("../_site/index.html", import.meta.url), "utf8");
const data = JSON.parse(html.match(/id="dataset">([^<]+)<\/script>/)[1]);
const byID = new Map(data.cases.map(row => [row.id, row]));
const base = "https://example.test/awesome-skydive/";
let browser;

before(async () => {
  browser = await chromium.launch({channel: "chrome", headless: true});
});
after(async () => { await browser?.close(); });

for (const width of [390, 1366]) {
  test(`browse, filter, share and reopen tasks at ${width}px`, async t => {
    const page = await browser.newPage({
      viewport: {width, height: 844},
      locale: width < 600 ? "zh-CN" : "en-US",
      colorScheme: width < 600 ? "dark" : "light",
      permissions: ["clipboard-write", "clipboard-read"]
    });
    t.after(() => page.close());
    page.setDefaultTimeout(6000);
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    await page.route("**/*", route => {
      const request = route.request();
      if (request.isNavigationRequest() && request.url().startsWith(base)) {
        return route.fulfill({body: html, contentType: "text/html; charset=utf-8"});
      }
      return route.abort();
    });
    const find = selector => page.locator(selector);
    const param = name => new URL(page.url()).searchParams.get(name);
    const fits = async () => assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.goto(base);
    await find("#views button").first().waitFor();
    await fits();
    assert.equal(await find("html").getAttribute("lang"), width < 600 ? "zh-CN" : "en");
    await find("#language").click();
    assert.equal(await find("html").getAttribute("lang"), width < 600 ? "en" : "zh-CN");
    // Missing cover images must not disable the original source link.
    const language = width < 600 ? "en" : "zh";
    const pager = await find("#next").boundingBox();
    for (const spot of data.spotlights) {
      const row = byID.get(spot.id);
      assert.equal(await find("#featured h2:visible").innerText(), spot[language][0]);
      assert.equal(await find("#featured .feature-info").getAttribute("data-case"), row.id);
      assert.equal(await find("#featured a.art").getAttribute("href"), row.watch);
      assert.equal(await find("#featured a.primary").getAttribute("href"), row.watch);
      assert.ok(Math.abs((await find("#next").boundingBox()).y - pager.y) < 1);
      assert.match(await find("#featured .brand-tag").innerText(), /^(From |来源 )/);
      assert.match(await find("#featured .runtime").innerText(), /^(Length |全长 )/);
      if (row.id === "SD-547") {
        assert.equal(await find("#featured .brand-tag").innerText(), language === "en" ? "From X" : "来源 X");
        assert.match(await find("#featured .runtime").innerText(), /0:40$/);
        assert.match(await find("#featured .eyebrow").innerText(), /0:15$/);
        assert.deepEqual(await find("#featured .guide-step time").allTextContents(), ["0:15","0:29","0:32"]);
        await find(".feature-info").click();
        assert.equal(await find("#details .primary").getAttribute("href"), row.watch);
        assert.equal(await find("#details .timing a").getAttribute("href"), data.videos[row.parent].poster);
        await page.keyboard.press("Escape");
        await find("#details").waitFor({state: "hidden"});
      }
      await fits();
      await find("#next").click();
    }
    const firstCards = await find("#grid .card").evaluateAll(cards => cards.map(card => ({
      id: card.dataset.row,
      link: card.querySelector("a.art")?.getAttribute("href"),
      guide: card.querySelector(".scene-guide strong")?.textContent,
      steps: card.querySelectorAll(".guide-step").length
    })));
    for (const {id, link, guide, steps} of firstCards) {
      assert.equal(link, byID.get(id).watch);
      assert.equal(guide, data.guides[id]?.title[language === "en" ? 0 : 1]);
      assert.equal(steps, data.guides[id]?.steps.length ?? 0);
    }
    await find("#filters").click();
    assert.ok(await find("#library").evaluate(e => e.getBoundingClientRect().top < 75));

    const cards = find("#grid article");
    const initial = await cards.count();
    await find("#more").click();
    assert.ok(await cards.count() > initial);
    await cards.last().locator(".card-title").click();
    assert.equal(param("id"), await cards.last().getAttribute("data-row"));
    await page.keyboard.press("Escape");
    await find("#details").waitFor({state: "hidden"});
    assert.ok(await cards.count() > initial);

    await find("#category").selectOption("robotics");
    await find("#env").selectOption("hardware");
    assert.equal(param("env"), "hardware");
    assert.ok(await cards.count());
    await fits();
    await find("#clear").click();
    await find("#apps").click();
    await find("#app-section").selectOption("robotics");
    await find('[data-app-group="robotics"]').click();
    assert.equal(param("appGroup"), "robotics");
    await find("#apps").click();
    await find("#app-section").selectOption("");
    await find("#app-search").fill("Microsoft Excel");
    await page.keyboard.press("Enter");
    await find("#picker").waitFor({state:"hidden"});
    assert.equal(param("app"), "Excel");
    assert.equal(param("appGroup"), null);
    await find('[data-view="cases"]').click();
    await find("#source").selectOption("Reddit");
    assert.ok(await cards.count());
    await find("#share").click();
    await find("#toast").waitFor();
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), page.url());

    await page.goto(base + "?lang=zh&category=travel&q=YLgachxBf2Q");
    assert.equal(await cards.count(), 1);
    await find(".card-title").click();
    await find('#details [data-case="SD-611"]').click();
    assert.match(await find("#details .primary").getAttribute("href"), /[?&]t=361s$/);
    assert.equal(param("id"), "SD-611");
    await page.reload();
    await find("#details[open]").waitFor();
    assert.match(await find("#details .primary").getAttribute("href"), /[?&]t=361s$/);
    await fits();

    await page.goto(base + "?lang=" + language + "&track=field");
    assert.equal(await find('[data-track="field"]').getAttribute("aria-pressed"), "true");
    assert.equal(await find('[data-view="cases"]').getAttribute("aria-pressed"), "true");
    await find("#basis").selectOption("account");
    assert.equal(param("basis"), "account");
    await cards.first().locator(".card-title").click();
    assert.ok(await find("#details .scope").isVisible());
    await fits();
    await page.keyboard.press("Escape");
    await find('[data-track="demo"]').click();
    assert.equal(param("basis"), null);
    await find("#basis").selectOption("reported");
    assert.ok(await cards.count());
    assert.equal(await find("#grid .recording").count(), 0);
    await find("#basis").selectOption("sample");
    assert.ok((await cards.evaluateAll(nodes => nodes.map(n => n.dataset.row))).every(id => byID.get(id).sample));
    await find('[data-view="videos"]').click();
    await page.reload();
    assert.equal(await find('[data-view="videos"]').getAttribute("aria-pressed"), "true");
    assert.equal(await find("#basis").inputValue(), "sample");
    await fits();
    await find("#clear").click();
    await find('[data-track="archive"]').click();
    assert.equal(param("track"), "archive");
    await fits();
    await page.goto(base + "?lang=" + language + "&track=field&id=SD-759");
    assert.equal(await find("#details .scope a").getAttribute("href"), byID.get("SD-759").field.role_url);
    assert.equal(await find("#details .case-actions .primary").getAttribute("href"), byID.get("SD-759").source.url);
    await fits();
    await page.goto(base + "?lang=" + language + "&track=field&id=SD-886");
    await find("#details[open]").waitFor();
    await find("#details .chapters summary").click();
    await find('#details [data-case="SD-1022"]').click();
    assert.match(await find("#details .timing").innerText(), /3:51/);
    assert.match(await find("#details .track-mark").innerText(), /Sample data|测试数据/);
    assert.equal(await find("#details .scope").count(), 0);
    await fits();
    await page.goto(base + "?lang=" + language + "&track=demo&id=SD-1020");
    await find("#details[open]").waitFor();
    assert.equal(await find("#details .source-hint bdi").innerText(), byID.get("SD-1020").searchTitle);
    assert.equal(await find("#details .case-actions .text").getAttribute("href"), byID.get("SD-1020").reference[2]);
    await fits();
    await page.goto(base + "?lang=en&platform=Blog");
    await find(".card-title").first().click();
    assert.equal(await find("#details .primary").innerText(), "Watch in the original post");
    assert.equal(await find("#details .primary").getAttribute("href"), await find(".card .art").first().getAttribute("href"));
    await page.keyboard.press("Escape");
    await find("#contribute").click();
    await find("#proposal").waitFor();
    assert.equal(param("submit"), "pr");
    assert.ok(await find("#library").isHidden());
    assert.match(await find("#compare").getAttribute("href"), /\/awesome-skydive\/compare$/);
    assert.match(await find("#suggest").getAttribute("href"), /\/issues\/new/);
    const field = key => find(`#draft [name="${key}"]`);
    await field("url").fill("https://youtu.be/YLgachxBf2Q?t=6m1s");
    assert.equal(await field("platform").inputValue(), "YouTube");
    assert.equal(await field("start").inputValue(), "361");
    assert.ok(await field("duration").isHidden());
    assert.ok(await find("#related a").count() >= 2);
    await field("category").selectOption("travel");
    await field("topic").selectOption("itinerary");
    await field("closest").selectOption("SD-611");
    for (const [key, value] of Object.entries({
      credit: "晓辉博士", date: "2026-12-15", apps: "Google Maps + Chrome", distinct: "Local form test",
      enTitle: "Verify a draft", enSummary: "Private draft text", zhTitle: "验证草稿", zhSummary: "仅用于测试"
    })) await field(key).fill(value);
    await find("#language").click();
    assert.equal(await field("topic").inputValue(), "itinerary");
    await find("#draft [type=submit]").click();
    await find("#ready").waitFor();
    await fits();
    const draft = await find("#draft-json").inputValue();
    assert.deepEqual(JSON.parse(draft).video, {of:"SD-248", start:361});
    assert.match(JSON.parse(draft).distinct, /^SD-611 /);
    assert.equal(JSON.parse(draft).id, undefined);
    const edit = new URL(await find("#new-file").getAttribute("href"));
    assert.equal(edit.origin + edit.pathname, "https://github.com/Wanli-Lee/awesome-skydive/new/main/submissions");
    assert.match(edit.search, /^\?filename=travel-itinerary-[0-9a-f]{8}\.json$/);
    assert.equal(edit.searchParams.get("filename"), await find("#download-file").getAttribute("download"));
    assert.equal(param("submit"), "pr");
    assert.ok(!page.url().includes("Private"));
    await find("#copy-file").click();
    await page.waitForFunction(() => document.getElementById("copy-status").textContent);
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), draft);
    await field("zhTitle").fill("新版本");
    assert.ok(await find("#ready").isHidden());
    assert.equal(await find("#new-file").getAttribute("href"), null);
    assert.deepEqual(errors, []);
  });
}
