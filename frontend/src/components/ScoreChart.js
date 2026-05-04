import React from "react";
import { Bar } from "react-chartjs-2";
import{
    Chart as ChartJS,
    BarElement,
    CategoryScale,
    LinearScale,
    Tooltip,
    Legend,
} from "chart.js"


ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend);

function ScoreChart({ score, matched =[], missing = [] }) {
  const data = {
    labels: ["Score", "Matched Skills", "Missing Skills"],
    datasets: [
      {
        label: "Resume Analysis",
        data: [score, matched.length, missing.length],
      },
    ],
  };
  const matchedCount = (matched || []).length;

  const options = {
    responsive: true,
    plugins: {
      legend: {
        display: true,
      },
    },
  };

  return (
    <div style={{ width: "400px", margin: "20px auto" }}>
      <Bar data={data} options={options} />
      <p>Matched: {matched.length}</p>
      <p>Missing: {missing.length}</p>
    </div>
  );
}

export default ScoreChart;