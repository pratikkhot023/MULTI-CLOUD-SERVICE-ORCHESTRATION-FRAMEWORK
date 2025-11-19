import { useState } from 'react';
import { deployService } from '../api/client';

const DeployService = () => {
  const [serviceName, setServiceName] = useState('sample-vnf');
  const [yangFile, setYangFile] = useState('vnf.yang');
  const [status, setStatus] = useState(null);

  const handleSubmit = async (event) => {
    event.preventDefault();
    try {
      const { data } = await deployService({ service_name: serviceName, yang_file: yangFile });
      setStatus({ type: 'success', message: `Deployed ${data.resource_id} on ${data.cloud}` });
    } catch (error) {
      setStatus({ type: 'error', message: error.response?.data?.detail || 'Deployment failed' });
    }
  };

  return (
    <section className="space-y-6">
      <h2 className="text-xl font-semibold text-white">Deploy Service</h2>
      <form onSubmit={handleSubmit} className="bg-slate-900 p-4 rounded-lg border border-slate-800 space-y-4">
        <div className="grid gap-2">
          <label className="text-sm text-slate-300">Service Name</label>
          <input
            className="bg-slate-800 rounded p-2 border border-slate-700"
            value={serviceName}
            onChange={(e) => setServiceName(e.target.value)}
            required
          />
        </div>
        <div className="grid gap-2">
          <label className="text-sm text-slate-300">YANG File Reference</label>
          <input
            className="bg-slate-800 rounded p-2 border border-slate-700"
            value={yangFile}
            onChange={(e) => setYangFile(e.target.value)}
            required
          />
          <p className="text-xs text-slate-500">Upload YANG models to backend src/yang/models.</p>
        </div>
        <button type="submit" className="bg-secondary text-slate-900 font-semibold px-4 py-2 rounded">
          Deploy
        </button>
      </form>
      {status && (
        <div className={`p-3 rounded text-sm ${status.type === 'success' ? 'bg-green-500/20 text-green-300' : 'bg-red-500/20 text-red-300'}`}>
          {status.message}
        </div>
      )}
    </section>
  );
};

export default DeployService;
