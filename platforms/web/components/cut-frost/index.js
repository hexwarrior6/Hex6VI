import { enhanceSelect } from "./select.js";
import { notifications, openPanel, closePanel } from "./layers.js";
export { icon, icons } from "./icons.js";
export { openPanel, closePanel };
const instances = new WeakMap();

export function mount(root) {
  if (instances.has(root)) return instances.get(root);
  const controller = new AbortController();
  const { signal } = controller;
  const added = !root.classList.contains("hx");
  root.classList.add("hx");
  const all = (s) =>
    [...root.querySelectorAll(s)].filter((el) => el.closest(".hx") === root);
  const update = new Map();
  const on = (el, event, fn, scope = signal) =>
    el.addEventListener(event, fn, { signal: scope });
  function bind(el, init) {
    if (!update.has(el)) {
      const scope = new AbortController();
      const listen = (target, event, fn) => on(target, event, fn, scope.signal);
      const sync = init(el, listen, scope.signal);
      update.set(el, { scope, sync });
    }
    update.get(el).sync?.();
  }
  function segment(group, on, signal) {
    let marker = group.querySelector(":scope > i");
    if (!marker) {
      marker = document.createElement("i");
      group.prepend(marker);
      signal.addEventListener("abort", () => marker.remove());
    }
    function sync() {
      const buttons = buttonsNow();
      for (const button of buttons)
        if (!button.hasAttribute("type")) button.type = "button";
      group.style.setProperty("--parts", buttons.length);
      const active =
        buttons.find(
          (b) => !b.disabled && b.getAttribute("aria-pressed") === "true",
        ) || buttons.find((b) => !b.disabled);
      buttons.forEach((b) =>
        b.setAttribute("aria-pressed", String(b === active)),
      );
      marker.style.transform =
        "translateX(" + 100 * Math.max(0, buttons.indexOf(active)) + "%)";
    }
    const buttonsNow = () => [...group.querySelectorAll(":scope > button")];
    on(group, "click", (event) => {
      const button = event.target.closest("button");
      const list = buttonsNow();
      const index = list.indexOf(button);
      if (index < 0 || button.disabled) return;
      list.forEach((b) => b.setAttribute("aria-pressed", String(b === button)));
      sync();
      group.dispatchEvent(
        new CustomEvent("hx-change", {
          bubbles: true,
          detail: { index, value: button.value },
        }),
      );
    });
    on(group, "keydown", (event) => {
      const enabled = buttonsNow().filter((el) => !el.disabled);
      const index = enabled.indexOf(event.target);
      if (index < 0) return;
      const n = enabled.length;
      const next = {
        ArrowLeft: (index + n - 1) % n,
        ArrowRight: (index + 1) % n,
        Home: 0,
        End: n - 1,
      }[event.key];
      if (next === undefined) return;
      event.preventDefault();
      enabled[next].focus();
      enabled[next].click();
    });
    return sync;
  }
  function range(r, on) {
    const track = r.parentElement;
    if (!r.nextElementSibling) r.after(document.createElement("b"));
    const sync = () => {
      const min = Number(r.min || 0),
        max = Number(r.max || 100);
      track.style.setProperty(
        "--x",
        (max > min ? ((r.valueAsNumber - min) / (max - min)) * 100 : 0) + "%",
      );
    };
    on(r, "input", sync);
    on(r, "pointerdown", () => track.classList.add("pointer"));
    for (const event of ["blur", "keydown"])
      on(r, event, () => track.classList.remove("pointer"));
    return sync;
  }
  function stepper(input, on) {
    const minus = input.previousElementSibling,
      plus = input.nextElementSibling;
    const sync = () => {
      minus.disabled =
        input.disabled ||
        input.readOnly ||
        (input.min !== "" && input.valueAsNumber <= +input.min);
      plus.disabled =
        input.disabled ||
        input.readOnly ||
        (input.max !== "" && input.valueAsNumber >= +input.max);
    };
    for (const b of [minus, plus]) {
      b.type = "button";
      on(b, "click", () => {
        if (b === minus) input.stepDown();
        else input.stepUp();
        for (const event of ["input", "change"])
          input.dispatchEvent(new Event(event, { bubbles: true }));
      });
    }
    on(input, "input", sync);
    on(input, "change", sync);
    return sync;
  }
  function toggle(b, on) {
    const state = b.matches(".switch") ? "aria-checked" : "aria-pressed";
    if (state === "aria-checked") {
      b.setAttribute("role", "switch");
      if (!b.querySelector("i")) b.append(document.createElement("i"));
    }
    if (!b.hasAttribute(state)) b.setAttribute(state, "false");
    if (!b.hasAttribute("type")) b.type = "button";
    on(b, "click", () => {
      const value = b.getAttribute(state) !== "true";
      b.setAttribute(state, String(value));
      b.dispatchEvent(
        new CustomEvent("hx-change", { bubbles: true, detail: { value } }),
      );
    });
  }
  function tooltip(tip, on, signal) {
    const help = tip.parentElement;
    function sync() {
      if (!help.matches(":hover, :focus-within")) return;
      const { left, width } = help.getBoundingClientRect();
      const size = tip.getBoundingClientRect().width;
      const center = left + (width - size) / 2;
      const limit = document.documentElement.clientWidth - size - 12;
      const offset = Math.max(12, Math.min(center, limit)) - center;
      tip.style.setProperty("--tip-offset", offset + "px");
    }
    on(help, "mouseenter", sync);
    on(help, "focusin", sync);
    on(window, "resize", sync);
    signal.addEventListener("abort", () => tip.style.removeProperty("--tip-offset"));
    return sync;
  }
  function refresh() {
    if (signal.aborted) return;
    for (const el of update.keys())
      if (!root.contains(el)) {
        update.get(el).scope.abort();
        update.delete(el);
      }
    for (const el of all(".help > .tip")) bind(el, tooltip);
    for (const el of all(".seg,.strip,.rate")) bind(el, segment);
    for (const el of all(".pick>select:not([multiple])"))
      bind(el, (s, _, scope) => enhanceSelect(s, scope));
    for (const el of all(".rail input[type=range]")) bind(el, range);
    for (const el of all(".number input[type=number]")) bind(el, stepper);
    for (const el of all("button.switch,button.toggle")) bind(el, toggle);
    for (const el of all("dialog.modal"))
      bind(el, (d, on) => {
        on(d, "cancel", (e) => {
          e.preventDefault();
          closePanel(d);
        });
        on(d, "click", (e) => {
          if (e.target === d || e.target.closest("button.close")) closePanel(d);
        });
      });
  }
  on(root, "click", (e) => {
    const trigger = e.target.closest("[data-hx-open]");
    if (!trigger || trigger.closest(".hx") !== root) return;
    const modal = document.getElementById(trigger.dataset.hxOpen);
    if (modal?.matches("dialog.modal") && root.contains(modal))
      openPanel(modal);
  });
  // A reset button can run microtasks before the browser resets the controls.
  // Read the settled values in the next task, including roots inside a form.
  on(root.closest("form") ?? root, "reset", () => setTimeout(refresh, 0));
  const api = {
    refresh,
    ...notifications(root, signal),
    destroy() {
      if (signal.aborted) return;
      for (const d of all("dialog.modal[open]")) closePanel(d);
      controller.abort();
      for (const { scope } of update.values()) scope.abort();
      update.clear();
      instances.delete(root);
      if (added) root.classList.remove("hx");
    },
  };
  instances.set(root, api);
  refresh();
  return api;
}
