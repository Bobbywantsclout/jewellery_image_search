import React, { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState([]);

  const handleFileChange = async (event) => {
    const selectedFile = event.target.files[0];
    if (!selectedFile) return;

    setFile(selectedFile);
    setLoading(true);

    try {
      const formData = new FormData();
      formData.append("file", selectedFile);

      // Call your FastAPI backend
      const res = await fetch("http://localhost:8000/search", {
        method: "POST",
        body: formData,
      });

      if (!res.ok) throw new Error(`HTTP error! status: ${res.status}`);

      const data = await res.json();

      // Map backend results into frontend format
      const formatted = (data.results || []).map((item, idx) => {
        const distance = typeof item.distance === "number" ? item.distance : 0;
        const similarity = Math.max(0, 100 - distance); // crude similarity estimate

        return {
          id: idx + 1,
          name: item.filename,
          similarity,
          distance,
          bestMatch: idx === 0,
          image: `/processed/${item.filename}`, // matches public/processed folder
        };
      });

      setResults(formatted);
    } catch (err) {
      console.error("Search failed:", err);
      alert("Search failed. Check backend URL and response format.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="brand">
          <h1 className="title">Jewellery Image Search</h1>
        </div>
        <p className="subtitle">
          Discover visually similar pieces with premium precision
        </p>
      </header>

      {/* Upload Section */}
      <main className="content">
        <div className="upload-card">
          <h2 className="section-title">Upload a jewellery image</h2>
          <p className="section-help">
            We'll find the closest matches from the catalog.
          </p>
          <label className="file-button">
            Choose file
            <input type="file" accept="image/*" onChange={handleFileChange} />
          </label>
          {loading && <p className="loading">Searching for matches…</p>}
        </div>

        {/* Show query image */}
        {file && (
          <div className="query-preview">
            <h2 className="results-title">Query image</h2>
            <div className="thumb">
              <img src={URL.createObjectURL(file)} alt="query" />
              <span className="badge">Query</span>
            </div>
          </div>
        )}

        {/* Results */}
        {results.length > 0 && (
          <>
            <h2 className="results-title">Top matches</h2>
            <div className="results-grid">
              {results.map((item) => (
                <div
                  key={item.id}
                  className={`result-item ${
                    item.bestMatch ? "best-match" : ""
                  }`}
                >
                  <div className="thumb">
                    <img src={item.image} alt={item.name} />
                    {item.bestMatch && (
                      <span className="badge">Best match</span>
                    )}
                    <div className="overlay">
                      <p className="overlay-text">{item.name}</p>
                    </div>
                  </div>
                  <div className="meta">
                    <div className="similarity-bar">
                      <div
                        className="fill"
                        style={{ width: `${item.similarity}%` }}
                      ></div>
                    </div>
                    <p className="score">
                      Similarity: {item.similarity?.toFixed(2)}% | Distance:{" "}
                      {item.distance?.toFixed(4)}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </>
        )}
      </main>

      {/* Footer */}
      <footer className="footer">© 2026 Jewellery Search</footer>
    </div>
  );
}

export default App;