const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000";

export async function fetchReadings(limit = 50) {
  const res = await fetch(`${API_BASE}/readings/?limit=${limit}`);
  if (!res.ok) throw new Error("Failed to fetch readings");
  return res.json();
}

export async function fetchAlerts(limit = 20) {
  const res = await fetch(`${API_BASE}/readings/alerts?limit=${limit}`);
  if (!res.ok) throw new Error("Failed to fetch alerts");
  return res.json();
}

export async function simulateReading() {
  const res = await fetch(`${API_BASE}/readings/simulate`, { method: "POST" });
  if (!res.ok) throw new Error("Failed to simulate reading");
  return res.json();
}

export async function checkModelStatus() {
  const res = await fetch(`${API_BASE}/predict/status`);
  if (!res.ok) throw new Error("Failed to check model status");
  return res.json();
}
