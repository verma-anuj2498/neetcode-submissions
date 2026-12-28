import { useEffect, useMemo, useState } from "react";
import type { Problem, Step, View } from "./types";
import { LessonPage } from "./LessonPage";
import { Visuals } from "./viz";

const SPEEDS = [1200, 700, 350, 150];
const SPEED_NAMES = ["0.5×", "1×", "2×", "4×"];

export function Code({ source, line }: { source: string; line: number }) {
  const [comments, setComments] = useState(false);
  const lines = useMemo(() => source.replace(/\s+$/, "").split("\n").map((t, i) => ({ t, n: i + 1 })), [source]);
  // Without comments, also collapse the blank runs they leave behind.
  const code = lines.filter(({ t }) => !t.trim().startsWith("#"));
  const shown = comments ? lines : code.filter(({ t }, i) => t.trim() !== "" || code[i - 1]?.t.trim() !== "");
  useEffect(() => {
    const box = document.querySelector<HTMLElement>(".code pre"), el = box?.querySelector<HTMLElement>(".running");
    if (box && el) box.scrollTop = el.offsetTop - box.clientHeight / 2;
  }, [line]);
  const hasComments = code.length < lines.length;
  return (
    <div className="code">
      {hasComments && <label><input type="checkbox" checked={comments} onChange={(e) => setComments(e.target.checked)} /> show my comments</label>}
      <pre>
        {shown.map(({ t, n }) => (
          <div key={n} className={n === line ? "running" : ""}><span className="no">{n}</span>{t || " "}</div>
        ))}
      </pre>
    </div>
  );
}

export function usePlayer(last: number) {
  const [at, setAt] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(1);
  const go = (i: number) => { setPlaying(false); setAt(Math.max(0, Math.min(last, i))); };
  const toggle = () => { if (at >= last) setAt(0); setPlaying(!playing); };

  useEffect(() => {
    if (!playing) return;
    if (at >= last) return setPlaying(false);
    const t = setTimeout(() => setAt(at + 1), SPEEDS[speed]);
    return () => clearTimeout(t);
  }, [playing, at, last, speed]);

  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLSelectElement) return;
      if (e.key === "ArrowRight") go(at + 1);
      else if (e.key === "ArrowLeft") go(at - 1);
      else if (e.key === " " && !(e.target instanceof HTMLButtonElement)) { e.preventDefault(); toggle(); }
    };
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  });

  return { at, last, playing, speed, setSpeed, go, toggle };
}

export function Controls({ player }: { player: ReturnType<typeof usePlayer> }) {
  const { at, last, playing, speed, setSpeed, go, toggle } = player;
  return (
    <div className="controls">
      <button onClick={() => go(0)} aria-label="restart">⏮</button>
      <button onClick={() => go(at - 1)} disabled={at === 0}>◀ Back</button>
      <button className="primary" onClick={toggle}>{playing ? "Pause" : "Play"}</button>
      <button onClick={() => go(at + 1)} disabled={at === last}>Step ▶</button>
      <input type="range" aria-label="step" min={0} max={last} value={at} onChange={(e) => go(+e.target.value)} />
      <span className="count">{at + 1} / {last + 1}</span>
      <select aria-label="speed" value={speed} onChange={(e) => setSpeed(+e.target.value)}>
        {SPEED_NAMES.map((n, i) => <option key={n} value={i}>{n}</option>)}
      </select>
    </div>
  );
}

function Playback({ problem }: { problem: Problem }) {
  const player = usePlayer(problem.steps.length - 1);
  const step: Step = problem.steps[player.at], view: View = problem.view;
  return (
    <main className="article problem">
      <header>
        <div className="crumb">{problem.cat} / <span className={`level ${problem.level}`}>{problem.level}</span></div>
        <h1>{problem.title}</h1>
        <p>{problem.summary} <a href={`https://neetcode.io/problems/${problem.slug}`} target="_blank" rel="noreferrer">Full problem ↗</a></p>
        <p className="io"><span>Input <code>{problem.input}</code></span><span>Output <code>{problem.output}</code></span></p>
      </header>
      <Controls player={player} />
      <div className="split">
        <Code source={problem.source} line={step.l} />
        <div className="visuals">
          <p className="where">After line {step.l} in <code>{step.f}()</code></p>
          <Visuals step={step} prev={problem.steps[player.at - 1]} view={view} />
        </div>
      </div>
    </main>
  );
}

export function ProblemPage({ slug }: { slug: string }) {
  const [problem, setProblem] = useState<Problem | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    fetch(`${import.meta.env.BASE_URL}data/${slug}.json`).then((r) => r.json()).then(setProblem, () => setFailed(true));
  }, [slug]);

  if (failed) return <main className="article"><p>This problem has no trace yet.</p></main>;
  if (!problem) return <main className="article"><p>Loading…</p></main>;
  return problem.lesson ? <LessonPage problem={problem} lesson={problem.lesson} /> : <Playback problem={problem} />;
}
