import { useEffect, useState } from "react";

type Theme = "light" | "dark";
const device = () => matchMedia("(prefers-color-scheme: dark)");

/** Day/night button. Follows the device until the reader picks a side. */
export function ThemeToggle() {
  const [picked, setPicked] = useState(() => (document.documentElement.dataset.theme ?? "") as Theme | "");
  const [system, setSystem] = useState<Theme>(() => (device().matches ? "dark" : "light"));
  useEffect(() => {
    const media = device(), on = () => setSystem(media.matches ? "dark" : "light");
    media.addEventListener("change", on);
    return () => media.removeEventListener("change", on);
  }, []);
  const theme = picked || system;
  const next: Theme = theme === "dark" ? "light" : "dark";
  const flip = () => {
    document.documentElement.dataset.theme = next;
    setPicked(next);
    try { localStorage.setItem("theme", next); } catch { /* private mode: lasts until reload */ }
  };
  const label = next === "dark" ? "Switch to night mode" : "Switch to day mode";

  return (
    <button className="theme" onClick={flip} aria-label={label} title={label}>
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
        {theme === "dark" ? (
          <><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M19 5l-1.500 1.500M6.500 17.500L5 19" /></>
        ) : (
          <path d="M20 14.500A8 8 0 1 1 9.500 4a7 7 0 0 0 10.500 10.500z" />
        )}
      </svg>
    </button>
  );
}
