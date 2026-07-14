const express = require("express");
const axios = require("axios");
const mongoose = require("mongoose");
const cors = require("cors");
require("dotenv").config();

const Analysis = require("./models/Analysis");

const app = express();
const PORT = 5000;

app.use(cors());
app.use(express.json());

// Connect to MongoDB once, when the server starts.
mongoose
  .connect(process.env.MONGODB_URI)
  .then(() => console.log("Connected to MongoDB successfully!"))
  .catch((error) => console.log("MongoDB connection error:", error.message));

app.get("/", (req, res) => {
  res.json({ message: "Hello, the Node.js backend is listening!" });
});

app.post("/api/analyze", async (req, res) => {
  try {
    const { text, source } = req.body;

    const pythonResponse = await axios.post("http://127.0.0.1:8001/analyze", {
      text: text,
      source: source,
    });

    const resultData = pythonResponse.data;

    // Save this result to MongoDB.
    const savedAnalysis = new Analysis({
      articleText: text,
      source: source || "unknown",
      truthDnaScore: resultData.truth_dna.truth_dna_score,
      fullResult: resultData,
    });

    await savedAnalysis.save();

    res.json(resultData);
  } catch (error) {
    console.log("Error:", error.message);
    res.status(500).json({ error: "Something went wrong analyzing the article." });
  }
});

app.listen(PORT, () => {
  console.log(`Backend server running on http://127.0.0.1:${PORT}`);
});