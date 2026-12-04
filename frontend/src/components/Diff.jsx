export default function Diff({ text }) {
  const lines = text.replace(/\n$/, "").split("\n");
  return (
    <pre className="diff" aria-label="Unified diff">
      <code>
        {lines.map((l, i) => {
          const kind = l.startsWith("+++") || l.startsWith("---") ? "head" : l.startsWith("@@") ? "hunk" : l[0] === "+" ? "add" : l[0] === "-" ? "del" : "ctx";
          return (
            <span key={i} className={`d-${kind}`}>
              {l}
              {"\n"}
            </span>
          );
        })}
      </code>
    </pre>
  );
}
