// src/App.js
import { useEffect, useState } from "react";

function App(){
  const [logs, setLogs] = useState([]);
  const [leads, setLeads] = useState([]);

  useEffect(()=>{ fetchLogs(); }, []);

  async function fetchLogs(){
    const r = await fetch("http://localhost:5000/api/logs");
    const data = await r.json();
    setLogs(data.reverse().slice(0,50));
  }

  async function fetchLeads(){
    const r = await fetch("http://localhost:5000/api/get_leads");
    const data = await r.json();
    setLeads(data.leads || []);
    fetchLogs();
  }

  async function postToSlack(lead){
    await fetch("http://localhost:5000/api/send_to_slack", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(lead)
    });
    fetchLogs();
    alert(`Sent ${lead.Full_Name} to Slack`);
  }

  return (
    <div style={{padding:20}}>
      <h1>Agent Demo — Slack ↔ CRM (Zoho)</h1>

      <div style={{marginBottom:20}}>
        <button onClick={fetchLeads}>Fetch Leads (trigger Slack→CRM test)</button>
      </div>

      <h2>Leads</h2>
      <ul>
        {leads.map(l => (
          <li key={l.id}>
            {l.Full_Name} — {l.Email} {" "}
            <button onClick={()=>postToSlack(l)}>Send to Slack</button>
          </li>
        ))}
      </ul>

      <h2>Recent Logs (latest first)</h2>
      <div style={{maxHeight:300, overflow:'auto', border:'1px solid #ddd', padding:10}}>
        {logs.map((log,i)=>(
          <div key={i} style={{marginBottom:8}}>
            <small>{log.ts}</small>
            <div><strong>{log.source}</strong> — {log.event} — {JSON.stringify(log.details)}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;
