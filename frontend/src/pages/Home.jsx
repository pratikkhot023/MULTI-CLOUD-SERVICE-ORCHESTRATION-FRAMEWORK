const features = [
  {
    title: 'YANG-Driven Automation',
    description: 'Standardized service templates enable reproducible deployments across clouds.'
  },
  {
    title: 'Policy-Based Scaling',
    description: 'CPU and memory thresholds trigger horizontal and vertical scale actions.'
  },
  {
    title: 'Unified Monitoring',
    description: 'CloudWatch, Azure Monitor, and OpenStack Telemetry normalized into a single stream.'
  }
];

const Home = () => (
  <section className="space-y-6">
    <div>
      <h2 className="text-xl font-semibold text-white">Project Overview</h2>
      <p className="text-slate-300 text-sm">
        Mini ONAP-style orchestrator coordinating AWS, Azure, and OpenStack resources with a FastAPI backend and React dashboard.
      </p>
    </div>
    <div className="grid md:grid-cols-3 gap-4">
      {features.map((feature) => (
        <article key={feature.title} className="bg-slate-900 rounded-lg border border-slate-800 p-4">
          <h3 className="text-lg text-secondary font-medium">{feature.title}</h3>
          <p className="text-slate-400 text-sm">{feature.description}</p>
        </article>
      ))}
    </div>
  </section>
);

export default Home;
