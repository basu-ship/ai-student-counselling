// src/pages/Journal.jsx
import React, { useEffect, useState } from "react";
import jsPDF from "jspdf";
import autoTable from "jspdf-autotable";
import { useToast } from "../components/ToastProvider";

export default function Journal() {
  const toast = useToast();
  const [entries, setEntries] = useState([]);

  useEffect(() => {
    const saved = JSON.parse(localStorage.getItem("counsel_journal") || "[]");
    setEntries(saved);
  }, []);

  // -------------------------
  // PDF EXPORT FUNCTION
  // -------------------------
  const exportPDF = () => {
    if (entries.length === 0) {
      toast.showToast("No journal entries to export.", { type: "info" });
      return;
    }

    const doc = new jsPDF();
    doc.setFontSize(18);
    doc.text("AI Counselling Journal", 14, 20);

    const rows = entries.map((entry, index) => [
      index + 1,
      entry.text,
      entry.time,
    ]);

    autoTable(doc, {
      startY: 30,
      head: [["#", "Entry", "Time"]],
      body: rows,
      styles: { fontSize: 10, cellPadding: 2 },
      columnStyles: {
        1: { cellWidth: 110 }, // entry text
        2: { cellWidth: 40 },  // time
      },
    });

    doc.save("counselling_journal.pdf");
    toast.showToast("PDF exported successfully!", { type: "success" });
  };

  // -------------------------
  // JSX RETURN
  // -------------------------
  return (
    <div className="bg-slate-900/60 border border-slate-700 rounded-xl p-6 shadow-lg text-white min-h-[70vh]">
      <div className="flex items-center justify-between mb-4">
        <h2 className="text-2xl font-semibold">Your Journal</h2>

        <button
          onClick={exportPDF}
          className="px-4 py-2 bg-sky-500 rounded hover:bg-sky-600"
        >
          Export PDF
        </button>
      </div>

      {entries.length === 0 ? (
        <p className="text-slate-400">No journal entries yet.</p>
      ) : (
        <div className="space-y-4 mt-4">
          {entries.map((entry) => (
            <div
              key={entry.id}
              className="bg-slate-800 p-3 rounded-lg border border-slate-700"
            >
              <p className="whitespace-pre-line">{entry.text}</p>
              <div className="text-xs mt-2 text-slate-400">{entry.time}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
