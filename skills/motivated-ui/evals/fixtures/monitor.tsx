// Synthetic review fixture. No application dependencies are bundled.
type Feed = {
  connected: boolean;
  updatedAt: string | null;
  error: string | null;
  reconnect: () => void;
};

export function Overview({ feed }: { feed: Feed }) {
  const { connected, updatedAt, error, reconnect } = feed;
  return (
    <main style={{ "--brand-accent": "#7c3aed" } as React.CSSProperties}>
      <h1>Service overview</h1>
      <span className="status"><i className="pulse-green" />LIVE</span>
      {error && (
        <section aria-label="Connection error">
          <p>{error}</p>
          <button onClick={() => {}}>Retry connection</button>
        </section>
      )}
      <div className="service-grid">
        {["Orders", "Billing"].map((service) => (
          <article className="service-card" key={service}>
            <h2>{service}</h2>
            <a href={`/services/${service.toLowerCase()}`}>View service</a>
          </article>
        ))}
      </div>
    </main>
  );
}

// Example input: { connected: false, updatedAt: "2026-12-09T02:00:00Z",
// error: "Monitoring connection lost", reconnect: suppliedByApp }
