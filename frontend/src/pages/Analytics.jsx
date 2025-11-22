import React, { useEffect, useState } from "react";
import { Line, Pie } from "react-chartjs-2";
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, ArcElement, Tooltip, Legend } from "chart.js";

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, ArcElement, Tooltip, Legend);

export default function Analytics() {
  const [entries, setEntries] = useState([]);

  useEffect(() => {
    const saved = JSON.parse(localStorage.getItem("counsel_journal") || "[]");
    setEntries(saved);
  }, []);

  // Convert journal entries to mood labels
  const moodFromText = (text) => {
    if (text.includes("High")) return "High";
    if (text.includes("Medium")) return "Medium";
    return "Low";
  };

  const moodHistory = entries.map((e) => ({
    mood: moodFromText(e.text),
    time: e.time,
  }));

  // Count moods
  const counts = {
    High: moodHistory.filter((m) => m.mood === "High").length,
    Medium: moodHistory.filter((m) => m.mood === "Medium").length,
    Low: moodHistory.filter((m) => m.mood === "Low").length,
  };

  // Mood timeline chart
  const lineData = {
    labels: moodHistory.map((m) => m.time),
    datasets: [
      {
        label: "Mood Trend",
        data: moodHistory.map((m) =>
          m.mood === "High" ? 3 : m.mood === "Medium" ? 2 : 1
        ),
        borderColor: "#0ea5e9",
        backgroundColor: "rgba(14, 165, 233, 0.3)",
        tension: 0.3,
      },
    ],
  };

  // Pie chart
  const pieData = {
    labels: ["High", "Medium", "Low"],
    datasets: [
      {
        data: [counts.High, counts.Medium, counts.Low],
        backgroundColor: ["#ef4444", "#f59e0b", "#10b981"],
        hoverOffset: 8,
      },
    ],
  };

  return (
    <div className="bg-slate-900/60 border border-slate-700 rounded-xl p-6 shadow-lg text-white min-h-[70vh]">
      <h2 className="text-2xl font-semibold mb-6">Mood Analytics</h2>

      {entries.length === 0 ? (
        <p className="text-slate-400">No journal data to analyze.</p>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-10">
          
          {/* Mood Trend */}
          <div className="bg-slate-800/60 p-4 rounded-xl shadow">
            <h3 className="text-lg font-semibold mb-3">Mood Over Time</h3>
            <Line data={lineData} />
          </div>

          {/* Mood Breakdown Pie */}
          <div className="bg-slate-800/60 p-4 rounded-xl shadow">
            <h3 className="text-lg font-semibold mb-3">Mood Breakdown</h3>
            <Pie data={pieData} />
          </div>

        </div>
      )}
    </div>
  );
}
