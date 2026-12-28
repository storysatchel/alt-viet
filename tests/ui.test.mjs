// Structure, accessibility and behaviour checks on the built site (docs/) and on
// the page script. Run after ./build:  node --test tests/ui.test.mjs
import {strict as assert} from "node:assert";
import {existsSync, readdirSync, readFileSync} from "node:fs";
import {dirname, join} from "node:path";
import {test} from "node:test";
import {fileURLToPath} from "node:url";
import {createRequire} from "node:module";
import {JSDOM} from "jsdom";

globalThis.__WORKSHOP_TEST__ = true;
const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const docs = join(root, "docs");
const require = createRequire(import.meta.url);
const axeSource = readFileSync(require.resolve("axe-core/axe.min.js"), "utf8");
const {
  glossId, describeGloss, langForTarget, markLanguages, buildViewControls, installPopovers, VIEW_OPTIONS,
} = await import(join(root, "src", "assets", "workshop.mjs"));

assert.ok(existsSync(join(docs, "index.html")), "docs/ is missing: run ./build first");
const pages = readdirSync(docs).filter((f) => f.endsWith(".html")).sort();
const glosses = JSON.parse(readFileSync(join(root, "src", "assets", "glosses.json"), "utf8"));

function load(name, options = {}) {
  return new JSDOM(readFileSync(join(docs, name), "utf8"), {url: `https://example.test/alt-viet/${name}`, ...options});
}

test("pure helpers", () => {
  assert.equal(glossId("boat_01#CAP"), "boat_01");
  assert.equal(describeGloss("boat_01#CAP", glosses), "boat, watercraft (n) Sino-Vietnamese");
  assert.equal(describeGloss("nope_99", glosses), "");
  assert.equal(langForTarget("au-target au-ipa_dn"), "vi-fonipa");
  assert.equal(langForTarget("au-target-inline au-dn"), "vi");
  assert.equal(langForTarget("something-else"), "");
});

test("the ten expected pages were built, in navigation order", () => {
  const order = readFileSync(join(root, "src", "order.txt"), "utf8").trim().split("\n");
  assert.deepEqual(order.slice().sort(), pages.slice().sort());
  assert.equal(order.length, 10);
});

