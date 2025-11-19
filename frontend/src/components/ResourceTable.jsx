const ResourceTable = ({ resources = [] }) => (
  <div className="overflow-x-auto bg-slate-900 rounded-lg border border-slate-800">
    <table className="min-w-full text-sm">
      <thead className="text-left text-slate-300 uppercase text-xs">
        <tr>
          <th className="p-3">Resource ID</th>
          <th className="p-3">Cloud</th>
        </tr>
      </thead>
      <tbody>
        {resources.map((resource) => (
          <tr key={resource.resource_id} className="border-t border-slate-800">
            <td className="p-3 font-mono text-slate-100">{resource.resource_id}</td>
            <td className="p-3">{resource.cloud}</td>
          </tr>
        ))}
        {!resources.length && (
          <tr>
            <td className="p-3 text-slate-500" colSpan={2}>
              No resources deployed yet.
            </td>
          </tr>
        )}
      </tbody>
    </table>
  </div>
);

export default ResourceTable;
