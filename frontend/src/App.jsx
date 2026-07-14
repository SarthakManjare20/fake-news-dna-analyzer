import { useState } from "react";
import "./App.css";
import Navbar from "./components/Navbar";

function ScoreDisplay({ score }) {
  const percentage = Math.round(score * 100);

  let label = "Unknown";
  let colorClass = "score-neutral";

  if (score >= 0.7) {
    label = "Likely Trustworthy";
    colorClass = "score-good";
  } else if (score >= 0.4) {
    label = "Uncertain / Mixed";
    colorClass = "score-warning";
  } else {
    label = "Likely Misinformation";
    colorClass = "score-bad";
  }

  return (
    <div className={`score-display ${colorClass}`}>
      <div className="score-number">{percentage}%</div>
      <div className="score-label">{label}</div>
    </div>
  );
}

function ClaimCard({ claim }) {
  const factCheck = claim.fact_check;

  return (
    <div className="claim-card">
      <p className="claim-sentence">"{claim.sentence}"</p>

      {factCheck.found ? (
        <div className="fact-check-found">
          <span className="fact-icon">✓</span>
          <strong>Fact-check found:</strong> {factCheck.verdict}
          <br />
          <span className="fact-check-source">
            Source:{" "}
            <a href={factCheck.url} target="_blank" rel="noreferrer">
              {factCheck.source}
            </a>
          </span>
        </div>
      ) : (
        <div className="fact-check-not-found">
          <span className="fact-icon-neutral">–</span>
          No existing fact-check found for this claim.
        </div>
      )}
    </div>
  );
}

function App() {
  const [articleText, setArticleText] = useState("");
  const [source, setSource] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async () => {
    setLoading(true);
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:5000/api/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: articleText, source: source }),
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      console.log("Error:", error);
      alert("Something went wrong. Make sure your backend is running.");
    }

    setLoading(false);
  };

  return (
    <>
    <Navbar />
    <div className="app-container">
        <span className="eyebrow">MISINFORMATION ANALYSIS</span>
        <h1>Fake News DNA Analyzer</h1>
        <p>Paste an article or WhatsApp forward below to check its credibility.</p>

      <div className="input-card">
        <textarea
          value={articleText}
          onChange={(e) => setArticleText(e.target.value)}
          placeholder="Paste article text here..."
          rows={8}
        />

        <input
          type="text"
          value={source}
          onChange={(e) => setSource(e.target.value)}
          placeholder="Source website (optional), e.g. bbc.com"
        />

        <button onClick={handleAnalyze} disabled={loading}>
          {loading ? "Analyzing..." : "Analyze"}
        </button>
      </div>

      {loading && (
        <div className="loading-box">
          <div className="spinner"></div>
          <p>Analyzing claims and cross-checking facts...</p>
        </div>
      )}

      {result && !loading && (
        <div className="result-box">
          <ScoreDisplay score={result.truth_dna.truth_dna_score} />

          <div className="source-info">
            Source checked: <strong>{result.source_credibility.domain}</strong>{" "}
            ({result.source_credibility.status})
          </div>

          <h3>Claims Found</h3>
          {result.claims.map((claim, index) => (
            <ClaimCard key={index} claim={claim} />
          ))}
        </div>
      )}
      
    </div>
    </>
  );
}

export default App;