"""Runs the latest submission of each problem and records what every line did.

Output: public/data/index.json and public/data/<slug>.json
"""
import builtins, collections, contextlib, copy, heapq, io, json, math, pathlib, re, sys, typing

from problems import CATEGORIES, PROBLEMS

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "data"
MAX_STEPS = 800


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def latest_submissions():
    """slug -> path of the highest-numbered Python submission, in any topic folder."""
    found = {}
    for f in ROOT.glob("*/*/submission-*.py"):
        if f.parts[len(ROOT.parts)] in ("node_modules", "public", "dist", "src", "tracer"):
            continue
        n = int(re.search(r"(\d+)", f.name).group(1))
        if f.parent.name not in found or n > found[f.parent.name][0]:
            found[f.parent.name] = (n, f)
    return {slug: path for slug, (n, path) in found.items()}


class Node(ListNode):
    """A list node with an extra pointer to any node in the list."""
    def __init__(self, x, next=None, random=None):
        super().__init__(x, next)
        self.random = random


class Heap:
    """Gives every linked-list node a fixed id and drawing position."""
    def __init__(self):
        self.nodes, self.ids, self.pos = [], {}, []
        self.new_row = None  # where to draw nodes the solution creates, if a lesson says
        self.trees, self.tree_ids = [], {}

    def add(self, node, row=0, col=None):
        if id(node) not in self.ids:
            self.ids[id(node)] = len(self.nodes)
            self.nodes.append(node)
            if col is None and isinstance(node, Node):  # a copy: its own row, in the order made
                row, col = 1, sum(1 for r, _ in self.pos if r == 1)
            elif col is None and self.new_row is not None:
                row, col = self.new_row, sum(1 for r, _ in self.pos if r == self.new_row) - 1
            elif col is None:  # created by the solution (a dummy head): left of row 0
                col = -1 - sum(1 for _, c in self.pos if c < 0)
            self.pos.append((row, col))
        return self.ids[id(node)]

    def add_tree(self, node):
        if id(node) not in self.tree_ids:
            self.tree_ids[id(node)] = len(self.trees)
            self.trees.append(node)
        return self.tree_ids[id(node)]

    def tree_snapshot(self):
        out, i = [], 0
        while i < len(self.trees):  # [value, left id, right id]
            n = self.trees[i]
            out.append([n.val, *(None if c is None else self.add_tree(c) for c in (n.left, n.right))])
            i += 1
        return out

    def snapshot(self):
        out, i = [], 0
        while i < len(self.nodes):  # the list can grow while we walk it
            n = self.nodes[i]
            nxt = None if n.next is None else self.add(n.next)
            extra = []
            if isinstance(n, Node):
                extra = [None if n.random is None else self.add(n.random)]
            out.append([n.val, nxt, *self.pos[i], *extra])
            i += 1
        return out


def encode(v, heap, depth=0):
    if v is None or isinstance(v, (bool, str)):
        return v
    if isinstance(v, (int, float)):
        if isinstance(v, float) and math.isinf(v):
            return "∞" if v > 0 else "-∞"
        return round(v, 3) if isinstance(v, float) else v
    if isinstance(v, ListNode):
        return {"k": "node", "id": heap.add(v)}
    if isinstance(v, TreeNode):
        return {"k": "tree", "id": heap.add_tree(v), "val": v.val}
    if depth > 3:
        return "…"
    if isinstance(v, dict):
        return {"k": "dict", "v": [[encode(a, heap, depth + 1), encode(b, heap, depth + 1)] for a, b in v.items()]}
    for typ, kind in ((list, "list"), (tuple, "tuple"), (set, "set"), (collections.deque, "deque")):
        if isinstance(v, typ):
            return {"k": kind, "v": [encode(x, heap, depth + 1) for x in v]}
    return None


