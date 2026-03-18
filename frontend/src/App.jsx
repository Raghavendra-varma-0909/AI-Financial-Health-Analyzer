import { useState } from "react";
import { uploadFile, analyzeFile } from "./api";
import "./App.css";

export default function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleAnalyze = async () => {
    if (!file) return;

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      await uploadFile(file);
      const analysis = await analyzeFile(file);
      setResult(analysis);
    } catch (err) {
      setError("Backend not reachable or analysis failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-black text-white p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-4xl font-bold mb-2">
          Financial Health Assessment
        </h1>
        <p className="text-gray-400 mb-8">
          AI-powered financial insights for SMEs
        </p>

        <div className="bg-slate-800 p-6 rounded-xl shadow-lg mb-6">
          <input
            type="file"
            accept=".csv"
            onChange={(e) => setFile(e.target.files[0])}
            className="mb-4"
          />

          <button
            onClick={handleAnalyze}
            disabled={loading}
            className="bg-indigo-600 hover:bg-indigo-700 px-6 py-2 rounded-lg disabled:opacity-50"
          >
            {loading ? "Analyzing..." : "Analyze Financial Data"}
          </button>
        </div>

        {error && (
          <div className="bg-red-500/20 text-red-400 p-4 rounded-lg">
            {error}
          </div>
        )}

        {result && (
          <div className="bg-slate-800 p-6 rounded-xl shadow-lg">
            <h2 className="text-2xl font-semibold mb-4">
              Financial Health Score
            </h2>

            <pre className="text-sm text-gray-300 overflow-x-auto">
              {JSON.stringify(result, null, 2)}
            </pre>
          </div>
        )}

        <footer className="text-center text-gray-500 mt-12 text-sm">
          © 2026 · Built with FastAPI, React & AI
        </footer>
      </div>
    </div>
  );
}
