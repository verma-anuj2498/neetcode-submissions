import { Brand } from "./TopBar";

const LINKS = [
  ["GitHub", "https://github.com/verma-anuj2498"],
  ["LinkedIn", "https://www.linkedin.com/in/anuj-kumar-b89b66114/"],
  ["Portfolio", "https://anujkumar-dev.netlify.app/"],
];

export function Footer() {
  return (
    <footer className="footer container">
      <Brand />
      <span>made for the long way around.</span>
      <nav aria-label="Find Anuj">
        {LINKS.map(([label, url]) => <a key={label} href={url} target="_blank" rel="noreferrer">{label} ↗</a>)}
      </nav>
      <span>© 2027 · Anuj’s notes</span>
    </footer>
  );
}
