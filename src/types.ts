export type Val = number | string | boolean | null | { k: "list" | "tuple" | "set" | "deque"; v: Val[] }
  | { k: "dict"; v: [Val, Val][] } | { k: "node"; id: number };
/** [value, next id, row, column, random id (only for lists with random pointers)] */
export type Node = [Val, number | null, number, number, (number | null)?];
export type Step = { l: number; f: string; v: Record<string, Val>; n?: Node[]; r?: Val; say?: string };
export type View = {
  ptr?: Record<string, string[]>; win?: Record<string, [string, string]>;
  kind?: Record<string, "stack" | "bars">; cursor?: Record<string, [string | null, string | null]>; hide?: string[]; title?: string;
};
export type Entry = { slug: string; title: string; cat: string; level: string; ready: boolean; ok?: boolean; steps?: number; lesson?: boolean };
export type Lesson = {
  problem: string; example: string; hints: string[]; slow: string; insight: string; time: string; memory: string;
  pattern: string; spot: string; related: [string, string][]; code: string; mine: string; steps: Step[]; view: View;
  input: string; output: string;
};
export type Problem = Entry & {
  lesson?: Lesson;
  summary: string; input: string; output: string; file: string; source: string; view: View; steps: Step[];
};
