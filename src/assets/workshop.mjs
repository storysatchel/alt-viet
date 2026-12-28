// Progressive enhancement for the workshop pages. Everything here is optional:
// without JavaScript the page still shows every rendering and the interlinear
// tables carry every gloss.

export const VIEW_OPTIONS = [
  {id: "modern", label: "Modern standard", on: true},
  {id: "dn", label: "Đàng Ngoài standard", on: true},
  {id: "ipa_dn", label: "IPA, Đàng Ngoài", on: false},
  {id: "ipa_dt", label: "IPA, Đàng Trong", on: false},
];

/** "boat_01#CAP" -> "boat_01". Chains such as "a#B#C" are reduced to the stem. */
export function glossId(src) {
  return String(src).trim().split("#")[0];
}

/** Human-readable popover text for a gloss source string, or "" when unknown. */
export function describeGloss(src, glosses) {
  const entry = glosses[glossId(src)];
  if (!entry) return "";
  const parts = [entry.gloss];
  if (entry.pos) parts.push(`(${entry.pos})`);
  if (entry.sv) parts.push("Sino-Vietnamese");
  return parts.join(" ");
}

/** The `lang` attribute for an Audition target span. */
export function langForTarget(className) {
  if (/\bau-ipa_/.test(className)) return "vi-fonipa";
  if (/\bau-(modern|dn|dt|mv|device_vb)\b/.test(className)) return "vi";
  return "";
}

export function markLanguages(root) {
  for (const el of root.querySelectorAll(".au-target, .au-target-inline")) {
    const lang = langForTarget(el.className);
    if (lang && !el.hasAttribute("lang")) el.setAttribute("lang", lang);
  }
}

export function buildViewControls(doc, onChange) {
  const box = doc.getElementById("view-controls");
  if (!box) return;
  for (const opt of VIEW_OPTIONS) {
    const label = doc.createElement("label");
    const input = doc.createElement("input");
    input.type = "checkbox";
    input.checked = opt.on;
    input.addEventListener("change", () => {
      doc.body.classList.toggle(`hide-${opt.id}`, !input.checked);
      if (onChange) onChange(opt.id, input.checked);
    });
    label.append(input, ` ${opt.label}`);
    box.append(label);
    doc.body.classList.toggle(`hide-${opt.id}`, !opt.on);
  }
  box.hidden = false;
}

export function installPopovers(doc, glosses) {
  const tip = doc.getElementById("gloss-tip");
  if (!tip) return;
  let active = null;

  function hide() {
    tip.hidden = true;
    tip.textContent = "";
    if (active) active.classList.remove("is-active");
    active = null;
  }

  function show(word) {
    const src = word.querySelector("x-src");
    const text = src ? describeGloss(src.textContent, glosses) : "";
    if (!text) return hide();
    if (active && active !== word) active.classList.remove("is-active");
    active = word;
    word.classList.add("is-active");
    tip.textContent = text;
    tip.hidden = false;
    const view = doc.defaultView;
    const rect = word.getBoundingClientRect();
    const scrollX = view ? view.scrollX : 0;
    const scrollY = view ? view.scrollY : 0;
    const width = view ? view.innerWidth : 1024;
    tip.style.top = `${rect.bottom + scrollY + 4}px`;
    const left = Math.max(4, Math.min(rect.left + scrollX, scrollX + width - tip.offsetWidth - 4));
    tip.style.left = `${left}px`;
  }

  for (const word of doc.querySelectorAll(".au-target x-out")) {
    // Keyboard users reach the words of the first rendering only; the other
    // renderings have the same words in the same order.
    if (word.closest(".au-modern")) {
      word.setAttribute("tabindex", "0");
      word.setAttribute("role", "button");
      word.setAttribute("aria-describedby", "gloss-tip");
    }
    word.addEventListener("mouseenter", () => show(word));
    word.addEventListener("mouseleave", () => active === word && hide());
    word.addEventListener("focus", () => show(word));
    word.addEventListener("blur", () => active === word && hide());
    word.addEventListener("click", (event) => {
      event.stopPropagation();
      active === word && !tip.hidden ? hide() : show(word);
    });
    word.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        show(word);
      }
    });
  }
  doc.addEventListener("keydown", (event) => event.key === "Escape" && hide());
  doc.addEventListener("click", hide);
}

export async function init(doc = document, fetchImpl = globalThis.fetch, baseUrl = import.meta.url) {
  markLanguages(doc);
  buildViewControls(doc);
  if (!doc.querySelector(".au-target x-out")) return;
  let glosses = {};
  try {
    const res = await fetchImpl(new URL("glosses.json", baseUrl));
    glosses = await res.json();
  } catch {
    return; // no popovers; the tables still carry every gloss
  }
  installPopovers(doc, glosses);
}

if (typeof document !== "undefined" && typeof window !== "undefined" && !globalThis.__WORKSHOP_TEST__) {
  init();
}
