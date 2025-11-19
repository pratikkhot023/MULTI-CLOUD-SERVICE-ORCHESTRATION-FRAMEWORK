import { useEffect, useState } from 'react';
import { fetchMetrics } from '../api/client';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import MetricCard from '../components/MetricCard.jsx';

const Monitoring = () => {
  const [metrics, setMetrics] = useState([]);

  const hydrate = async () => {
    const { data } = await fetchMetrics();
    const enriched = data.map((entry, index) => ({ ...entry, idx: index }));
    setMetrics(enriched);
  };

  useEffect(() => {
    hydrate();
    const interval = setInterval(hydrate, 10000);
    return () => clearInterval(interval);
  }, []);

  const avgCpu = metrics.reduce((acc, cur) => acc + cur.cpu, 0) / (metrics.length || 1);
  const avgMem = metrics.reduce((acc, cur) => acc + cur.memory, 0) / (metrics.length || 1);

  return (
    <section className="space-y-6">
      <h2 className="text-xl font-semibold text-white">Monitoring Dashboard</h2>
      <div className="grid md:grid-cols-2 gap-4">
        <MetricCard title="Average CPU" value={avgCpu.toFixed(1)} unit="%" />
        <MetricCard title="Average Memory" value={avgMem.toFixed(1)} unit="%" />
      </div>
      <div className="bg-slate-900 rounded-lg border border-slate-800 p-4" style={{ height: 320 }}>
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={metrics}>
            <XAxis dataKey="resource_id" stroke="#94a3b8" />
            <YAxis stroke="#94a3b8" domain={[0, 100]} />
            <Tooltip contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #334155' }} />
            <Legend />
            <Line type="monotone" dataKey="cpu" stroke="#38bdf8" name="CPU %" />
            <Line type="monotone" dataKey="memory" stroke="#fbbf24" name="Memory %" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
};

export default Monitoring;
