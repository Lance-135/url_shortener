import { useState } from "react";
import "../css/dashboard.css";
import LineChart from "../components/linechart";
import toast from "react-hot-toast";

function AnalyticsDashboard() {
    const [urlData, setUrlData] = useState([])
    const [clickData, setClickData] = useState([])
    const [clickedUrlId, setClickedUrlId] = useState("")

    const fetchShortUrls = async () => {
        const response = await fetch('http://localhost:8000/data/all', {
            method: 'GET',  
            headers: {
                'Content-Type': 'application/json'
            }
        })
        const data = await response.json()
        console.log(data)
        setUrlData(data)
    }

    const fetchClickData = async (shortUrlId) => {
        const response = await fetch(`http://localhost:8000/data/${shortUrlId}`, {
            method: 'GET',  
            headers: {
                'Content-Type': 'application/json'
            }
        })
        const data = await response.json()
        if (response.status === 200) {
            setClickData(data.data)
	    setClickedUrlId(shortUrlId)
        }
        else {
            toast.error("Failed to fetch click data.")
        }
    }

   
    return (
        <div className="dashboard-container">
            <h1>Analytics Dashboard</h1>
            <p>Here you can view analytics for your shortened URLs.</p>
            <button onClick={fetchShortUrls}>View Short Urls</button>
            <div className="url-list-container">
            {urlData.length > 0 && <h2>Shortened URLs:</h2>}
            <ul>
                {urlData.map((url, index) => (
                <li key={index} onClick={() => fetchClickData(url.id)}>{url.actual_url +" >> " + url.alias_url}</li> 
                ))}
            </ul>
            </div>
            {clickData.length > 0 && <div>
                <h2>Click Analytics:</h2>
                <button onClick = {()=>fetchClickData(clickedUrlId)}>Refresh</button>
                <LineChart data={clickData}/>
            </div>}
        </div>
    );
}

export default AnalyticsDashboard;
