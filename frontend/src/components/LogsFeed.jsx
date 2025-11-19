const LogsFeed = ({ entries = [] }) => (
  <div className="bg-slate-900 rounded-lg border border-slate-800 p-4 space-y-2">
    {entries.map((entry, idx) => (
      <div key={idx} className="text-xs font-mono text-slate-300">
        <span className="text-slate-500">[{entry.timestamp}]</span> {entry.message}
      </div>
    ))}
    {!entries.length && <p className="text-slate-500 text-sm">No log events.</p>}
  </div>
);

export default LogsFeed;
