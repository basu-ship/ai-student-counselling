// src/pages/Home.jsx
import React, { useState, useRef, useEffect } from "react";
import ChatBubble from "../components/ChatBubble";
import axios from "axios";
import { motion } from "framer-motion";

const BACKEND_URL = "https://ai-counselling-back.onrender.com/analyze";
const COUNSELLOR_PHONE = "+91-8832459XXX";

export default function Home() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Hello! I am your virtual counselor. You can share anything on your mind.",
      time: new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit",
      }),
    },
  ]);

  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [typing, setTyping] = useState(false);
  const [showHighRiskModal, setShowHighRiskModal] = useState(false);
  const scrollRef = useRef(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages, typing, loading]);

  const typeOut = (fullText) => {
    setTyping(true);
    const time = new Date().toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
    });

    setMessages((prev) => [...prev, { role: "assistant", text: "", time }]);

    let idx = 0;
    const interval = setInterval(() => {
      idx++;
      setMessages((prev) => {
        const updated = [...prev];
        updated[updated.length - 1].text = fullText.slice(0, idx);
        return updated;
      });

      if (idx >= fullText.length) {
        clearInterval(interval);
        setTyping(false);
      }
    }, 6);
  };

  const sendMessage = async (text) => {
    if (!text.trim()) return;

    const time = new Date().toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
    });

    setMessages((prev) => [...prev, { role: "user", text, time }]);
    setInput("");
    setLoading(true);

    try {
      const res = await axios.post(BACKEND_URL, { text });
      const data = res.data || {};
      const stress = data.stress || {};
      const responseText = data.response_text || "Sorry, I could not respond.";
      const mood = stress.stress_level || "Unknown";

      const risk = (stress.risk || "").toLowerCase();
      if (risk === "high" || risk === "urgent") {
        setShowHighRiskModal(true);
      }

      const moodColor =
        mood === "Urgent"
          ? "🔴 Urgent"
          : mood === "High"
          ? "🟥 High"
          : mood === "Medium"
          ? "🟧 Medium"
          : "🟩 Low";

      const finalText = `${responseText}\n\nDetected mood: ${moodColor}`;
      typeOut(finalText);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: "Server error. Try again.", time },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    sendMessage(input);
  };

  return (
    <>
      {/* ✅ FULL SCREEN CHAT CONTAINER */}
      <section className="w-full flex justify-center">
        <div className="w-full max-w-[1400px] bg-slate-900/60 border border-slate-700 rounded-xl p-6 shadow-lg flex flex-col min-h-[85vh]">
          <h2 className="text-xl font-semibold mb-4">Chat with counselor</h2>

          {/* ✅ FULL HEIGHT CHAT AREA */}
          <div
            ref={scrollRef}
            className="flex-1 overflow-auto p-2 space-y-2 rounded-md"
          >
            {messages.map((m, i) => (
              <ChatBubble key={i} message={m} />
            ))}
          </div>

          {/* ✅ INPUT BAR FULL WIDTH */}
          <form onSubmit={handleSubmit} className="mt-4 flex gap-2">
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Share anything on your mind..."
              className="flex-1 bg-slate-800/60 border border-slate-700 rounded-md px-4 py-2"
              disabled={loading || typing}
            />
            <button
              type="submit"
              className="px-4 py-2 rounded-md bg-sky-500 text-white disabled:opacity-60"
              disabled={loading || typing}
            >
              {loading || typing ? "Thinking..." : "Send"}
            </button>
          </form>
        </div>
      </section>

      {/* ✅ HIGH RISK MODAL */}
      {showHighRiskModal && (
        <motion.div className="fixed inset-0 flex items-center justify-center bg-black/50 z-50">
          <div className="bg-white p-6 rounded-lg text-gray-900 w-full max-w-md">
            <h3 className="text-lg font-semibold mb-3">Immediate Support Needed</h3>
            <p className="mb-2">
              You might be experiencing serious distress. Please contact your counselor immediately.
            </p>
            <p className="mb-4">
              <strong>Counsellor:</strong> {COUNSELLOR_PHONE}
            </p>
            <button
              onClick={() => setShowHighRiskModal(false)}
              className="px-3 py-2 rounded bg-slate-200"
            >
              Close
            </button>
          </div>
        </motion.div>
      )}
    </>
  );
}
