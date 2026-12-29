import { useEffect, useState, type ReactNode } from "react";
import type { Entry } from "./types";
import { ThemeToggle } from "./ThemeToggle";
import { Footer } from "./Footer";

const byTopic = (entries: Entry[]) => [...new Set(entries.map((e) => e.cat))].map((cat) => ({ cat, items: entries.filter((e) => e.cat === cat) }));
export const matches = (e: Entry, q: string) => `${e.title} ${e.cat} ${e.level}`.toLowerCase().includes(q.toLowerCase());

/** The handbook shell: topics on the left, the page beside it. */
export function Layout({ entries, slug, children }: { entries: Entry[]; slug: string; children: ReactNode }) {
  const [query, setQuery] = useState("");
  const [menu, setMenu] = useState(false); // phones only
  const [toggled, setToggled] = useState<Record<string, boolean>>({});
  const current = entries.find((e) => e.slug === slug)?.cat;
  useEffect(() => { setMenu(false); setQuery(""); }, [slug]);
  const shown = entries.filter((e) => matches(e, query));

  return (
    <>
    <div className="handbook">
      <nav className={menu ? "side open" : "side"} aria-label="Topics">
        <div className="brand">
          <a href="#/">The NeetCode Handbook</a>
          <div className="brand-buttons">
            <ThemeToggle />
            <button className="menu" aria-expanded={menu} onClick={() => setMenu(!menu)}>{menu ? "Close" : "Contents"}</button>
          </div>
        </div>
        <div className="side-body">
          <input className="search" aria-label="Search problems" placeholder="Search problems…" value={query} onChange={(e) => setQuery(e.target.value)} />
          {byTopic(shown).map(({ cat, items }) => {
            const open = query !== "" || (toggled[cat] ?? cat === current);
            return (
              <div key={cat}>
                <button className="topic" aria-expanded={open} onClick={() => setToggled({ ...toggled, [cat]: !open })}>{cat} · {items.length}</button>
                {open && items.map((e) => (
                  <a key={e.slug} href={`#/${e.slug}`} aria-current={e.slug === slug ? "page" : undefined}>{e.title}</a>
                ))}
              </div>
            );
          })}
          {entries.length > 0 && shown.length === 0 && <p className="empty">No problem matches.</p>}
        </div>
      </nav>
      {children}
    </div>
    <Footer />
    </>
  );
}

/** Jump links. Buttons, because the address hash already picks the problem. */
export function OnThisPage({ items }: { items: [string, string][] }) {
  return (
    <aside className="toc">
      <b>On this page</b>
      {items.map(([id, label]) => (
        <button key={id} onClick={() => document.getElementById(id)?.scrollIntoView({ behavior: "smooth" })}>{label}</button>
      ))}
    </aside>
  );
}
