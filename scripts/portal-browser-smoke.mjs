import { chromium } from "playwright";
import { mkdir } from "node:fs/promises";
const origin = "http://127.0.0.1:8765";
const browser = await chromium.launch({ headless: true });
await mkdir("portal-preview", { recursive: true });
const variants = [
  { name: "desktop-zh-light", width: 1440, height: 900, lang: "zh", theme: "light" },
  { name: "desktop-en-dark", width: 1280, height: 900, lang: "en", theme: "dark" },
  { name: "tablet-en-light", width: 768, height: 1024, lang: "en", theme: "light" },
  { name: "mobile-zh-dark", width: 375, height: 812, lang: "zh", theme: "dark" },
  { name: "narrow-en-dark", width: 320, height: 700, lang: "en", theme: "dark" }
];
const check = (condition, message) => { if (!condition) throw new Error(message); };
const errors = [];
try {
  for (const v of variants) {
    const ctx = await browser.newContext({ viewport: { width: v.width, height: v.height }, colorScheme: v.theme, reducedMotion: "reduce" });
    await ctx.addInitScript(({lang,theme}) => {
      if (!localStorage.getItem("tl-theme")) localStorage.setItem("tl-theme", theme);
      if (!localStorage.getItem("tl-lang-override-v2")) localStorage.setItem("tl-lang-override-v2", lang);
    }, v);
    await ctx.route("**/*", route => route.request().url().startsWith(origin + "/") ? route.continue() : route.abort());
    const page = await ctx.newPage();
    for (const path of ["/", "/software/", "/books/", "/articles/"]) {
      try {
        const response = await page.goto(origin + path, { waitUntil: "domcontentloaded" });
        check(response?.ok(), "missing route");
        await page.waitForFunction(({lang,theme}) => {
          const root = document.documentElement;
          const h = document.querySelector("h1");
          const d = JSON.parse(document.querySelector("#kit-i18n").textContent);
          return root.lang === (lang === "zh" ? "zh-CN" : "en") && root.dataset.theme === theme && h.textContent.trim() === d[lang][h.dataset.i18n];
        }, v);
        await page.evaluate(() => document.fonts.ready);
        const state = await page.evaluate(() => ({
          width: document.documentElement.scrollWidth,
          viewport: innerWidth,
          broken: [...document.images].filter(i => i.complete && !i.naturalWidth).map(i=>i.src),
          nav: [...document.querySelectorAll(".kit-nav-links a")].map(a=>({href:a.getAttribute("href"), visible: !!a.getClientRects().length}))
        }));
        check(state.width <= state.viewport + 2, "horizontal overflow: " + state.width);
        check(state.broken.length === 0, "broken image: " + state.broken.join(", "));
        check(state.nav.length === (path === "/" ? 0 : 3) && state.nav.every(a=>a.visible), "primary navigation missing or hidden");
        if (path === "/") {
          check(await page.locator(".home-work").count() === 2, "missing creator routes");
          check(await page.locator(".home-qr-content img").count() === 2, "missing QR images");
          check(await page.locator(".home-platform").count() === 7, "missing channels");
          const qrDetails = page.locator(".home-qr");
          check(await qrDetails.count() === 2, "missing QR disclosures");
          check(await page.locator(".home-qr[open]").count() === 0, "QR details should start collapsed");
          for (const details of await qrDetails.all()) {
            const summary = details.locator("summary");
            await summary.scrollIntoViewIfNeeded();
            await summary.focus();
            await summary.press("Enter");
            check(await details.evaluate(el => el.open), "QR detail did not open with keyboard");
            const img = details.locator("img");
            check(await img.isVisible(), "expanded QR image hidden");
            await img.scrollIntoViewIfNeeded();
            await img.evaluate(el => el.decode());
            check(await img.evaluate(el => el.naturalWidth > 0), "invalid QR image");
            check(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 2),
              "expanded QR causes horizontal overflow");
            await summary.focus();
            await summary.press("Space");
            check(!(await details.evaluate(el => el.open)), "QR detail did not collapse with keyboard");
          }
          check(await page.locator(".home-qr[open]").count() === 0, "QR details not collapsed");
          await page.evaluate(() => scrollTo(0,0));
        }
        if (path === "/books/") check(await page.locator(".product-card").count() >= 6, "missing book cards");
        await page.screenshot({ path: "portal-preview/" + v.name + "-" + (path.split("/")[1] || "home") + ".png", fullPage: path === "/", animations: "disabled" });
        console.log("PASS", v.name, path);
      } catch (err) {
        errors.push(v.name + " " + path + ": " + err.message);
        await page.screenshot({path:"portal-preview/" + v.name + "-" + (path.split("/")[1] || "home") + "-failed.png", fullPage:true}).catch(()=>{});
      }
    }
    await ctx.close();
  }
  const ctx = await browser.newContext({ viewport: { width: 375, height: 812 }, locale: "zh-CN", colorScheme: "light" });
  await ctx.route("**/*", route => route.request().url().startsWith(origin + "/") ? route.continue() : route.abort());
  const page = await ctx.newPage();
  try {
    await page.goto(origin + "/");
    await page.locator(".kit-lang-btn").click();
    await page.locator('[data-kit-lang="en"]').click();
    await page.waitForFunction(() => document.documentElement.lang === "en" && document.querySelector("h1").textContent.includes("TurLamAI"));
    const before = await page.evaluate(() => document.documentElement.dataset.theme);
    await page.locator(".kit-theme-toggle").click();
    const after = before === "dark" ? "light" : "dark";
    await page.waitForFunction(t=>document.documentElement.dataset.theme===t,after);
    await page.locator('.home-work[href="/books/"]').click();
    await page.waitForURL(origin + "/books/");
    await page.waitForFunction(t=>document.documentElement.lang === "en" && document.documentElement.dataset.theme === t,after);
    await page.locator('.kit-nav-links a[href="/software/"]').click();
    await page.waitForURL(origin + "/software/");
    await page.waitForFunction(t=>document.documentElement.lang === "en" && document.documentElement.dataset.theme === t,after);
    await page.locator('.kit-nav-links a[href="/articles/"]').click();
    await page.waitForURL(origin + "/articles/");
    await page.waitForFunction(t=>document.documentElement.lang === "en" && document.documentElement.dataset.theme === t,after);
    await page.locator('.kit-nav .kit-brand').click();
    await page.waitForURL(origin + "/");
    check(await page.locator("#wechat").isVisible(),"platform section unavailable");
    console.log("PASS language/theme controls and mobile navigation");
  } catch(err) { errors.push("controls: " + err.message); }
  await ctx.close();
} finally { await browser.close(); }
if (errors.length) throw new Error(errors.join("\n"));
console.log("Portal browser smoke passed.");
