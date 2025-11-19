import { useState } from 'react';
import Header from './components/Header.jsx';
import Home from './pages/Home.jsx';
import DeployService from './pages/DeployService.jsx';
import CloudView from './pages/CloudView.jsx';
import Monitoring from './pages/Monitoring.jsx';
import Logs from './pages/Logs.jsx';

const tabs = [
  { id: 'home', label: 'Home', component: Home },
  { id: 'deploy', label: 'Deploy', component: DeployService },
  { id: 'cloud', label: 'Cloud View', component: CloudView },
  { id: 'monitor', label: 'Monitoring', component: Monitoring },
  { id: 'logs', label: 'Logs', component: Logs }
];

const App = () => {
  const [activeTab, setActiveTab] = useState('home');
  const ActiveComponent = tabs.find((tab) => tab.id === activeTab)?.component || Home;

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <Header />
      <nav className="flex flex-wrap gap-2 p-4 bg-slate-900 border-b border-slate-800">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`px-4 py-2 rounded-full text-sm font-medium ${
              activeTab === tab.id ? 'bg-secondary text-slate-900' : 'bg-slate-800 text-slate-300'
            }`}
          >
            {tab.label}
          </button>
        ))}
      </nav>
      <main className="p-6">
        <div className="max-w-6xl mx-auto">
          <ActiveComponent />
        </div>
      </main>
    </div>
  );
};

export default App;
