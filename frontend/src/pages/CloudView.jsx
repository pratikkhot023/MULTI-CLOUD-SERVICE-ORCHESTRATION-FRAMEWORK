import { useEffect, useState } from 'react';
import { fetchStatus } from '../api/client';
import ResourceTable from '../components/ResourceTable.jsx';

const CloudView = () => {
  const [resources, setResources] = useState([]);

  useEffect(() => {
    const load = async () => {
      const { data } = await fetchStatus();
      setResources(data.resources);
    };
    load();
  }, []);

  return (
    <section className="space-y-4">
      <h2 className="text-xl font-semibold text-white">Cloud Inventory</h2>
      <ResourceTable resources={resources} />
    </section>
  );
};

export default CloudView;
