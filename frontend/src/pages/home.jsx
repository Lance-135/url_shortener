import {useState, useEffect} from 'react';
import "../css/home.css"; 
import toast from 'react-hot-toast';

function Home(){
    const [longUrl, setUrl] = useState("")   
    const [shortUrl, setShortUrl] = useState("")
    const [time, setTimer] = useState(0)

    useEffect(() => {
        if (time <= 0) return;
    
        const interval = setInterval(() => {
          setTimer((prev) => prev - 1);
        }, 1000);
        return () => clearInterval(interval);
      }, [time]);

    const handle_shorten = async (e) => {
        e.preventDefault()
        try{
        const response = await fetch('http://localhost:8000/shorten', { 
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ "url": longUrl })
        })
        const data = await response.json()
        if (response.ok) {
            setShortUrl(data.short_url)
        } else if (response.status === 429) {
            setTimer(data.detail.wait_time)
            toast.error("Too many requests. Please try again later.")
        } else if (response.status ===422){
		toast.error("Invalid long url")
	}
	else {
            toast.error("Failed to shorten the URL. Please try again.")
        }
    }
        catch (error) {
            toast.error("An error occurred while shortening the URL.")
        }
    }
    return(
        <div className='Home-container'>
            <h1>Welcome to the URL Shortener</h1>
            <input type="text" value = {longUrl} placeholder='Enter long url' onChange={(e) => setUrl(e.target.value)}/>
            <button onClick={handle_shorten}>Shorten</button>
            {shortUrl && <p>Short URL: {shortUrl}</p>}
            {time > 0 && <h1>Wait time: {time} seconds </h1>}
        </div>
    )
}


export default Home
