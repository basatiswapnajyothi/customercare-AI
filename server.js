
require("dotenv").config();

const express = require("express");
const cors = require("cors");
const { GoogleGenAI } = require("@google/genai");

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());

const ai = new GoogleGenAI({
    apiKey: process.env.GEMINI_API_KEY
});

// Test backend
app.get("/", (req, res) => {
    res.send("ConsumerCare AI Backend is Running!");
});

// AI Chat API
app.post("/chat", async (req, res) => {
    try {
        const { question, language } = req.body;

        if (!question) {
            return res.status(400).json({
                error: "Please enter a question."
            });
        }

        const prompt = `
You are ConsumerCare AI, a helpful consumer rights assistant for India.

Answer consumer questions in simple language.
Explain consumer rights, refunds, returns, defective products,
complaint procedures and consumer protection.

Use the following response language: ${language || "English"}.

Do not invent laws or guarantee legal outcomes.
Give practical guidance and recommend official sources when appropriate.

User Question: ${question}
`;

        const response = await ai.models.generateContent({
            model: "gemini-2.5-flash",
            contents: prompt
        });

        res.json({
            answer: response.text
        });

    } catch (error) {
        console.error("Gemini Error:", error.message);

        res.status(500).json({
            error: "AI response failed. Please try again."
        });
    }
});

app.listen(PORT, () => {
    console.log(`ConsumerCare AI running at http://localhost:${PORT}`);
});
