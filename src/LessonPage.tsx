import { useState } from "react";
import type { Lesson, Problem } from "./types";
import { Code, Controls, usePlayer } from "./ProblemPage";
import { Visuals } from "./viz";

function Hints({ hints }: { hints: string[] }) {
  const [open, setOpen] = useState(0);
  return (
    <section>
      <h2>Try it first</h2>
      <p>Think about how you would solve it. Open a hint only if you are stuck.</p>
      <ol className="hints">
        {hints.slice(0, open).map((h) => <li key={h}>{h}</li>)}
      </ol>
      {open < hints.length && <button onClick={() => setOpen(open + 1)}>Show hint {open + 1} of {hints.length}</button>}
    </section>
  );
}

export function LessonPage({ problem, lesson }: { problem: Problem; lesson: Lesson }) {
  const player = usePlayer(lesson.steps.length - 1);
  const [showCode, setShowCode] = useState(false);
  const [tab, setTab] = useState<"clean" | "mine">("clean");
  const step = lesson.steps[player.at];
  return (
    <main className="lesson">
      <header>
        <a href="#/">← All problems</a>
        <h1>{problem.title} <span className={`level ${problem.level}`}>{problem.level}</span></h1>
      </header>

      <section>
        <h2>The problem</h2>
        <p>{lesson.problem}</p>
        <pre className="example">{lesson.example}</pre>
        <p><a href={`https://neetcode.io/problems/${problem.slug}`} target="_blank" rel="noreferrer">Write and test your own solution on NeetCode ↗</a></p>
      </section>

      <Hints hints={lesson.hints} />

      <section>
        <h2>The idea</h2>
        <h4>The obvious way</h4>
        <p>{lesson.slow}</p>
        <h4>The better way</h4>
        <p>{lesson.insight}</p>
      </section>

      <section>
        <h2>Watch it work</h2>
        <p className="io"><span>Input <code>{lesson.input}</code></span><span>Output <code>{lesson.output}</code></span></p>
        <Controls player={player} />
        <p className="say" aria-live="polite">{step.say}</p>
        <Visuals step={step} prev={lesson.steps[player.at - 1]} view={lesson.view} />
        <button aria-expanded={showCode} onClick={() => setShowCode(!showCode)}>{showCode ? "Hide code" : "Show code"}</button>
        {showCode && (
          <div className="reveal">
            <div className="tabs">
              <button aria-pressed={tab === "clean"} onClick={() => setTab("clean")}>Explained solution</button>
              <button aria-pressed={tab === "mine"} onClick={() => setTab("mine")}>My submission</button>
            </div>
            <Code key={tab} source={tab === "clean" ? lesson.code : lesson.mine} line={tab === "clean" ? step.l : 0} />
          </div>
        )}
      </section>

      <section>
        <h2>Why it is fast</h2>
        <p><b>Time.</b> {lesson.time}</p>
        <p><b>Memory.</b> {lesson.memory}</p>
      </section>

      <section>
        <h2>Remember this</h2>
        <p><b>Pattern.</b> {lesson.pattern}</p>
        <p><b>How to spot it.</b> {lesson.spot}</p>
        <p><b>Practise next.</b> {lesson.related.map(([slug, title]) => <a className="related" key={slug} href={`#/${slug}`}>{title}</a>)}</p>
      </section>
    </main>
  );
}
