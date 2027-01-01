import { StrictMode, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import type { Entry } from "./types";
import { ProblemPage } from "./ProblemPage";
import { Layout } from "./Layout";
import { Home } from "./Home";
import { TopBar } from "./TopBar";
import { Footer } from "./Footer";
import "./styles.css";

function App() {
  const [hash, setHash] = useState(location.hash);
  const [entries, setEntries] = useState<Entry[]>([]);
  // A part of the home page to scroll to, once the home page is on screen.
  const [target, setTarget] = useState<{ id: string; search?: boolean } | null>(null);
  const slug = hash.replace(/^#\/?/, "");

  const go = (id: string, search?: boolean) => {
    if (slug) location.hash = "#/";
    setTarget({ id, search });
  };

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/index.json`).then((r) => r.json()).then(setEntries);
    const on = () => { setHash(location.hash); scrollTo({ top: 0, behavior: "instant" }); };
    addEventListener("hashchange", on);
    return () => removeEventListener("hashchange", on);
  }, []);

  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); go("library", true); }
    };
    addEventListener("keydown", key);
    return () => removeEventListener("keydown", key);
  });

  useEffect(() => {
    if (!target || slug || !entries.length) return;
    document.getElementById(target.id)?.scrollIntoView({ behavior: "smooth" });
    if (target.search) document.getElementById("library-search")?.focus({ preventScroll: true });
    setTarget(null);
  }, [target, slug, entries]);

  return (
    <div className="app-shell">
      <TopBar home={!slug} go={go} />
      {slug
        ? <Layout entries={entries} slug={slug}><ProblemPage key={slug} slug={slug} /></Layout>
        : <Home entries={entries} go={go} />}
      <Footer />
    </div>
  );
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
