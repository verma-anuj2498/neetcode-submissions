import { StrictMode, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import type { Entry } from "./types";
import { ProblemPage } from "./ProblemPage";
import "./styles.css";

function Home() {
  const [entries, setEntries] = useState<Entry[]>([]);
  const [query, setQuery] = useState("");
  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/index.json`).then((r) => r.json()).then(setEntries);
  }, []);
  const shown = entries.filter((e) => `${e.title} ${e.cat} ${e.level}`.toLowerCase().includes(query.toLowerCase()));
  return (
    <main>
      <h1>NeetCode Visualiser</h1>
      <p>My own solutions, played back step by step.</p>
      <div className="progress"><div style={{ width: `${Math.min(100, (entries.length / 150) * 100)}%` }} /></div>
      <p>{entries.length} of 150 solved</p>
      <input className="search" placeholder="Search by name, topic or difficulty" value={query} onChange={(e) => setQuery(e.target.value)} />
      {[...new Set(shown.map((e) => e.cat))].map((cat) => (
        <section key={cat}>
          <h2>{cat}</h2>
          <div className="cards">
            {shown.filter((e) => e.cat === cat).map((e) =>
              e.ready ? (
                <a className="card" key={e.slug} href={`#/${e.slug}`}>
                  <strong>{e.title}</strong>
                  <span className={`level ${e.level}`}>{e.level}{e.lesson && <em> · full lesson</em>}</span>
                </a>
              ) : (
                <div className="card waiting" key={e.slug}><strong>{e.title}</strong><span>visual coming soon</span></div>
              ),
            )}
          </div>
        </section>
      ))}
    </main>
  );
}

function App() {
  const [hash, setHash] = useState(location.hash);
  useEffect(() => {
    const on = () => { setHash(location.hash); scrollTo(0, 0); };
    addEventListener("hashchange", on);
    return () => removeEventListener("hashchange", on);
  }, []);
  const slug = hash.replace(/^#\//, "");
  return slug ? <ProblemPage key={slug} slug={slug} /> : <Home />;
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
