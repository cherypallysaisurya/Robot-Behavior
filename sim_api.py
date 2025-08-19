# sim_api.py
from flask import Flask, request, jsonify
import threading
import tkinter as tk
from tkinter import messagebox
from robot_behavior.minimal_api import create_robot_program

app = Flask(__name__)

# Create the simulation world
grid_width, grid_height = 5, 5
start_x, start_y = 0, 1
program = create_robot_program(grid_width, grid_height, start_x, start_y)

# Track walls dynamically (start with default walls)
current_walls = set()
current_walls.add((2, 0))
current_walls.add((3, 1))

# Add default walls
program.add_wall(2, 0)
program.add_wall(3, 1)

# Store original position for reset
original_position = (start_x, start_y)
movement_lock = threading.Lock()

def handle_collision(collision_type="wall"):
    """Handle wall collision or boundary with single pop-up and reset"""
    with movement_lock:
        # Show single error dialog with appropriate message
        root = tk.Tk()
        root.withdraw()  # Hide the root window
        
        if collision_type == "boundary":
            message = "Robot hit the grid boundary!\n\nRobot will return to starting position."
        else:
            message = "Robot hit a wall!\n\nRobot will return to starting position."
            
        messagebox.showerror("Robot Error", message)
        root.destroy()
        
        # Reset robot to original position
        program.robot.set_position(original_position[0], original_position[1])
        program.update_display()

def run_flask():
    app.run(host='0.0.0.0', port=5000, threaded=True)

@app.route('/execute', methods=['POST'])
def execute():
    data = request.get_json()
    command = data.get('command')
    if command not in ["MOVE_RIGHT", "MOVE_LEFT", "MOVE_UP", "MOVE_DOWN"]:
        return jsonify({"status": "error", "message": "Invalid command"}), 400
    
    # Convert API commands to robot_behavior commands
    direction_map = {
        "MOVE_RIGHT": "right",
        "MOVE_LEFT": "left", 
        "MOVE_UP": "up",
        "MOVE_DOWN": "down"
    }
    
    # Check if movement is possible before attempting
    try:
        # Get current position
        current_pos = program.robot.get_position()
        
        # Calculate new position
        dx, dy = 0, 0
        if command == "MOVE_RIGHT": dx = 1
        elif command == "MOVE_LEFT": dx = -1
        elif command == "MOVE_UP": dy = -1
        elif command == "MOVE_DOWN": dy = 1
        
        new_x, new_y = current_pos.x + dx, current_pos.y + dy
        
        # Check boundaries and walls using dynamic wall tracking
        boundary_hit = (new_x < 0 or new_x >= grid_width or new_y < 0 or new_y >= grid_height)
        wall_hit = (new_x, new_y) in current_walls
        
        if boundary_hit or wall_hit:
            # Determine collision type
            collision_type = "boundary" if boundary_hit else "wall"
            # Movement blocked - handle collision
            threading.Thread(target=handle_collision, args=(collision_type,), daemon=True).start()
            
            # Return appropriate message
            if boundary_hit:
                return jsonify({"status": "error", "message": "Robot hit grid boundary"})
            else:
                return jsonify({"status": "error", "message": "Robot hit a wall"})
        
        # Move robot using the real package's method
        threading.Thread(target=program.move_with_delay, args=(direction_map[command],), daemon=True).start()
        return jsonify({"status": "ok", "command": command})
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/add-wall', methods=['POST'])
def add_wall():
    """Add a wall at specified position"""
    try:
        data = request.get_json()
        x = data.get('x')
        y = data.get('y')
        
        # Validate input
        if not isinstance(x, int) or not isinstance(y, int):
            return jsonify({"status": "error", "message": "x and y must be integers"}), 400
        
        if not (0 <= x < grid_width and 0 <= y < grid_height):
            return jsonify({"status": "error", "message": f"Position must be within grid (0-{grid_width-1}, 0-{grid_height-1})"}), 400
        
        # Don't allow wall on robot starting position
        if (x, y) == original_position:
            return jsonify({"status": "error", "message": "Cannot place wall on robot starting position"}), 400
        
        with movement_lock:
            # Add wall to simulation
            program.add_wall(x, y)
            # Track wall in our set
            current_walls.add((x, y))
            program.update_display()
        
        return jsonify({"status": "ok", "message": f"Wall added at ({x}, {y})"})
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/clear-walls', methods=['POST'])
def clear_walls():
    """Clear all walls from simulation"""
    try:
        with movement_lock:
            # Recreate simulation without walls
            global program, current_walls
            current_pos = program.robot.get_position()
            program = create_robot_program(grid_width, grid_height, current_pos.x, current_pos.y)
            current_walls.clear()
            program.update_display()
        
        return jsonify({"status": "ok", "message": "All walls cleared"})
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/reset', methods=['POST'])
def reset_robot():
    """Reset robot to starting position"""
    try:
        with movement_lock:
            program.robot.set_position(original_position[0], original_position[1])
            program.update_display()
        
        return jsonify({"status": "ok", "message": "Robot reset to starting position"})
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    # Start Flask in a background thread so GUI can run in main thread
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    
    print("Starting robot behavior simulation...")
    print(f"Grid size: {grid_width}x{grid_height}")
    print(f"Start position: {start_x}, {start_y}")
    print(f"Default walls at: {list(current_walls)}")
    print(f"Flask API running on http://localhost:5000")
    
    # Run GUI in main thread using the real package's start method
    program.start()
