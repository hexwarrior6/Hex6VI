import { icon } from "./icons.js";
import { dismissLayer } from "./motion.js";

export function openPanel(modal) {
  if (modal.open) return;
  const doc = document.documentElement;
  if (
    !document.querySelector(".hx dialog.modal[open]") &&
    !getComputedStyle(doc).scrollbarGutter?.includes("stable")
  )
    doc.style.setProperty("--hx-gap", innerWidth - doc.clientWidth + "px");
  modal.hidden = false;
  modal.showModal();
  const panel = modal.querySelector(".dialog");
  panel.tabIndex = -1;
  panel.scrollTop = 0;
  (panel.querySelector("[autofocus]") || panel).focus({ preventScroll: true });
}
export function closePanel(modal, after) {
  if (!modal.open) return;
  dismissLayer(modal, () => {
    modal.close();
    if (!document.querySelector(".hx dialog.modal[open]"))
      document.documentElement.style.removeProperty("--hx-gap");
    after?.();
  });
}

export function notifications(root, signal) {
  let hideTimer;
  const box = document.createElement("div");
  box.className = "toast";
  box.hidden = true;
  root.append(box);
  function placeToast() {
    const bottom =
      root.querySelector("[data-hx-header]")?.getBoundingClientRect().bottom ||
      0;
    box.style.setProperty("--below", Math.max(12, bottom + 8) + "px");
  }
  function dismissToast() {
    clearTimeout(hideTimer);
    const flash = box.firstElementChild;
    if (!flash) return;
    flash.classList.add("leaving");
    const done = () => {
      if (box.firstElementChild === flash) {
        box.hidden = true;
        box.replaceChildren();
      }
    };
    const leave = flash
      .getAnimations()
      .find((a) => a.animationName === "hx-leave");
    if (leave) leave.finished.then(done, done);
    else done();
  }
  window.addEventListener(
    "scroll",
    () => {
      if (!box.hidden) placeToast();
    },
    { passive: true, signal },
  );
  window.addEventListener("resize", placeToast, { signal });
  function toast(text, bad = false) {
    if (signal.aborted) return;
    clearTimeout(hideTimer);
    const flash = document.createElement("div");
    flash.className = "flash" + (bad ? " bad" : "");
    const mark = bad
      ? '<path class="frame" pathLength="1" d="M12 3 22 21H2Z"/><path class="stem" pathLength="1" d="M12 9V14"/><circle cx="12" cy="17" r="1.15" fill="currentColor" stroke="none"/>'
      : '<path pathLength="1" d="M3 12l6 6L21 5"/>';
    flash.innerHTML =
      '<span class="signal"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">' +
      mark +
      '</svg></span><span class="msg" role="status"></span><button class="dismiss" aria-label="关闭提示">' +
      icon("close", 15) +
      "</button>";

    flash.querySelector(".dismiss").onclick = dismissToast;
    box.replaceChildren(flash);
    box.hidden = false;
    placeToast();
    const message = flash.querySelector(".msg");
    if (bad) message.setAttribute("role", "alert");
    message.textContent = text;
    hideTimer = setTimeout(
      dismissToast,
      (bad ? 4000 : 2400) + (root.classList.contains("slow") ? 660 : 0),
    );
  }
  signal.addEventListener("abort", () => {
    clearTimeout(hideTimer);
    box.remove();
  });
  return { toast, dismissToast };
}
