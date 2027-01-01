import { ThemeToggle } from "./ThemeToggle";

export function Brand() {
  return (
    <a href="#/" className="brand">
      <span className="logo-mark" aria-hidden="true"><span>/</span><span>⌄</span></span>
      <span>the neetcode<br /><em>handbook</em></span>
    </a>
  );
}

/** "go" scrolls to a part of the home page, opening the home page first if needed. */
export function TopBar({ home, go }: { home: boolean; go: (id: "library" | "method", search?: boolean) => void }) {
  return (
    <header className={home ? "topbar stuck" : "topbar"}>
      <Brand />
      <nav className="navigation" aria-label="Sections">
        <button onClick={() => go("library")}>Library <small aria-hidden="true">↘</small></button>
        <button onClick={() => go("method")}>About <small aria-hidden="true">↘</small></button>
      </nav>
      <div className="header-actions">
        <ThemeToggle />
        <button className="open-button" onClick={() => go("library", true)}>⌘ K <span>Open library</span></button>
      </div>
    </header>
  );
}
