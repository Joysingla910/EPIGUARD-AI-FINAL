import { useState } from "react";

const labels = {
  0: "🟢 Normal Beat",
  1: "🟡 Supraventricular Beat",
  2: "🔴 Ventricular Beat",
  3: "🟠 Fusion Beat",
  4: "⚫ Unknown Beat",
};

export default function ECGAnalysis() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  async function uploadFile() {
    if (!file) {
      alert("Select CSV File");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://127.0.0.1:8000/predict/ecg", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      setResult(data);
    } catch (err) {
      alert("Prediction Failed");
    }
  }

  return (
    <div className="bg-slate-900 rounded-xl p-6 mt-8">

      <h2 className="text-2xl font-bold mb-4">
        ECG AI Analysis
      </h2>

      <p className="mb-4 text-gray-300">
        Upload MIT-BIH ECG CSV sample for AI prediction.
      </p>

      <input
        type="file"
        accept=".csv"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button
        onClick={uploadFile}
        className="bg-green-600 hover:bg-green-700 transition px-4 py-2 rounded mt-4 block"
      >
        Predict ECG
      </button>

      {result && (

        <div className="mt-8 bg-slate-800 rounded-xl p-6">

          <h2 className="text-3xl font-bold mb-6">
            AI ECG Report
          </h2>

          {/* Overall Diagnosis */}

          <div className="bg-slate-900 rounded-lg p-5 mb-6">

            <h3 className="text-2xl font-bold mb-3">
              Overall Diagnosis
            </h3>

            <p
            className={`text-2xl font-bold ${
            result.risk_level === "Low"
            ? "text-green-400"
            : result.risk_level === "Medium"
            ? "text-yellow-400"
            : "text-red-500"
            }`}
                >   
                {result.overall_status}
            </p>

            <p className="text-gray-300 mt-2">
            AI analyzed{" "}
            <span className="font-bold">
            {result.total_samples}
            </span>{" "}
            ECG beats using the trained XGBoost Arrhythmia Detection Model with an accuracy of 98.08%.
            </p>

          </div>

          {/* Summary */}

        <div className="grid grid-cols-2 md:grid-cols-3 gap-5 mb-6">

        <div className="bg-slate-900 rounded-lg p-4">
        <h3>Total Samples</h3>
        <p className="text-3xl text-green-400 font-bold">
        {result.total_samples}
        </p>
        </div>

        <div className="bg-slate-900 rounded-lg p-4">
        <h3>Normal Beats</h3>
        <p className="text-3xl text-green-500 font-bold">
        {result.normal_beats}
        </p>
        </div>

        <div className="bg-slate-900 rounded-lg p-4">
        <h3>Abnormal Beats</h3>
        <p className="text-3xl text-red-500 font-bold">
        {result.abnormal_beats}
        </p>
        </div>

        <div className="bg-slate-900 rounded-lg p-4">
        <h3>Risk Level</h3>
        <p className="text-3xl text-yellow-400 font-bold">
        {result.risk_level}
        </p>
        </div>

        <div className="bg-slate-900 rounded-lg p-4">
        <h3>Overall Status</h3>
        <p className="text-xl text-cyan-400 font-bold">
        {result.overall_status}
        </p>
        </div>

        <div className="bg-slate-900 rounded-lg p-4">
        <h3>Model Accuracy</h3>
        <p className="text-3xl text-blue-400 font-bold">
        98.08%
        </p>
        </div>

        </div>

          {/* Recommendation */}

        <div className="bg-slate-900 rounded-lg p-5 mb-6">

        <h3 className="text-xl font-bold mb-3">
            AI Recommendation
        </h3>

        {result.risk_level === "Low" && (
            <ul className="space-y-2 text-green-400">
            <li>✅ ECG appears Normal</li>
            <li>✅ Continue Regular Monitoring</li>
            <li>✅ Maintain Healthy Lifestyle</li>
            </ul>
        )}

        {result.risk_level === "Medium" && (
            <ul className="space-y-2 text-yellow-400">
            <li>⚠ Minor Arrhythmia Detected</li>
            <li>⚠ Repeat ECG after some time</li>
            <li>⚠ Consult Cardiologist if symptoms persist</li>
            </ul>
        )}

        {result.risk_level === "High" && (
            <ul className="space-y-2 text-red-500">
            <li>🚨 Abnormal ECG Detected</li>
            <li>🚨 Immediate Cardiologist Consultation Recommended</li>
            <li>🚨 Continuous ECG Monitoring Required</li>
            </ul>
        )}

        </div>

          {/* Table */}

          <div className="max-h-[500px] overflow-y-auto rounded-lg">

            <table className="w-full text-left">

              <thead className="sticky top-0 bg-slate-900">

                <tr>

                  <th className="p-3">Sample</th>

                  <th className="p-3">Diagnosis</th>

                  <th className="p-3">Confidence</th>

                </tr>

              </thead>

              <tbody>

                {result.results.slice(0, 100).map((item) => (

                  <tr
                    key={item.sample}
                    className="border-b border-slate-700 hover:bg-slate-700"
                  >

                    <td className="p-3">
                      {item.sample}
                    </td>

                    <td className="p-3 font-semibold">
                      {labels[item.prediction] || item.prediction}
                    </td>

                    <td className="p-3 text-green-400 font-bold">
                      {Number(item.confidence).toFixed(2)}%
                    </td>

                  </tr>

                ))}

              </tbody>

            </table>

          </div>

          <p className="text-gray-400 text-sm mt-4">
            Showing first 100 ECG beats out of {result.total_samples} analyzed samples.
          </p>

        </div>

      )}

    </div>
  );
}