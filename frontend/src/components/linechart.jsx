import React from "react";
import { Line } from "react-chartjs-2";
import "chart.js/auto";

const LineChart = ({data = []}) => {
  const days = data.map(item => item.day);
  const clicks = data.map(item => item.clicks);
  const chartData = {
    labels: days,
    datasets: [
      {
        label: "Clicks Over seven days",
        data: clicks,
        borderColor: "rgb(75, 192, 192)",
        backgroundColor: "rgba(75, 192, 192, 0.2)",
      },
    ],
  };

  // Optional chart configuration
  const options = {
    scales: {
      y: {
        beginAtZero: true,
        ticks: { stepSize: 1 }
      },
    },
  };

  return <Line data={chartData} options={options} />;
};

export default LineChart;
