import { useState } from "react";
import type { Entry } from "./types";

const TOTAL = 150;
const SIZES = [10, 20, 50];
let lastPage = 1; // so coming back from a problem returns to the same page
const savedSize = () => {
  try { const n = Number(localStorage.getItem("pageSize")); return SIZES.includes(n) ? n : SIZES[0]; } catch { return SIZES[0]; }
};
const PHRASES = "patterns over memorization ✦ tiny clues, big unlocks ✦ make the pointer visible ✦ ".repeat(3);

/** A set of problem slugs the reader has ticked, kept in this browser only. */
function useMarks(key: string) {
  const [marks, setMarks] = useState<string[]>(() => {
    try { return JSON.parse(localStorage.getItem(key) ?? "[]"); } catch { return []; }
  });
  const toggle = (slug: string) => {
    const next = marks.includes(slug) ? marks.filter((s) => s !== slug) : [...marks, slug];
    setMarks(next);
    try { localStorage.setItem(key, JSON.stringify(next)); } catch { /* private mode: lasts until reload */ }
  };
  return [marks, toggle] as const;
}

export function Home({ entries, go }: { entries: Entry[]; go: (id: "library" | "method") => void }) {
  const [query, setQuery] = useState("");
  const [level, setLevel] = useState("");
  const [chapter, setChapter] = useState("");
  const [saved, toggleSaved] = useMarks("saved");
  const [size, setSize] = useState(savedSize);
  const [wanted, setPage] = useState(lastPage);

  const chapters = [...new Set(entries.map((e) => e.cat))];
  const shown = entries.filter((e) =>
    (!chapter || e.cat === chapter) && (!level || e.level === level) &&
    `${e.title} ${e.cat}`.toLowerCase().includes(query.trim().toLowerCase()));
  const percent = Math.round((entries.length / TOTAL) * 100);
  const pages = Math.max(1, Math.ceil(shown.length / size));
  const page = Math.min(wanted, pages);
  const first = (page - 1) * size;
  const turn = (n: number) => { lastPage = n; setPage(n); };
  // Changing what is listed always starts again from page 1.
  const search = (q: string) => { setQuery(q); turn(1); };
  const pickLevel = (l: string) => { setLevel(l); turn(1); };
  const pickChapter = (c: string) => { setChapter(c); turn(1); };
  const resize = (n: number) => {
    setSize(n); turn(1);
    try { localStorage.setItem("pageSize", String(n)); } catch { /* private mode */ }
  };
  const flip = (n: number) => { turn(n); document.getElementById("problems")?.scrollIntoView({ behavior: "smooth" }); };
  const reset = () => { setQuery(""); setLevel(""); setChapter(""); turn(1); };

  return (
    <main className="home">
      <section className="hero container">
        <div className="hero-content">
          <p className="eyebrow">A personal field guide to data structures</p>
          <h1>Solve it once. <em>Remember it forever.</em></h1>
          <p className="hero-description">
            Every problem explained in the order your brain actually needs it:<br />
            <strong>hint → idea → code → the “aha”.</strong>
          </p>
          <div className="hero-meta">
            <strong>{entries.length}</strong>
            <span>of {TOTAL}<br />solved</span>
            <i />
            <span className="updated">● updated weekly</span>
          </div>
        </div>
        <div className="hero-image">
          <img src="https://images.unsplash.com/photo-1614741118887-7a4ee193a5fa?auto=format&fit=crop&w=1200&q=85" alt="" />
          <div className="image-overlay">
            <span>chapter_01 / arrays</span>
            <strong>one pointer<br />at a time.</strong>
            <small>⌁ 02:14</small>
          </div>
          <div className="image-stamp">N·H<small>EST. 2026</small></div>
        </div>
      </section>

      <div className="marquee" aria-hidden="true">
        <div><span>{PHRASES}</span><span>{PHRASES}</span></div>
      </div>

      <section className="method container" id="method">
        <div>
          <span className="section-label">01 / THE METHOD</span>
          <h2>For people who find <em>DSA difficult.</em></h2>
        </div>
        <div className="method-copy">
          <p>Hi, I’m Anuj. I draw the pointers so you don’t have to hold them all in your head.</p>
          <p className="muted">No walls of text. No magic leaps. Just the small, repeatable patterns hiding inside big interview questions.</p>
          <button className="text-link" onClick={() => go("library")}>See the method →</button>
        </div>
      </section>

      <section className="library container" id="library">
        <div className="library-header">
          <div>
            <span className="section-label">02 / THE LIBRARY</span>
            <h2>Pick a thread. <em>Follow it through.</em></h2>
          </div>
          <div className="progress-card">
            <div className="progress-header"><span>Anuj’s progress</span><strong>{percent}%</strong></div>
            <div className="progress-bar"><span style={{ width: `${Math.min(100, percent)}%` }} /></div>
            <small>{entries.length} solved · {Math.max(0, TOTAL - entries.length)} to go</small>
          </div>
        </div>

        <div className="toolbar">
          <div className="search-box">
            <span aria-hidden="true">⌕</span>
            <input id="library-search" aria-label="Search the handbook" placeholder="Search the handbook" value={query} onChange={(e) => search(e.target.value)} />
            <kbd>⌘ K</kbd>
          </div>
          <select className="filter-select" aria-label="Difficulty" value={level} onChange={(e) => pickLevel(e.target.value)}>
            <option value="">All difficulties</option>
            <option>Easy</option>
            <option>Medium</option>
            <option>Hard</option>
          </select>
          <button className="all-button" onClick={reset}>All problems</button>
        </div>

        <div className="library-grid">
          <aside className="chapters" aria-label="Chapters">
            <p className="aside-label">Chapters</p>
            <button className={chapter ? "chapter" : "chapter active"} aria-pressed={!chapter} onClick={() => pickChapter("")}>
              <span>#</span>All problems<b>→</b>
            </button>
            {chapters.map((c, i) => (
              <button key={c} className={chapter === c ? "chapter active" : "chapter"} aria-pressed={chapter === c} onClick={() => pickChapter(c)}>
                <small>{String(i + 1).padStart(2, "0")}</small>{c}
              </button>
            ))}
            <div className="coming-soon">✦<span>New chapter<br /><b>Dynamic Programming</b><br />coming soon.</span></div>
          </aside>

          <div className="problem-list" id="problems">
            <div className="list-heading">
              <span>{shown.length} problem{shown.length === 1 ? "" : "s"}</span>
              <label>Per page
                <select value={size} onChange={(e) => resize(Number(e.target.value))}>
                  {SIZES.map((n) => <option key={n} value={n}>{n}</option>)}
                </select>
              </label>
            </div>
            {shown.slice(first, first + size).map((e) => {
              const kept = saved.includes(e.slug);
              return (
                <div className="problem-row" key={e.slug}>
                  <span className="problem-number">{String(entries.indexOf(e) + 1).padStart(2, "0")}</span>
                  <span className="problem-title">
                    {e.ready ? <a href={`#/${e.slug}`}>{e.title}</a> : <span>{e.title} (coming soon)</span>}
                    <small>{e.cat}</small>
                  </span>
                  <span className={`difficulty ${e.level}`}>{e.level}</span>
                  <button className="bookmark" aria-pressed={kept} aria-label={`Save ${e.title}`} title="Save for later" onClick={() => toggleSaved(e.slug)}>{kept ? "♥" : "♡"}</button>
                  <span className="arrow" aria-hidden="true">→</span>
                </div>
              );
            })}
            {entries.length > 0 && shown.length === 0 && <p className="empty">No problem matches.</p>}
            {shown.length > 0 && (
              <nav className="pager" aria-label="Pages">
                <span>{first + 1}–{Math.min(first + size, shown.length)} of {shown.length}</span>
                <div>
                  <button onClick={() => flip(page - 1)} disabled={page === 1}>← Prev</button>
                  {Array.from({ length: pages }, (_, i) => i + 1).map((n) => (
                    <button key={n} aria-current={n === page ? "page" : undefined} onClick={() => flip(n)}>{n}</button>
                  ))}
                  <button onClick={() => flip(page + 1)} disabled={page === pages}>Next →</button>
                </div>
              </nav>
            )}
          </div>
        </div>
      </section>
    </main>
  );
}
