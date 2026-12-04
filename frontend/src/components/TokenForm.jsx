import { useState } from "react";
import { adminToken } from "../api.js";

export default function TokenForm({ purpose = "delete" }) {
  const [saved, setSaved] = useState(Boolean(adminToken.get()));
  const [value, setValue] = useState("");
  return (
    <section className="card" aria-labelledby="token-title">
      <h2 id="token-title">Admin token</h2>
      {saved ? (
        <p>
          Token saved for this tab.{" "}
          <button type="button" className="button small" onClick={() => (adminToken.set(""), setSaved(false))}>
            Forget it
          </button>
        </p>
      ) : (
        <form
          className="inline-form"
          onSubmit={(e) => {
            e.preventDefault();
            adminToken.set(value.trim());
            setValue("");
            setSaved(Boolean(value.trim()));
          }}
        >
          <label htmlFor="admin-token">Token needed to {purpose} (kept until this tab is closed)</label>
          <input id="admin-token" type="password" autoComplete="off" value={value} onChange={(e) => setValue(e.target.value)} />
          <button type="submit" className="button">Save</button>
        </form>
      )}
    </section>
  );
}
