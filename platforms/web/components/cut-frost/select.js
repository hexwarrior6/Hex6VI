import { icon } from "./icons.js";
import { dismissLayer, exits } from "./motion.js";

let sequence = 0;
export function enhanceSelect(select, signal) {
  const host = select.parentElement;
  const button = document.createElement("button"),
    menu = document.createElement("div");
  const prev = select.getAttribute("tabindex");
  select.tabIndex = -1;
  button.type = "button";
  menu.className = "menu";
  menu.hidden = true;
  menu.id = "hx-options-" + ++sequence;
  button.setAttribute("aria-controls", menu.id);
  button.setAttribute("aria-expanded", "false");
  host.append(button, menu);
  const close = () => {
    button.setAttribute("aria-expanded", "false");
    dismissLayer(menu);
  };
  function sync() {
    const label =
      select.getAttribute("aria-label") ||
      select.labels?.[0]?.textContent.trim() ||
      "";
    const text =
      select.selectedOptions[0]?.label || select.dataset.placeholder || "";
    button.innerHTML = "<span></span><i>" + icon("down") + "</i>";
    button.firstChild.textContent = text;
    button.setAttribute("aria-label", [label, text].filter(Boolean).join(" "));
    button.disabled = select.matches(":disabled");
    if (button.disabled) close();
    menu.replaceChildren();
    for (const option of select.options) {
      if (option.hidden) continue;
      const item = document.createElement("button");
      item.type = "button";
      item.disabled = option.matches(":disabled");
      item.textContent = option.label;
      item.setAttribute("aria-pressed", String(option.selected));
      if (option.selected) item.insertAdjacentHTML("beforeend", icon("check"));
      item.onclick = () => {
        button.focus({ preventScroll: true });
        close();
        if (option.selected) return;
        select.selectedIndex = option.index;
        for (const type of ["input", "change"])
          select.dispatchEvent(new Event(type, { bubbles: true }));
      };
      menu.append(item);
    }
  }
  function positionMenu(p) {
    const rect = p.getBoundingClientRect();
    const below = innerHeight - rect.bottom - 13,
      above = rect.top - 13;
    const up = below < menu.scrollHeight && above > below;
    menu.classList.toggle("above", up);
    menu.style.maxHeight = Math.max(48, up ? above : below) + "px";
  }
  const open = () => {
    const pending = exits.get(menu);
    if (pending) {
      exits.delete(menu);
      menu.inert = false;
      for (const a of pending) {
        a.playbackRate = 1;
        a.play();
      }
    }
    menu.hidden = false;
    positionMenu(host);
    button.setAttribute("aria-expanded", "true");
    const selected = menu.querySelector("[aria-pressed=true]");
    menu.scrollTop = selected
      ? Math.max(
          0,
          selected.offsetTop + selected.offsetHeight - menu.clientHeight + 5,
        )
      : 0;
  };
  button.onclick = () => (menu.hidden || menu.inert ? open() : close());
  host.addEventListener(
    "keydown",
    (e) => {
      if (e.key === "Escape" && !menu.hidden) {
        e.preventDefault();
        e.stopPropagation();
        close();
        button.focus();
        return;
      }
      if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(e.key)) return;
      e.preventDefault();
      if (menu.hidden || menu.inert) open();
      const items = [...menu.querySelectorAll("button:enabled")];
      if (!items.length) return;
      const current = items.indexOf(document.activeElement),
        selected = items.findIndex(
          (b) => b.getAttribute("aria-pressed") === "true",
        );
      const next =
        current < 0
          ? selected < 0
            ? 0
            : selected
          : (current + (e.key === "ArrowDown" ? 1 : -1) + items.length) %
            items.length;
      items[
        e.key === "Home" ? 0 : e.key === "End" ? items.length - 1 : next
      ].focus();
    },
    { signal },
  );
  host.addEventListener(
    "focusout",
    (e) => {
      if (e.relatedTarget && !host.contains(e.relatedTarget)) close();
    },
    { signal },
  );
  document.addEventListener(
    "pointerdown",
    (e) => {
      if (!host.contains(e.target)) close();
    },
    { signal },
  );
  window.addEventListener(
    "resize",
    () => {
      if (!menu.hidden) positionMenu(host);
    },
    { signal },
  );
  select.addEventListener("change", sync, { signal });
  select.addEventListener("focus", () => button.focus(), { signal });
  const observer = new MutationObserver(sync);
  observer.observe(select, {
    childList: true,
    subtree: true,
    attributes: true,
    characterData: true,
  });
  signal.addEventListener("abort", () => {
    observer.disconnect();
    button.remove();
    menu.remove();
    if (prev === null) select.removeAttribute("tabindex");
    else select.setAttribute("tabindex", prev);
  });
  return sync;
}
