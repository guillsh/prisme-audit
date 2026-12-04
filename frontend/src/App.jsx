import { Link, Route, Routes } from "react-router-dom";
import Projects from "./pages/Projects.jsx";
import Project from "./pages/Project.jsx";

export default function App() {
  return (
    <>
      <a className="skip-link" href="#main">Skip to content</a>
      <header className="topbar">
        <Link to="/" className="brand" aria-label="Prisme, all projects">
          <svg viewBox="0 0 32 32" width="22" height="22" aria-hidden="true">
            <path d="M16 3 29 27H3z" fill="#fff" />
            <path d="M16 11v16M16 11 9 27M16 11l7 16" stroke="#236a97" strokeWidth="1.8" fill="none" />
          </svg>
          Prisme
        </Link>
        <nav aria-label="Main">
          <Link to="/">Projects</Link>
        </nav>
      </header>
      <main id="main" tabIndex={-1}>
        <Routes>
          <Route path="/" element={<Projects />} />
          <Route path="/project/:name/snapshot/:snap/*" element={<Project />} />
          <Route path="/project/:name/*" element={<Project />} />
          <Route path="*" element={<p className="page">Page not found. <Link to="/">Back to the projects</Link></p>} />
        </Routes>
      </main>
    </>
  );
}
