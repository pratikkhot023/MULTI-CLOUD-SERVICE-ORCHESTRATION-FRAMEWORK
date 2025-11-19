import { useEffect, useState } from 'react';
import LogsFeed from '../components/LogsFeed.jsx';

const Logs = () => {
  const [entries, setEntries] = useState([]);

  useEffect(() => {
    const interval = setInterval(() => {
      setEntries((prev) => [
        {
          timestamp: new Date().toISOString(),
          message: 'Policy evaluation executed successfully.'
        },
        ...prev
      ].slice(0, 15));
    }, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <section className="space-y-4">
      <h2 className="text-xl font-semibold text-white">Event Logs</h2>
      <LogsFeed entries={entries} />
    </section>
  );
};

export default Logs;
