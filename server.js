// server.js
const express = require('express');
const axios = require('axios');
const bodyParser = require('body-parser');

const app = express();
const PORT = 3000;


const SIM_API_URL = 'http://localhost:5000/execute';
let useSim = true;

app.use(bodyParser.json());

app.post('/robot/command', async (req, res) => {
  const { command } = req.body;
  const apiUrl = useSim ? SIM_API_URL : 'http://localhost:8080/execute';
  try {
    const response = await axios.post(apiUrl, { command });
    res.json(response.data);
  } catch (err) {
    res.status(500).json({ status: 'error', message: err.message });
  }
});

// Endpoint to switch mode (simulation/real)
app.post('/robot/mode', (req, res) => {
  const { mode } = req.body;
  if (mode === 'sim') useSim = true;
  else if (mode === 'real') useSim = false;
  else return res.status(400).json({ status: 'error', message: 'Invalid mode' });
  res.json({ status: 'ok', mode: useSim ? 'sim' : 'real' });
});

// Add wall endpoint
app.post('/robot/add-wall', async (req, res) => {
  const { x, y } = req.body;
  const apiUrl = useSim ? 'http://localhost:5000/add-wall' : 'http://localhost:8080/add-wall';
  try {
    const response = await axios.post(apiUrl, { x, y });
    res.json(response.data);
  } catch (err) {
    res.status(500).json({ status: 'error', message: err.message });
  }
});

// Clear walls endpoint
app.post('/robot/clear-walls', async (req, res) => {
  const apiUrl = useSim ? 'http://localhost:5000/clear-walls' : 'http://localhost:8080/clear-walls';
  try {
    const response = await axios.post(apiUrl);
    res.json(response.data);
  } catch (err) {
    res.status(500).json({ status: 'error', message: err.message });
  }
});

// Reset robot and walls endpoint
app.post('/robot/reset', async (req, res) => {
  const apiUrl = useSim ? 'http://localhost:5000/reset' : 'http://localhost:8080/reset';
  try {
    const response = await axios.post(apiUrl);
    res.json(response.data);
  } catch (err) {
    res.status(500).json({ status: 'error', message: err.message });
  }
});

app.listen(PORT, () => {
  console.log(`Node.js server listening on port ${PORT}`);
});
