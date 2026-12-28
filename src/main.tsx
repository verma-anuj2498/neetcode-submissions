import { StrictMode, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import type { Entry } from "./types";
import { ProblemPage } from "./ProblemPage";
import { Layout } from "./Layout";
import "./styles.css";

function Home({ entries }: { entries: Entry[] }) {
  return (
    <main className="article home">
      <h1>The NeetCode Handbook</h1>
      <p className="lead">Each problem explained so you can solve it yourself: hints first, then the idea, then watch it work.</p>
      <p className="about">Hi, I'm Anuj. I draw the pointers so you don't have to hold them all in your head.</p>
      <div className="progress"><div style={{ width: `${Math.min(100, (entries.length / 150) * 100)}%` }} /></div>
      <p className="dim">{entries.length} of 150 solved</p>
      {[...new Set(entries.map((e) => e.cat))].map((cat) => (
        <section key={cat}>
          <h2>{cat}</h2>
          <ul className="contents">
            {entries.filter((e) => e.cat === cat).map((e) => (
              <li key={e.slug}>
                {e.ready ? <a href={`#/${e.slug}`}>{e.title}</a> : <span className="dim">{e.title} (coming soon)</span>}
                <span className={`level ${e.level}`}>{e.level}</span>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </main>
  );
}

function App() {
  const [hash, setHash] = useState(location.hash);
  const [entries, setEntries] = useState<Entry[]>([]);
  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/index.json`).then((r) => r.json()).then(setEntries);
    const on = () => { setHash(location.hash); scrollTo(0, 0); };
    addEventListener("hashchange", on);
    return () => removeEventListener("hashchange", on);
  }, []);
  const slug = hash.replace(/^#\//, "");
  return (
    <Layout entries={entries} slug={slug}>
      {slug ? <ProblemPage key={slug} slug={slug} /> : <Home entries={entries} />}
    </Layout>
  );
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
