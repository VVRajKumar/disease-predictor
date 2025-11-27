import React, { useState } from "react";
import axios from "axios";

function SymptomChecker() {
  const [symptoms, setSymptoms] = useState([]);
  const [symptomInput, setSymptomInput] = useState("");
  const [result, setResult] = useState("");

  const addSymptom = () => {
    const symptom = symptomInput.trim().toLowerCase();
    if (symptom && !symptoms.includes(symptom)) {
      setSymptoms([...symptoms, symptom]);
      setSymptomInput("");
    }
  };

  const handleDiagnosis = async () => {
    try {
      const response = await axios.post("http://localhost:8000/diagnose", {
        symptoms,
      });
      setResult(response.data);
    } catch (error) {
      setResult({ error: "Error fetching diagnosis." });
    }
  };

  return (
    <div className="container">
      <h1>Symptom Checker</h1>
      <div>
        <input
          type="text"
          placeholder="Enter symptom"
          value={symptomInput}
          onChange={(e) => setSymptomInput(e.target.value)}
        />
        <button onClick={addSymptom}>Add</button>
      </div>
      <ul>
        {symptoms.map((symptom, index) => (
          <li key={index}>{symptom}</li>
        ))}
      </ul>
      <button onClick={handleDiagnosis}>Diagnose</button>
      {result && (
        <div>
          <h2>Diagnosis</h2>
          <p>
            <strong>Disease:</strong> {result.disease || result.error}
          </p>
          <p>
            <strong>Cure:</strong> {result.cure}
          </p>
        </div>
      )}
    </div>
  );
}

export default SymptomChecker;
