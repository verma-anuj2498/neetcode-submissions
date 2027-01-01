import type { Node, Step, Tree, Val, View } from "./types";

const DEFAULT_PTR = ["i", "j", "l", "r", "left", "right", "mid", "m", "start", "end"];
type Compound = Extract<Val, object>;
const compound = (v: Val): v is Compound => v !== null && typeof v === "object";

export function text(v: Val, nodes?: Node[]): string {
  if (v === null) return "None";
  if (typeof v === "boolean") return v ? "True" : "False";
  if (typeof v === "string") return `"${v}"`;
  if (typeof v === "number") return String(v);
  if (v.k === "tree") return String(v.val);
  if (v.k === "node") return nodes ? nodeName(nodes[v.id]) : "node";
  if (v.k === "dict") return `{${v.v.map(([a, b]) => `${text(a, nodes)}: ${text(b, nodes)}`).join(", ")}}`;
  const inner = v.v.map((x) => text(x, nodes)).join(", ");
  return v.k === "set" ? `{${inner}}` : v.k === "tuple" ? `(${inner})` : `[${inner}]`;
}
const short = (v: Val, nodes?: Node[]) => (typeof v === "string" ? v : text(v, nodes));
// In a list with random pointers, row 1 holds the copies: mark them with a prime.
const nodeName = (n: Node) => short(n[0]) + (n.length > 4 && n[2] > 0 ? "′" : "");
const same = (a: Val | undefined, b: Val | undefined) => JSON.stringify(a) === JSON.stringify(b);

type ArrayProps = { name: string; items: Val[]; prev?: Val[]; step: Step; view: View; bars?: boolean };

function ArrayView({ name, items, prev, step, view, bars }: ArrayProps) {
  const names = view.ptr?.[name] ?? DEFAULT_PTR;
  const at = new Map<number, string[]>();
  for (const p of names) {
    const i = step.v[p];
    if (typeof i === "number" && Number.isInteger(i) && i >= -1 && i <= items.length)
      at.set(i, [...(at.get(i) ?? []), p]);
  }
  const win = view.win?.[name];
  const lo = win ? step.v[win[0]] : null, hi = win ? step.v[win[1]] : null;
  const max = Math.max(1, ...items.map((x) => (typeof x === "number" ? Math.abs(x) : 0)));
  // -1 and len are only drawn while a pointer is sitting on them.
  const slots = [...(at.has(-1) ? [-1] : []), ...items.keys(), ...(at.has(items.length) ? [items.length] : [])];
  // Lists of lists are stacked downwards so long entries never collide.
  const nested = items.some((x) => compound(x) && "v" in x);
  return (
    <div className={nested ? "rows" : "row"}>
      {slots.map((i) => {
        const ghost = i < 0 || i >= items.length;
        const x = ghost ? null : items[i];
        const inWin = typeof lo === "number" && typeof hi === "number" && i >= lo && i <= hi;
        const changed = !ghost && prev !== undefined && !same(prev[i], x!);
        return (
          <div className="slot" key={i}>
            {bars && (
              <div className="bar-space">
                {typeof x === "number" && <div className={`bar ${at.has(i) ? "hot" : inWin ? "win" : ""}`} style={{ height: `${(Math.abs(x) / max) * 100}%` }} />}
              </div>
            )}
            <div className={`cell ${ghost ? "ghost" : ""} ${inWin ? "win" : ""} ${at.has(i) ? "hot" : ""} ${changed ? "changed" : ""}`}>
              {ghost ? "" : short(x!, step.n)}
            </div>
            <div className="index">{i}</div>
            <div className="pointers">{at.get(i)?.map((p) => <span key={p}>{p}</span>)}</div>
          </div>
        );
      })}
      {items.length === 0 && slots.length === 0 && <span className="empty">empty</span>}
    </div>
  );
}

function StackView({ items }: { items: Val[] }) {
  return (
    <div className="stack">
      {items.length === 0 && <span className="empty">empty</span>}
      {items.map((x, i) => (
        <div className={`cell ${i === items.length - 1 ? "hot" : ""}`} key={i}>{short(x)}</div>
      ))}
    </div>
  );
}

function Grid({ name, rows, step, view }: { name: string; rows: Val[][]; step: Step; view: View }) {
  const [rv, cv] = view.cursor?.[name] ?? [null, null];
  const r = rv ? step.v[rv] : null, c = cv ? step.v[cv] : null;
  return (
    <div className="grid">
      {rows.map((row, i) => (
        <div className="grid-row" key={i}>
          {row.map((x, j) => (
            <div key={j} className={`cell small ${r === i && (c === j || cv === null) ? "hot" : r === i || c === j ? "win" : ""}`}>
              {x === "." ? "" : short(x)}
            </div>
          ))}
        </div>
      ))}
    </div>
  );
}

