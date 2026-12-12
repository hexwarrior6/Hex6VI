export const icons = Object.freeze({
  moon: "M19 15A9 9 0 0 1 9 3 9 9 0 1 0 19 15Z",
  sun: "M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v4m0 14v4M1 12h4m14 0h4M4 4l3 3m10 10 3 3M4 20l3-3M17 7l3-3",
  grid: "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
  edit: "M4 16 17 3l4 4L8 20H4zM14 6l4 4",
  list: "M3 5h3m3 0h12M3 12h3m3 0h12M3 19h3m3 0h12",
  bell: "M4 17h16l-2-4V9a6 6 0 0 0-12 0v4zM10 21h4",
  arrow: "M3 12h17m-7-7 7 7-7 7",
  up: "M5 19 19 5M6 5h13v13",
  copy: "M8 8h12v13H8zM5 16H3V3h12v2",
  heart:
    "M12 21 3.6 12.6A5.3 5.3 0 0 1 11.1 5.1L12 6 12.9 5.1A5.3 5.3 0 0 1 20.4 12.6Z",
  bookmark: "M5 3h14v18l-7-5-7 5z",
  undo: "M4 4v6h6M4 10a8 8 0 1 1 1 7",
  help: "M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M9 9a3 3 0 1 1 4 3l-1 1v1m0 2v2",
  minus: "M4 12h16",
  plus: "M4 12h16M12 4v16",
  down: "M5 9l7 7 7-7",
  close: "M5 5l14 14M19 5 5 19",
  mail: "M3 5h18v14H3zM3 5l9 8 9-8",
  eyeOff:
    "M3 3l18 18M9 5Q16 2 22 12l-3 4M5 7l-3 5Q10 23 17 18M10 10a3 3 0 0 0 4 4",
  eye: "M2 12Q12-4 22 12 12 28 2 12ZM15 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0",
  search: "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
  check: "M3 12l6 6L21 5",
  alert: "M12 3 2 21h20zM12 9v5m0 2v2",
  panel: "M3 4h18v16H3zM14 4v16",
  photo: "M3 4h18v16H3zM3 16l6-6 5 5 3-3 4 4",
  audio: "M3 10v4m5-8v12m5-15v18m5-14v10m4-7v4",
  video: "M3 5h13v14H3zM16 10l5-3v10l-5-3",
});
export function icon(k, n = 17) {
  if (!Object.hasOwn(icons, k) || !Number.isFinite(n))
    throw new TypeError("Invalid icon or size");
  return (
    '<svg aria-hidden="true" width="' +
    n +
    '" height="' +
    n +
    '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="' +
    icons[k] +
    '"/></svg>'
  );
}
