const mongoose = require("mongoose");

// This defines the "shape" of each saved analysis result.
// Think of it like a form template for what we're storing.
const analysisSchema = new mongoose.Schema({
  articleText: {
    type: String,
    required: true,
  },
  source: {
    type: String,
    default: "unknown",
  },
  truthDnaScore: {
    type: Number,
    required: true,
  },
  fullResult: {
    type: Object,  // stores the ENTIRE response (claims, breakdown, etc.)
    required: true,
  },
  createdAt: {
    type: Date,
    default: Date.now,  // automatically fills in today's date/time
  },
});

// This creates an actual usable "model" from the schema above -
// think of the schema as the blueprint, and this as the tool
// we'll actually use to save/find data.
const Analysis = mongoose.model("Analysis", analysisSchema);

module.exports = Analysis;