def run(path, cfg):
    source = path.read_text()
    heap = Heap()
    steps, pending = [], {}
    filename = str(path)

    def snapshot(frame):
        local = dict(frame.f_locals)
        me = local.pop("self", None)
        if me is not None:
            local.update({f"self.{k}": v for k, v in vars(me).items()})
        values = {k: encode(v, heap) for k, v in local.items() if not callable(v)}
        return values

    def record(frame, line, **extra):
        if len(steps) >= MAX_STEPS:
            raise RuntimeError(f"more than {MAX_STEPS} steps; use a smaller input")
        step = {"l": line, "f": frame.f_code.co_name, "v": snapshot(frame), **extra}
        if heap.nodes:
            step["n"] = heap.snapshot()
        if heap.trees:
            step["t"] = heap.tree_snapshot()
        steps.append(step)

    def tracer(frame, event, arg):
        code = frame.f_code
        # Skip other files, class bodies and comprehensions.
        if code.co_filename != filename or code.co_name.startswith("<") or not code.co_varnames[:1] == ("self",):
            return None
        def local(frame, event, arg):
            key = id(frame)
            if event == "line":
                if key in pending:
                    record(frame, pending[key])
                pending[key] = frame.f_lineno
            elif event == "return":
                line = pending.pop(key, frame.f_lineno)
                if code.co_name != "__init__":
                    record(frame, line, r=encode(arg, heap))
            return local
        return local

    scope = {"__name__": "solution", "ListNode": ListNode, "Node": Node, "TreeNode": TreeNode,
             "List": typing.List, "Optional": typing.Optional, "Dict": typing.Dict,
             "Set": typing.Set, "Tuple": typing.Tuple, "defaultdict": collections.defaultdict,
             "Counter": collections.Counter, "deque": collections.deque, "heapq": heapq, "math": math}
    exec(compile(source, filename, "exec"), scope)

    result, output = None, None
    with contextlib.redirect_stdout(io.StringIO()):
        sys.settrace(tracer)
        try:
            obj = scope[cfg["cls"]](*cfg["init"])
            if cfg["ops"]:
                for name, raw in cfg["ops"]:
                    args = [result if a == "$prev" else copy.deepcopy(a) for a in raw]
                    result = getattr(obj, name)(*args)
                    if result is not None:
                        output = result
            else:
                args = build_all(cfg["args"], heap)
                names = [m for m in vars(type(obj)) if not m.startswith("_")]
                result = getattr(obj, cfg["method"] or names[0])(*args)
                output = result if result is not None else args[0]
        finally:
            sys.settrace(None)
    return source, steps, plain(output)


