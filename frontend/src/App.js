import React from "react";
import Upload from "./components/Upload";
import History from "./components/History";

function App(){
  return(
    <div style={{backgroundColor:"#f5f5f5",
      padding:"20px",
      borderRadius:"10px",
      marginTop:"20px"
    }}>
      <h1>Resume Aanalyers</h1>
      <Upload/>
      <History/>
    </div>
  );
}

export default App;