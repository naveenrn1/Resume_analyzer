import React from "react";
import ScoreChart from "./ScoreChart";

function Dashboard({ result }) {
  const skills = result?.skills || [];
 const matched = result?.matched || [];
 const missing = result?.missing || [];
 const jobs = result?.jobs || [];
 const feedback = result?.feedback || [];
  return (
    <div style={{ marginTop: "30px", width: "500px" }}>

      {/* Score */}
      <div style={cardStyle}>
        <h3>Score</h3>
        <h1>{result?.score}%</h1>
      </div>

      {/* Role */}
      <div style={cardStyle}>
        <h3>Predicted Role</h3>
        <p>{result?.role}</p>
        <small>Confidence: {result.confidence}%</small>
      </div>

      {/* Skills */}
      <div style={cardStyle}>
        <h3>Skills Found</h3>
        {(result?.skills || []).map((s, i) => (
          <span key={i} style={tagGreen}>{s}</span>
        ))}
      </div>

      {/* Matched Skills */}
      <div style={cardStyle}>
        <h3>Matched Skills</h3>
        {(result?.matched || []).map((s, i) => (
          <span key={i} style={tagBlue}>{s}</span>
        ))}
      </div>

      {/* Missing Skills */}
      <div style={cardStyle}>
        <h3>Missing Skills</h3>
        {(result?.missing || []).map((s, i) => (
          <span key={i} style={tagRed}>{s}</span>
        ))}
      </div>

      {/* Jobs */}
      <div style={cardStyle}>
        <h3>Recommended Jobs</h3>
        <ul>
          {(result?.jobs || []).map((job, i) => (
            <li key={i}>{job}</li>
          ))}
        </ul>
      </div>

      {/* Feedback */}
      <div style={cardStyle}>
        <h3>AI Feedback</h3>
        <ul>
          {(result?.feedback || []).map((f, i) => (
            <li key={i}>{f}</li>
          ))}
        </ul>
      </div>
      <div>
        <ScoreChart score={result.score}
          matched={result.matched}
          missing={result.missing}></ScoreChart>
      </div>
      {/* ATS Score */}
      {result.ats_score && (
        <div style={cardStyle}>
          <h3>ATS Match Score</h3>
          <h1>{result.ats_score}%</h1>
        </div>
      )}

      {/* ATS Matched */}
      {result.ats_matched && (
        <div style={cardStyle}>
          <h3>JD Matched Keywords</h3>
          {result.ats_matched.map((s, i) => (
            <span key={i} style={tagGreen}>{s}</span>
          ))}
        </div>
      )}

      {/* ATS Missing */}
      {result.ats_missing && (
        <div style={cardStyle}>
          <h3>JD Missing Keywords</h3>
          {result.ats_missing.map((s, i) => (
            <span key={i} style={tagRed}>{s}</span>
          ))}
        </div>
      )}
      {/* Resume Improvement */}
      <div style={cardStyle}>
        <h3>Resume Improvement Suggestions</h3>
        <ul>
          {result.rewrite_suggestions?.map((s, i) => (
            <li key={i}>{s}</li>
          ))}
        </ul>
      </div>

      {/* Example Rewrite */}
      <div style={cardStyle}>
        <h3>Example Resume Line</h3>
        <p>{result.rewrite_example}</p>
      </div>

    </div>
  );
}

/* Styles */
const cardStyle = {
  border: "1px solid #ddd",
  padding: "15px",
  borderRadius: "10px",
  marginBottom: "15px",
  boxShadow: "0px 2px 5px rgba(0,0,0,0.1)"
};

const tagGreen = {
  background: "#d4edda",
  padding: "5px 10px",
  margin: "5px",
  display: "inline-block",
  borderRadius: "5px"
};

const tagBlue = {
  background: "#cce5ff",
  padding: "5px 10px",
  margin: "5px",
  display: "inline-block",
  borderRadius: "5px"
};

const tagRed = {
  background: "#f8d7da",
  padding: "5px 10px",
  margin: "5px",
  display: "inline-block",
  borderRadius: "5px"
};

export default Dashboard;