def run_lesson(path, mine):
    """Runs a lesson's clean solution, recording one step per say() call.

    The say() lines are cut from the code shown to readers, and each step
    highlights the line of code just above its say().
    """
    lines = path.read_text().split("\n")
    start = next(i for i, t in enumerate(lines) if t.startswith("class "))
    cls = lines[start][6:].split(":")[0].split("(")[0]
    shown, number = [], {}
    for i in range(start, len(lines)):
        if not lines[i].lstrip().startswith("say("):
            shown.append(lines[i])
        number[i + 1] = len(shown)

    compile("\n".join(shown), str(path), "exec")  # the code readers see must still be valid
    heap, steps = Heap(), []

    def say(text, **extra):  # extra: things to draw that are not variables in the code
        frame = sys._getframe(1)
        local = {k: v for k, v in frame.f_locals.items() if k != "self"}
        me = frame.f_locals.get("self")
        local.update({f"self.{k}": v for k, v in getattr(me, "__dict__", {}).items()})
        local.update(extra)
        local = {k: v for k, v in local.items() if not callable(v)}
        if scope.get("CALLS"):  # the recursive calls still waiting, outermost first
            calls = []
            while frame.f_code.co_filename == str(path) and frame.f_code.co_name not in ("run", "<module>"):
                code = frame.f_code
                names = [a for a in code.co_varnames[:code.co_argcount] if a != "self"]
                given = ", ".join(str(getattr(frame.f_locals[a], "val", frame.f_locals[a])).replace("inf", "∞") for a in names)
                calls.insert(0, f"{code.co_name}({given})")
                frame = frame.f_back
            local = {"call stack": calls, **local}
            frame = sys._getframe(1)
        step = {"l": number[frame.f_lineno], "f": frame.f_code.co_name, "say": text,
                "v": {k: encode(v, heap) for k, v in local.items()}}
        if heap.nodes:
            step["n"] = heap.snapshot()
        if heap.trees:
            step["t"] = heap.tree_snapshot()
        steps.append(step)

    scope = {"say": say, "TreeNode": TreeNode, "defaultdict": collections.defaultdict, "deque": collections.deque, "ListNode": ListNode, "Node": Node, "heapq": heapq}
    exec(compile(path.read_text(), str(path), "exec"), scope)
    heap.new_row = scope.get("NEW_ROW")
    args = build_all(scope.get("ARGS", []), heap)
    if "run" in scope:  # for problems that need their own driver
        output = scope["run"](scope.get("MAKE", scope[cls])(), *args)
        given = scope["INPUT"]
    else:
        solve = next(v for k, v in vars(scope[cls]).items() if not k.startswith("_"))
        output = plain(solve(scope[cls](), *args))
        given = scope.get("INPUT") or input_text({"ops": None, "args": scope["ARGS"]})
    if output != scope["EXPECT"]:
        raise AssertionError(f"lesson returned {output!r}, expected {scope['EXPECT']!r}")
    related = [[s, PROBLEMS[s]["title"]] for s in scope["LESSON"]["related"]]
    return {**scope["LESSON"], "related": related, "code": "\n".join(shown).rstrip(), "steps": steps,
            "view": scope["VIEW"], "mine": mine,
            "input": given, "output": json.dumps(output)}


def build_all(raw, heap):
    """Builds every argument. {"__ref": 3} means the node holding 3 in the first tree."""
    args = []
    for row, a in enumerate(raw):
        if isinstance(a, dict) and "__ref" in a:
            todo = [args[0]]
            while todo[-1].val != a["__ref"]:
                n = todo.pop()
                todo += [c for c in (n.left, n.right) if c]
            args.append(todo[-1])
        else:
            args.append(build(a, heap, row))
    return args


def build_tree(values, heap):
    """A tree from its level-order list, the way NeetCode writes it."""
    nodes = [None if v is None else TreeNode(v) for v in values]
    waiting = collections.deque(nodes[1:])
    for node in nodes:
        if node is not None:
            node.left = waiting.popleft() if waiting else None
            node.right = waiting.popleft() if waiting else None
    for node in nodes:
        if node is not None:
            heap.add_tree(node)
    return nodes[0] if nodes else None


def build(arg, heap, row):
    """Turns a sample argument into what the solution receives."""
    if isinstance(arg, dict) and "__tree" in arg:
        return build_tree(arg["__tree"], heap)
    if isinstance(arg, list) and arg and all(isinstance(x, dict) and "__list" in x for x in arg):
        return [build(x, heap, r) for r, x in enumerate(arg)]  # several lists, one row each
    if isinstance(arg, dict) and "__list" in arg:
        kind = Node if "random" in arg else ListNode
        nodes = [kind(x) for x in arg["__list"]]
        for node, to in zip(nodes, arg.get("random", [])):
            node.random = None if to is None else nodes[to]
        for a, b in zip(nodes, nodes[1:]):
            a.next = b
        if arg.get("cycle") is not None:
            nodes[-1].next = nodes[arg["cycle"]]
        for col, n in zip(arg.get("cols") or range(len(nodes)), nodes):
            heap.add(n, row, col)
        return nodes[0] if nodes else None
    return copy.deepcopy(arg)


