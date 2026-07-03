import React, { useState } from 'react';
import axios from 'axios';
import { Shield, ShieldAlert, CheckCircle, Activity, Code2 } from 'lucide-react';
import { 
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip as RechartsTooltip, ResponsiveContainer,
  PieChart, Pie, Cell 
} from 'recharts';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

function App() {
  const [code, setCode] = useState(`def get_user_data(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    db.execute(query)
    
    password = "super_secret_password"
    
    return db.fetch()`);
    
  const [isScanning, setIsScanning] = useState(false);
  const [results, setResults] = useState(null);
  const [activeTab, setActiveTab] = useState('scan'); // scan, threats, fixes, analytics

  const handleScan = async () => {
    setIsScanning(true);
    try {
      const response = await axios.post(`${API_URL}/scan`, { code });
      setResults(response.data);
      setActiveTab('threats');
    } catch (error) {
      console.error("Scanning failed:", error);
      alert("Failed to connect to backend. Is it running?");
    }
    setIsScanning(false);
  };

  const getRiskColor = (level) => {
    switch (level) {
      case 'CRITICAL': return 'text-danger';
      case 'HIGH': return 'text-warning';
      case 'MEDIUM': return 'text-yellow-400';
      default: return 'text-accent';
    }
  };

  const COLORS = ['#ef4444', '#f59e0b', '#3b82f6', '#10b981'];

  return (
    <div className="min-h-screen p-6 font-sans">
      <header className="flex items-center justify-between mb-8">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-primary/20 rounded-lg">
            <Shield className="w-8 h-8 text-primary" />
          </div>
          <div>
            <h1 className="text-2xl font-bold bg-gradient-to-r from-primary to-secondary bg-clip-text text-transparent">
              SentinelAI
            </h1>
            <p className="text-slate-400 text-sm">Automated Vulnerability Detection & Self-Healing</p>
          </div>
        </div>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        {/* Left Column: Code Input & Controls */}
        <div className="lg:col-span-5 flex flex-col gap-4">
          <div className="glass-panel p-4 rounded-xl flex-grow flex flex-col">
            <div className="flex items-center justify-between mb-2">
               <h2 className="text-lg font-semibold flex items-center gap-2">
                 <Code2 className="w-5 h-5 text-slate-400" />
                 Target Source Code
               </h2>
               <button 
                onClick={handleScan}
                disabled={isScanning}
                className={`px-4 py-2 rounded-lg font-medium transition-all ${
                  isScanning 
                  ? 'bg-slate-700 text-slate-400 cursor-not-allowed'
                  : 'bg-primary hover:bg-blue-600 text-white shadow-lg shadow-primary/25'
                }`}
               >
                 {isScanning ? 'Scanning...' : 'Run Hybrid Scan'}
               </button>
            </div>
            <textarea 
              value={code}
              onChange={(e) => setCode(e.target.value)}
              className="flex-grow w-full bg-slate-900 border border-slate-700 rounded-lg p-4 font-mono text-sm text-green-400 focus:outline-none focus:border-primary transition-colors resize-none min-h-[400px]"
              spellCheck="false"
            />
          </div>
        </div>

        {/* Right Column: Results Dashboard */}
        <div className="lg:col-span-7 flex flex-col gap-4">
          <div className="glass-panel rounded-xl flex overflow-hidden">
            <button 
              className={`flex-1 py-3 font-medium text-sm transition-colors ${activeTab === 'threats' ? 'bg-surface border-b-2 border-primary text-white' : 'bg-transparent text-slate-400 hover:bg-surface/50'}`}
              onClick={() => setActiveTab('threats')}
            >
              Detected Threats
            </button>
            <button 
              className={`flex-1 py-3 font-medium text-sm transition-colors ${activeTab === 'fixes' ? 'bg-surface border-b-2 border-primary text-white' : 'bg-transparent text-slate-400 hover:bg-surface/50'}`}
              onClick={() => setActiveTab('fixes')}
            >
              Auto-Fix Patches
            </button>
            <button 
              className={`flex-1 py-3 font-medium text-sm transition-colors ${activeTab === 'analytics' ? 'bg-surface border-b-2 border-primary text-white' : 'bg-transparent text-slate-400 hover:bg-surface/50'}`}
              onClick={() => setActiveTab('analytics')}
            >
              Compliance & Analytics
            </button>
          </div>

          <div className="glass-panel p-6 rounded-xl flex-grow overflow-auto">
            {!results && !isScanning && (
              <div className="h-full flex flex-col items-center justify-center text-slate-500 gap-4">
                <ShieldAlert className="w-16 h-16 opacity-20" />
                <p>Enter code and run scan to view insights</p>
              </div>
            )}
            
            {isScanning && (
              <div className="h-full flex flex-col items-center justify-center text-primary gap-4">
                <Activity className="w-12 h-12 animate-pulse" />
                <p className="animate-pulse font-medium">Running Hybrid Fusion Engine...</p>
              </div>
            )}

            {results && !isScanning && activeTab === 'threats' && (
              <div className="space-y-4">
                {results.threats.length === 0 ? (
                  <p className="text-accent flex items-center gap-2"><CheckCircle className="w-5 h-5"/> No vulnerabilities detected.</p>
                ) : (
                  results.threats.map((threat, idx) => (
                    <div key={idx} className="bg-slate-900 border border-slate-700 p-4 rounded-lg">
                      <div className="flex justify-between items-start mb-2">
                        <h3 className="font-semibold text-lg text-slate-200">{threat.type}</h3>
                        <span className={`px-2 py-1 rounded text-xs font-bold bg-slate-800 ${getRiskColor(threat.risk_level)}`}>
                          {threat.risk_level} ({threat.risk_score})
                        </span>
                      </div>
                      <p className="text-sm text-slate-400 mb-2">Line: {threat.line_number} | LLM Confidence: {Math.round(threat.confidence * 100)}%</p>
                      <pre className="bg-slate-950 p-3 rounded text-sm text-danger overflow-x-auto">
                        <code>{threat.snippet}</code>
                      </pre>
                      {threat.reasoning && (
                         <div className="mt-3 text-sm text-slate-300 border-l-2 border-slate-600 pl-3">
                           <strong>AI Reasoning:</strong> {threat.reasoning}
                         </div>
                      )}
                    </div>
                  ))
                )}
              </div>
            )}

            {results && !isScanning && activeTab === 'fixes' && (
              <div className="space-y-4">
                 {results.fixes.length === 0 ? (
                  <p className="text-slate-500">No fixes generated.</p>
                ) : (
                  results.fixes.map((fix, idx) => (
                    <div key={idx} className="bg-slate-900 border border-slate-700 p-4 rounded-lg">
                      <div className="flex justify-between items-center mb-3">
                        <h3 className="font-semibold text-slate-200">Patch Generation</h3>
                        {fix.validation_passed ? (
                          <span className="flex items-center gap-1 text-xs font-bold text-accent bg-accent/10 px-2 py-1 rounded">
                            <CheckCircle className="w-4 h-4"/> Validation Passed
                          </span>
                        ) : (
                          <span className="flex items-center gap-1 text-xs font-bold text-warning bg-warning/10 px-2 py-1 rounded">
                            <ShieldAlert className="w-4 h-4"/> Validation Failed
                          </span>
                        )}
                      </div>
                      <div className="grid grid-cols-2 gap-4">
                        <div>
                          <p className="text-xs text-slate-400 mb-1">Original</p>
                          <pre className="bg-slate-950 p-3 rounded text-xs text-danger overflow-x-auto opacity-70">
                            <code>{fix.original_snippet}</code>
                          </pre>
                        </div>
                        <div>
                          <p className="text-xs text-slate-400 mb-1">Proposed Fix</p>
                          <pre className="bg-slate-950 p-3 rounded text-xs text-accent overflow-x-auto">
                            <code>{fix.proposed_fix}</code>
                          </pre>
                        </div>
                      </div>
                    </div>
                  ))
                )}
              </div>
            )}

            {results && !isScanning && activeTab === 'analytics' && (
              <div className="grid grid-cols-2 gap-6">
                <div className="col-span-2 grid grid-cols-3 gap-4">
                  <div className="bg-slate-900 border border-slate-700 p-4 rounded-lg text-center">
                    <p className="text-slate-400 text-sm">Total Threats</p>
                    <p className="text-2xl font-bold text-white">{results.analytics.summary.total_vulnerabilities}</p>
                  </div>
                  <div className="bg-slate-900 border border-slate-700 p-4 rounded-lg text-center">
                    <p className="text-slate-400 text-sm">Avg Risk Score</p>
                    <p className="text-2xl font-bold text-warning">{results.analytics.summary.average_risk_score}</p>
                  </div>
                  <div className="bg-slate-900 border border-slate-700 p-4 rounded-lg text-center">
                    <p className="text-slate-400 text-sm">Fix Success Rate</p>
                    <p className="text-2xl font-bold text-accent">{results.analytics.summary.fix_success_rate}%</p>
                  </div>
                </div>

                <div className="col-span-2 lg:col-span-1 bg-slate-900 border border-slate-700 p-4 rounded-lg">
                  <h3 className="font-semibold text-sm mb-4">OWASP Distribution</h3>
                  <div className="h-48">
                    <ResponsiveContainer width="100%" height="100%">
                      <PieChart>
                        <Pie
                          data={Object.entries(results.compliance_report.owasp_distribution).map(([name, value]) => ({name, value}))}
                          cx="50%" cy="50%" innerRadius={40} outerRadius={70} paddingAngle={5} dataKey="value"
                        >
                          {Object.entries(results.compliance_report.owasp_distribution).map((entry, index) => (
                            <Cell key={\`cell-\${index}\`} fill={COLORS[index % COLORS.length]} />
                          ))}
                        </Pie>
                        <RechartsTooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '8px' }}/>
                      </PieChart>
                    </ResponsiveContainer>
                  </div>
                </div>

                 <div className="col-span-2 lg:col-span-1 bg-slate-900 border border-slate-700 p-4 rounded-lg">
                  <h3 className="font-semibold text-sm mb-4">Vulnerability Trend (Simulated)</h3>
                  <div className="h-48">
                    <ResponsiveContainer width="100%" height="100%">
                      <LineChart data={results.analytics.trends}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                        <XAxis dataKey="date" stroke="#94a3b8" fontSize={12}/>
                        <YAxis stroke="#94a3b8" fontSize={12}/>
                        <RechartsTooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '8px' }}/>
                        <Line type="monotone" dataKey="vuln_count" stroke="#3b82f6" strokeWidth={2} dot={{ r: 4 }} activeDot={{ r: 6 }}/>
                      </LineChart>
                    </ResponsiveContainer>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;