function Linked({ nodes, vars }: { nodes: Node[]; vars: Record<string, Val> }) {
  const labels = new Map<number, string[]>();
  for (const [name, v] of Object.entries(vars))
    if (compound(v) && v.k === "node") labels.set(v.id, [...(labels.get(v.id) ?? []), name]);
  const minCol = Math.min(0, ...nodes.map((n) => n[3])), maxCol = Math.max(0, ...nodes.map((n) => n[3]));
  const minRow = Math.min(...nodes.map((n) => n[2]));
  const rows = Math.max(...nodes.map((n) => n[2])) - minRow + 1;
  const random = nodes.some((n) => n.length > 4);
  const W = 92, H = random ? 196 : 136, R = 21, top = random ? 100 : 62;
  const x = (n: Node) => (n[3] - minCol) * W + 46, y = (n: Node) => (n[2] - minRow) * H + top;
  const width = (maxCol - minCol + 1) * W, height = rows * H + (random ? 0 : 10);
  return (
    <div className="scroll">
      <svg width={width} height={height} viewBox={`0 0 ${width} ${height}`} role="img" aria-label="linked list">
        <defs>
          <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
            <path d="M0 0L10 5L0 10z" className="arrowhead" />
          </marker>
          <marker id="arrow-random" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
            <path d="M0 0L10 5L0 10z" className="arrowhead random" />
          </marker>
        </defs>
        {nodes.map((n, id) => {
          if (n[1] === null) return null;
          const to = nodes[n[1]];
          const dx = to[3] - n[3], dir = Math.sign(dx) || 1;
          if (n[2] === to[2] && dx === 1)
            return <line key={id} className="link" x1={x(n) + R} y1={y(n)} x2={x(to) - R} y2={y(to)} markerEnd="url(#arrow)" />;
          // Backward and long links arc: forward ones above, backward ones below.
          const bend = n[2] === to[2] ? (dir > 0 ? -1 : 1) * Math.min(58, 22 + Math.abs(dx) * 10) : 0;
          const sx = x(n) + dir * 12, sy = y(n) + Math.sign(bend) * 17;
          const ex = x(to) - dir * 12, ey = y(to) + Math.sign(bend || n[2] - to[2]) * 19;
          return <path key={id} className="link" d={`M${sx} ${sy}Q${(sx + ex) / 2} ${(sy + ey) / 2 + bend} ${ex} ${ey}`} markerEnd="url(#arrow)" />;
        })}
        {nodes.map((n, id) => {
          if (n[4] === undefined || n[4] === null) return null;
          const to = nodes[n[4]];
          // Dashed arcs over the row; longer jumps arc higher so they stay apart.
          // Leftward arcs sit lower, so a pair pointing at each other does not overlap.
          const lift = Math.min(150, 40 + Math.abs(to[3] - n[3]) * 34) * (to[3] < n[3] ? 0.65 : 1);
          const d = n[4] === id
            ? `M${x(n) - 8} ${y(n) - 20}C${x(n) - 36} ${y(n) - 74} ${x(n) + 36} ${y(n) - 74} ${x(n) + 8} ${y(n) - 20}`
            : `M${x(n)} ${y(n) - R}Q${(x(n) + x(to)) / 2} ${y(n) - R - lift} ${x(to) + (x(n) > x(to) ? 7 : -7)} ${y(to) - R}`;
          return <path key={`random-${id}`} className="link random" d={d} markerEnd="url(#arrow-random)" />;
        })}
        {nodes.map((n, id) => (
          <g key={id}>
            <circle cx={x(n)} cy={y(n)} r={R} className={labels.has(id) ? "node hot" : "node"} />
            <text x={x(n)} y={y(n) + 5} textAnchor="middle" className="node-text">{nodeName(n)}</text>
            {labels.get(id)?.map((name, k) => (
              <text key={name} x={x(n)} y={y(n) + 44 + k * 13} textAnchor="middle" className="node-label">{name}</text>
            ))}
          </g>
        ))}
      </svg>
    </div>
  );
}