def plain(v):
    if isinstance(v, Node):  # [value, index its random pointer leads to]
        nodes = []
        while v and v not in nodes:
            nodes.append(v); v = v.next
        return [[n.val, None if n.random is None else nodes.index(n.random)] for n in nodes]
    if isinstance(v, TreeNode):  # back to the level-order list
        out, todo = [], collections.deque([v])
        while todo:
            n = todo.popleft()
            out.append(None if n is None else n.val)
            if n is not None:
                todo += [n.left, n.right]
        while out and out[-1] is None:
            out.pop()
        return out
    if isinstance(v, ListNode):
        out, seen = [], set()
        while v and id(v) not in seen:
            seen.add(id(v)); out.append(v.val); v = v.next
        return out
    return v


def input_text(cfg):
    def show(a):
        if isinstance(a, dict) and "__tree" in a:
            return json.dumps(a["__tree"])
        if isinstance(a, dict) and "__ref" in a:
            return str(a["__ref"])
        if isinstance(a, dict) and "__list" in a:
            tail = f" (tail links to index {a['cycle']})" if a.get("cycle") is not None else ""
            if "random" in a:
                tail = f", random pointers to positions {json.dumps(a['random'])}"
            return " → ".join(map(str, a["__list"])) + tail
        if isinstance(a, list) and a and isinstance(a[0], dict):
            return "[" + ", ".join(map(show, a)) + "]"
        return json.dumps(a)
    if cfg["ops"]:
        return ", ".join(f"{n}({', '.join('previous result' if a == '$prev' else json.dumps(a) for a in x)})" for n, x in cfg["ops"])
    if any(isinstance(a, list) and a and isinstance(a[0], list) and len(a) > 5 for a in cfg["args"]):
        return "the 9 × 9 board shown"
    return ", ".join(show(a) for a in cfg["args"])


def normal(v):
    """Order-insensitive form, for answers that may come in any order."""
    if isinstance(v, list) and v and isinstance(v[0], list):
        try:
            return sorted(sorted(x) for x in v)
        except TypeError:  # rows holding None keep their order
            return v
    return v


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    index, problems = [], []
    subs = latest_submissions()
    for slug, path in sorted(subs.items()):
        cfg = PROBLEMS.get(slug)
        entry = {"slug": slug, "title": slug.replace("-", " ").title(), "cat": "Other", "level": "", "ready": False}
        if cfg:
            entry.update(title=cfg["title"], cat=cfg["cat"], level=cfg["level"])
            try:
                source, steps, output = run(path, cfg)
                ok = normal(output) == normal(cfg["expect"])
                if not ok:
                    problems.append(f"{slug}: got {output!r}, expected {cfg['expect']!r}")
                data = {**entry, "summary": cfg["summary"], "input": input_text(cfg), "output": json.dumps(output),
                        "ok": ok, "file": path.relative_to(ROOT).as_posix(), "source": source,
                        "view": cfg["view"], "steps": steps}
                lesson = ROOT / "tracer" / "lessons" / f"{slug}.py"
                if lesson.exists():
                    try:
                        data["lesson"] = run_lesson(lesson, source)
                        entry["lesson"] = True
                    except Exception as e:  # the plain playback still works
                        problems.append(f"{slug} lesson: {type(e).__name__}: {e}")
                (OUT / f"{slug}.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
                entry.update(ready=True, ok=ok, steps=len(steps))
            except Exception as e:  # one broken submission must not stop the deploy
                problems.append(f"{slug}: {type(e).__name__}: {e}")
        else:
            problems.append(f"{slug}: no sample input yet (add it to tracer/problems.py)")
        index.append(entry)
    order = list(PROBLEMS)
    index.sort(key=lambda e: (CATEGORIES.index(e["cat"]), order.index(e["slug"]) if e["slug"] in order else 999))
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False))
    print(f"traced {sum(e['ready'] for e in index)} of {len(subs)} problems")
    for line in problems:
        print("  !", line)


if __name__ == "__main__":
    main()