for (const name of pages) {
  test(`${name}: document structure`, () => {
    const {document} = load(name).window;
    assert.equal(document.documentElement.lang, "en");
    assert.ok(document.title.trim().length > 0);
    assert.ok(document.querySelector('meta[name="viewport"]'), "viewport meta for mobile");
    assert.ok(document.querySelector('a.skip-link[href="#content"]'));
    assert.ok(document.getElementById("content"));
    assert.equal(document.querySelectorAll("main").length, 1);
    for (const nav of document.querySelectorAll("nav")) assert.ok(nav.getAttribute("aria-label"), "unlabelled <nav>");
    // heading levels never skip downwards
    let last = 0;
    for (const h of document.querySelectorAll("h1, h2, h3, h4")) {
      const level = Number(h.tagName[1]);
      assert.ok(level <= last + 1, `${name}: ${h.tagName} "${h.textContent.trim()}" follows h${last}`);
      last = level;
    }
    for (const table of document.querySelectorAll("table")) {
      assert.ok(table.querySelector("th"), `${name}: table without header cells`);
    }
    for (const img of document.querySelectorAll("img")) assert.ok(img.hasAttribute("alt"));
    assert.equal(document.querySelectorAll('a[href^="/"]').length, 0, "site-absolute links break under a project subpath");
    for (const link of document.querySelectorAll("link[href], script[src]")) {
      const url = link.getAttribute("href") ?? link.getAttribute("src");
      assert.ok(!url.startsWith("/"), `${name}: absolute asset path ${url}`);
    }
  });

  test(`${name}: internal links resolve`, () => {
    const {document} = load(name).window;
    for (const a of document.querySelectorAll("a[href]")) {
      const href = a.getAttribute("href");
      if (/^(https?:|mailto:|#)/.test(href)) continue;
      const [file, hash] = href.split("#");
      assert.ok(existsSync(join(docs, file)), `${name}: broken link ${href}`);
      if (hash) {
        const target = new JSDOM(readFileSync(join(docs, file), "utf8")).window.document;
        assert.ok(target.getElementById(hash), `${name}: missing anchor ${href}`);
      }
    }
  });

  test(`${name}: axe-core finds no violations`, async () => {
    const dom = load(name, {runScripts: "outside-only"});
    dom.window.eval(axeSource);
    const results = await dom.window.axe.run(dom.window.document.documentElement, {
      // jsdom has no layout engine and the stylesheet is remote.
      rules: {"color-contrast": {enabled: false}, "scrollable-region-focusable": {enabled: false}},
    });
    const summary = Array.from(results.violations, (v) => `${v.id}: ${Array.from(v.nodes, (n) => n.target.join(" ")).slice(0, 3).join(" | ")}`);
    assert.equal(summary.length, 0, summary.join("\n"));
  });
}

test("story: every segment shows the four renderings and every word has a gloss", () => {
  const {document} = load("story.html").window;
  const blocks = [...document.querySelectorAll("blockquote")];
  assert.equal(blocks.length, 12);
  for (const block of blocks) {
    for (const target of ["modern", "dn", "ipa_dn", "ipa_dt"]) {
      assert.equal(block.querySelectorAll(`.au-target.au-${target}`).length, 1, target);
    }
    const counts = ["modern", "dn", "ipa_dn", "ipa_dt"].map((t) => block.querySelectorAll(`.au-${t} x-out`).length);
    assert.equal(new Set(counts).size, 1, `renderings differ in word count: ${counts}`);
  }
  for (const src of document.querySelectorAll(".au-modern x-src")) {
    assert.notEqual(describeGloss(src.textContent, glosses), "", `no gloss for ${src.textContent}`);
  }
});

test("story: language is marked on Vietnamese and IPA text", () => {
  const {document} = load("story.html").window;
  markLanguages(document);
  assert.equal(document.querySelector(".au-modern").getAttribute("lang"), "vi");
  assert.equal(document.querySelector(".au-ipa_dt").getAttribute("lang"), "vi-fonipa");
});

test("story: view controls toggle renderings and are labelled checkboxes", () => {
  const {document} = load("story.html").window;
  const box = document.getElementById("view-controls");
  assert.ok(box.hidden, "hidden until script runs");
  buildViewControls(document);
  assert.equal(box.hidden, false);
  const inputs = [...box.querySelectorAll("label > input[type=checkbox]")];
  assert.equal(inputs.length, VIEW_OPTIONS.length);
  assert.deepEqual(inputs.map((i) => i.checked), VIEW_OPTIONS.map((o) => o.on));
  assert.ok(document.body.classList.contains("hide-ipa_dn"));
  assert.ok(!document.body.classList.contains("hide-modern"));
  inputs[2].checked = true;
  inputs[2].dispatchEvent(new document.defaultView.Event("change"));
  assert.ok(!document.body.classList.contains("hide-ipa_dn"));
  inputs[0].checked = false;
  inputs[0].dispatchEvent(new document.defaultView.Event("change"));
  assert.ok(document.body.classList.contains("hide-modern"));
});

test("story: popovers are keyboard-reachable on the first rendering only", () => {
  const {document} = load("story.html").window;
  installPopovers(document, glosses);
  const focusable = [...document.querySelectorAll("x-out[tabindex='0']")];
  assert.ok(focusable.length > 100);
  assert.ok(focusable.every((w) => w.closest(".au-modern")));
  assert.ok(focusable.every((w) => w.getAttribute("role") === "button"));
  const tip = document.getElementById("gloss-tip");
  assert.ok(tip.hidden);
  const first = focusable[0]; // Ngày
  first.dispatchEvent(new document.defaultView.Event("focus"));
  assert.equal(tip.hidden, false);
  assert.equal(tip.textContent, "day (n)");
  assert.ok(first.classList.contains("is-active"));
  document.dispatchEvent(new document.defaultView.KeyboardEvent("keydown", {key: "Escape"}));
  assert.ok(tip.hidden);
  assert.ok(!first.classList.contains("is-active"));
  // A word in a rendering that is not keyboard-focusable still has a hover/tap popover.
  const ipaWord = document.querySelector(".au-ipa_dn x-out");
  ipaWord.dispatchEvent(new document.defaultView.Event("click", {bubbles: true}));
  assert.equal(tip.textContent, "day (n)");
});

test("pvm: every form is shown as the source prints it, and markdown did not reshape it", () => {
  const {document} = load("pvm.html").window;
  const cells = (target) => [...document.querySelectorAll(`.au-target-inline.au-${target} x-out`)].map((x) => x.firstChild.textContent);
  const forms = cells("pvm");
  assert.ok(forms.length >= 55 + 3, `expected every form plus the story links, got ${forms.length}`);
  for (const printed of ["*k-ma", "k-maː", "*cin/cən", "*kuːrˀ", "rkoʔ", "*-ŋamʔ (?)", "*/saŋ ∽ saaŋ/", "tkal"]) {
    assert.ok(forms.includes(printed), `missing form ${printed}`);
  }
  assert.equal(document.querySelectorAll("main td em, main td strong em").length, 0, "an asterisk was read as emphasis");
  assert.deepEqual(cells("pvm_coda").filter((f) => f === "tkaj"), ["tkaj"]);
  for (const id of ["cf-terminology", "cf-north-south-voicing", "cf-gao"]) assert.ok(document.getElementById(id), id);
  assert.equal(document.querySelectorAll("main td code").length >= 23, true, "every rule id is listed");
});

test("no unresolved gloss placeholders anywhere in the built site", () => {
  for (const name of pages) {
    const text = readFileSync(join(docs, name), "utf8");
    assert.doesNotMatch(text, /\(\w+\?\?\)/, `${name} has an unresolved (x??) gloss`);
  }
});

test("stylesheet keeps the mobile layout rules and does not rely on hover alone", () => {
  const css = readFileSync(join(root, "src", "assets", "style.css"), "utf8");
  assert.match(css, /@media \(max-width: 767px\)[\s\S]*overflow-x: auto/);
  assert.match(css, /\.mobile-nav/);
  assert.match(css, /focus-visible/);
  assert.match(css, /prefers-reduced-motion/);
});

test("no template leftovers: nothing about the previous language or its tooling", () => {
  const banned = /chakobsa|fremen|dinlih|kokoro|zonos|peterson|dune/i;
  const sourcePages = readdirSync(join(root, "src")).filter((f) => f.endsWith(".au"));
  for (const f of [...sourcePages.map((n) => join(root, "src", n)), join(root, "template.html"), join(root, "src", "morphology.yaml")]) {
    const text = readFileSync(f, "utf8");
    // about.md.au is allowed to name what was removed.
    if (f.endsWith("about.md.au")) continue;
    assert.doesNotMatch(text, banned, f);
  }
});
