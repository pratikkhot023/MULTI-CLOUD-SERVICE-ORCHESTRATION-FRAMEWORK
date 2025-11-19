const MetricCard = ({ title, value, unit }) => (
  <div className="bg-slate-800 rounded-lg p-4 border border-slate-700">
    <p className="text-xs uppercase tracking-widest text-slate-400">{title}</p>
    <p className="text-3xl font-bold text-white">
      {value}
      <span className="text-base text-slate-400 ml-2">{unit}</span>
    </p>
  </div>
);

export default MetricCard;
