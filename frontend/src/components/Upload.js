import React, { useState } from "react";
import axios from "axios";
import Dashboard from "./Dashboard";
import { Colors } from "chart.js";


function Upload(){
    const [file, setFile] = useState(null);
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [jobDesc, setJobDesc] =  useState("");

    const handleUpload = async () =>{
        const formData = new FormData();
        formData.append("file", file);
        formData.append("job_description", jobDesc)
        setLoading(true);

        try{
        const res = await axios.post(
            "http://127.0.0.1:8000/",
            formData,{
                headers: {
                    "Content-Type":"multipart/form-data"
                },
                withCredentials:true
            }
        );
        console.log("API Response", res.data)
        setResult(res.data);
        }
        catch (err){
            console.error("FULL ERROR", err);
            console.error("RESPONES", err.response);
            alert(err.response?.data?.error || "upload faild");
        }
        setLoading(false);
    };

    return(
        <div style={{display:"flex",flexDirection:"column",alignItems:"center",
            marginTop:"50px"
        }}>
            <h1>AI Resume Analyzer</h1>
            <div style={{border:"2px solid #ddd",
                padding:"30px",
                borderRadius:"10px",
                width:"700px",
                textAlign:"center",
                boxShadow:"0px 4px 10px rgba(0,0,0,0.1)"
            }}>
             <input type="file" onChange={(e) => setFile(e.target.files[0])}/>
            <br></br>
            <button onClick={handleUpload} disabled={!file || loading}>{loading? "Uploading...":"Upload"}</button>

            {loading && <p>Processing your resume...</p>}

            {result && !result.error && <Dashboard result={result}></Dashboard>
            }
            {result?.error && <p style={{Color:"red"}}>{result.error}</p>}
            </div>
            <div>
                <textarea placeholder="paste job description here... "
                value={jobDesc}
                onChange={(e) => setJobDesc(e.target.value)}
                style={{width: "100%", height:"100px", marginTop:"10px"}}></textarea>
            </div>

        </div>
    )

}

export default Upload;