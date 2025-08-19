# Robot Behavior Multi-API System

A complete multi-layer system that allows students to control a robot simulation through HTTP APIs, with the flexibility to switch between simulation and real robot hardware.

## System Architecture

```
Student Code (Python) → Node.js Server (Port 3000) → Python API (Port 5000) → Robot Behavior Simulator
```

## Components

### 1. Python Simulation API (`sim_api.py`)
- **Port**: 5000
- **Framework**: Flask
- **Purpose**: Interfaces with the `robot-behavior-simulator` package
- **Features**:
  - 5x5 grid simulation with visual GUI
  - Wall obstacles at (2,0) and (3,1)
  - Real-time robot movement with triangle robot and red trail lines
  - Thread-safe command processing

### 2. Node.js Middleman Server (`server.js`)
- **Port**: 3000
- **Framework**: Express
- **Purpose**: Provides abstraction layer for switching between simulation and real robot
- **Features**:
  - Command forwarding between student code and Python API
  - Mode switching endpoint (`/robot/mode`)
  - Error handling and response formatting

### 3. Student Client Code (`student_code.py`)
- **Purpose**: Example client for students to send robot commands
- **Features**:
  - Simple HTTP requests to Node.js server
  - Command examples: MOVE_RIGHT, MOVE_LEFT, MOVE_UP, MOVE_DOWN

## Dependencies

### Python
- `flask` - Web framework for API
- `requests` - HTTP client for student code
- `robot-behavior-simulator==1.0.0` - Professional robot simulation package (from TestPyPI)
- `Pillow` - Image processing (required by robot-behavior-simulator)

### Node.js
- `express` - Web framework
- `axios` - HTTP client
- `body-parser` - JSON request parsing

## Installation & Setup

### 1. Install Python Dependencies
```bash
pip install flask requests Pillow
# Try version 1.0.1 first, fall back to 1.0.0 if not available
pip install --index-url https://test.pypi.org/simple/ robot-behavior-simulator==1.0.1 || pip install --index-url https://test.pypi.org/simple/ robot-behavior-simulator==1.0.0
```

### 2. Install Node.js Dependencies
```bash
npm install
```

## Running the System

### 1. Start Python Simulation API
```bash
python sim_api.py
```
This will:
- Open a visual simulation window with 5x5 grid
- Start Flask API on port 5000
- Display robot as triangle with movement trails

### 2. Start Node.js Server
```bash
node server.js
```
This will start the middleman server on port 3000.

### 3. Run Student Code
```bash
python student_code.py
```
This will send test commands and display responses.

## API Endpoints

### Node.js Server (Port 3000)

#### POST `/robot/command`
Send robot movement commands.

**Request:**
```json
{
  "command": "MOVE_RIGHT"  // or MOVE_LEFT, MOVE_UP, MOVE_DOWN
}
```

**Response:**
```json
{
  "status": "ok",
  "command": "MOVE_RIGHT"
}
```

#### POST `/robot/mode`
Switch between simulation and real robot mode.

**Request:**
```json
{
  "mode": "sim"  // or "real"
}
```

**Response:**
```json
{
  "status": "ok",
  "mode": "sim"
}
```

### Python API (Port 5000)

#### POST `/execute`
Direct robot command execution (used internally by Node.js server).

**Request:**
```json
{
  "command": "MOVE_RIGHT"
}
```

## Features

### Visual Simulation
- **Grid**: 5x5 cells with gray grid lines
- **Robot**: Triangle arrow showing direction
- **Walls**: Black rectangles at specified positions
- **Movement Trail**: Red lines showing robot path
- **Real-time Updates**: Smooth animation with position feedback

### Extensibility
- **Real Robot Integration**: Ready to switch to real hardware API
- **Command Extension**: Easy to add new robot commands
- **Error Handling**: Comprehensive error responses and logging

## Example Student Usage

```python
import time
import requests

SERVER_URL = "http://localhost:3000/robot/command"

def send_command(cmd):
    res = requests.post(SERVER_URL, json={"command": cmd})
    print(res.json())

# Navigate robot
send_command("MOVE_RIGHT")
time.sleep(1)
send_command("MOVE_UP")
time.sleep(1)
send_command("MOVE_LEFT")
```

## Switching to Real Robot

When real robot API becomes available:

1. Update `REAL_API_URL` in `server.js`
2. Use the mode switching endpoint:
   ```bash
   curl -X POST http://localhost:3000/robot/mode -H "Content-Type: application/json" -d '{"mode": "real"}'
   ```

## Troubleshooting

- **Port conflicts**: Ensure ports 3000 and 5000 are available
- **Import errors**: Verify all Python packages are installed correctly
- **GUI issues**: Ensure tkinter is available (should be included with Python)
- **Connection errors**: Start components in order: Python API first, then Node.js server

## Project Structure

```
Robot-behaviour-2/
├── sim_api.py          # Python Flask API
├── server.js           # Node.js Express server
├── student_code.py     # Example student client
├── package.json        # Node.js dependencies
├── package-lock.json   # Node.js lock file
├── node_modules/       # Node.js packages
└── README.md           # This file
```
