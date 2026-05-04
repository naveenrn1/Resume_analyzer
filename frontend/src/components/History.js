import React, { useEffect, useState} from "react";
import axios from "axios";

function History(){
    const [history,setHistory]=useState([]);
    useEffect(() =>{
        axios.get("http://127.0.0.1:8000/history/",{withCredentials : true})
        .then(res => setHistory(res.data))
        .catch(err => console.log(err));
    }, []);

    return(
        <div style={{padding:"20px"}}>
            <h2>My Resume History</h2>

            {history.map((item, index)=>(
                <div key={index} style={{
                    border:"1px solid #ccc",
                    margin:"10px",
                    padding:"10px"
                }}>

                    <p><b>score:</b>{item.score}</p>
                    <p><b>skills:</b>{item.skills}</p>
                    <p><b>jobs:</b>{item.jobs}</p>
                </div>
            ))}
        </div>
    )
}

export default History;