/** Lays out a forest: left to right in sorted (in-order) order, top to bottom by depth. */
function Trees({ nodes, vars }: { nodes: Tree[]; vars: Record<string, Val> }) {
  const labels = new Map<number, string[]>();
  for (const [name, v] of Object.entries(vars))
    if (compound(v) && v.k === "tree") labels.set(v.id, [...(labels.get(v.id) ?? []), name]);
  const children = new Set(nodes.flatMap((n) => [n[1], n[2]]));
  const at: [number, number][] = [];
  let col = 0, deepest = 0;
  const place = (id: number | null, depth: number) => {
    if (id === null) return;
    place(nodes[id][1], depth + 1);
    at[id] = [col++ * 46 + 30, depth * 78 + 28];
    deepest = Math.max(deepest, depth);
    place(nodes[id][2], depth + 1);
  };
  nodes.forEach((_, id) => { if (!children.has(id)) { place(id, 0); col++; } });
  const width = Math.max(1, col - 1) * 46 + 14, height = deepest * 78 + 88;
  return (
    <div className="scroll">
      <svg width={width} height={height} viewBox={`0 0 ${width} ${height}`} role="img" aria-label="binary tree">
        {nodes.flatMap((n, id) => [n[1], n[2]].map((child, side) =>
          child === null ? null : <line key={`${id}-${side}`} className="link" x1={at[id][0]} y1={at[id][1]} x2={at[child][0]} y2={at[child][1]} />))}
        {nodes.map((n, id) => (
          <g key={id}>
            <circle cx={at[id][0]} cy={at[id][1]} r={19} className={labels.has(id) ? "node hot" : "node"} />
            <text x={at[id][0]} y={at[id][1] + 5} textAnchor="middle" className="node-text">{n[0]}</text>
            {labels.get(id)?.map((name, k) => (
              <text key={name} x={at[id][0]} y={at[id][1] + 33 + k * 12} textAnchor="middle" className="node-label tree-label">{name}</text>
            ))}
          </g>
        ))}
      </svg>
    </div>
  );
}

function Panel({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="panel">
      <h3>{title}</h3>
      {children}
    </section>
  );
}

/** Picks a drawing for every variable from its type, adjusted by the problem's hints. */
export function Visuals({ step, prev, view }: { step: Step; prev?: Step; view: View }) {
  const panels: React.ReactNode[] = [];
  const scalars: [string, Val][] = [];
  for (const [name, v] of Object.entries(step.v)) {
    if (view.hide?.includes(name)) continue;
    const kind = view.kind?.[name];
    const before = prev?.f === step.f ? prev.v[name] : undefined;
    const prevItems = before !== undefined && compound(before) && "v" in before && before.k !== "dict" ? before.v : undefined;
    let body: React.ReactNode = null;
    if (typeof v === "string" && (view.ptr?.[name] || v.length > 14)) {
      body = <ArrayView name={name} items={[...v]} step={step} view={view} />;
    } else if (!compound(v)) {
      scalars.push([name, v]);
      continue;
    } else if (v.k === "node" || v.k === "tree") {
      continue;
    } else if (v.k === "dict") {
      body = (
        <div className="map">
          {v.v.length === 0 && <span className="empty">empty</span>}
          {v.v.map(([a, b]) => (
            <div className="pair" key={text(a, step.n)}><span>{short(a, step.n)}</span><b>{text(b, step.n)}</b></div>
          ))}
        </div>
      );
    } else if (v.k === "set") {
      body = <div className="map">{v.v.length === 0 && <span className="empty">empty</span>}{v.v.map((a) => <div className="pair" key={text(a)}><b>{short(a)}</b></div>)}</div>;
    } else if (kind === "stack") {
      body = <StackView items={v.v} />;
    } else if (v.v.length > 1 && v.v.every((r) => compound(r) && "v" in r && r.k === "list" && r.v.length === (v.v[0] as { v: Val[] }).v?.length && r.v.length > 1) && v.v.length > 2 && !view.ptr?.[name]) {
      body = <Grid name={name} rows={v.v.map((r) => (r as { v: Val[] }).v)} step={step} view={view} />;
    } else {
      body = <ArrayView name={name} items={v.v} prev={prevItems} step={step} view={view} bars={kind === "bars"} />;
    }
    const label = v !== null && typeof v === "object" && "k" in v && v.k === "deque" ? `${name} (queue)` : name;
    panels.push(<Panel title={label} key={name}>{body}</Panel>);
  }
  return (
    <>
      {step.n && <Panel title={view.title ?? (step.n.some((n) => n.length > 4) ? "linked list (dashed arrows are random)" : "linked list")}><Linked nodes={step.n} vars={step.v} /></Panel>}
      {step.t && <Panel title={view.title ?? "binary tree"}><Trees nodes={step.t} vars={step.v} /></Panel>}
      {panels}
      {(scalars.length > 0 || step.r !== undefined) && (
        <Panel title="variables">
          <div className="map">
            {scalars.map(([name, v]) => (
              <div className={`pair ${prev && !same(prev.v[name], v) ? "changed" : ""}`} key={name}><span>{name}</span><b>{text(v)}</b></div>
            ))}
            {step.r !== undefined && (
              <div className="pair returned"><span>returns</span><b>{compound(step.r) && step.r.k === "node" ? "the list above" : text(step.r)}</b></div>
            )}
          </div>
        </Panel>
      )}
    </>
  );
}
