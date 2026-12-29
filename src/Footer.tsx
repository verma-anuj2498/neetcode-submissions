const LINKS = [
  { label: "GitHub", url: "https://github.com/verma-anuj2498", icon: "M8 7l-5 5 5 5M16 7l5 5-5 5" },
  { label: "LinkedIn", url: "https://www.linkedin.com/in/anuj-kumar-b89b66114/", icon: "M9 11.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7zM3 20c0-4 2.5-6 6-6s6 2 6 6M16 5a3.5 3.5 0 0 1 0 6.5M18 14.5c2 .8 3 2.7 3 5.5" },
  { label: "Portfolio", url: "https://anujkumar-dev.netlify.app/", icon: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18" },
];

export function Footer() {
  return (
    <footer className="footer">
      <div className="footer-inner">
        <div className="footer-about">
          <b>The NeetCode Handbook</b>
          <p>For people who find DSA difficult. Take it one pointer at a time.</p>
        </div>
        <nav aria-label="Find Anuj">
          <span>Find Anuj</span>
          {LINKS.map(({ label, url, icon }) => (
            <a key={label} href={url} target="_blank" rel="noreferrer">
              <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={icon} /></svg>
              {label}
            </a>
          ))}
        </nav>
      </div>
    </footer>
  );
}
