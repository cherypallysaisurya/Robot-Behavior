import requests
import time

ROBOT_URL = "http://localhost:3000/robot/command"

def move_robot(direction):
    
    try:
        response = requests.post(ROBOT_URL, json={"command": direction})
        result = response.json()
        
        if result["status"] == "ok":
            print(f"✅ {direction} - Success!")
            return True
        else:
            print(f"❌ {direction} - Blocked: {result.get('message', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"🔌 Connection error: {e}")
        return False

def add_wall(x, y):
    """Add a wall at position (x, y) - just like program.add_wall(x, y)"""
    try:
        response = requests.post("http://localhost:3000/robot/add-wall", json={"x": x, "y": y})
        result = response.json()
        
        if result["status"] == "ok":
            print(f"🧱 Wall added at ({x}, {y})")
            return True
        else:
            print(f"❌ Failed to add wall: {result.get('message', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"🔌 Connection error: {e}")
        return False

def clear_walls():
    """Remove all walls from the simulation"""
    try:
        response = requests.post("http://localhost:3000/robot/clear-walls")
        result = response.json()
        
        if result["status"] == "ok":
            print("🧹 All walls cleared!")
            return True
        else:
            print(f"❌ Failed to clear walls: {result.get('message', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"🔌 Connection error: {e}")
        return False

def reset_robot():
    """Reset robot to starting position (0, 1)"""
    try:
        response = requests.post("http://localhost:3000/robot/reset")
        result = response.json()
        
        if result["status"] == "ok":
            print("🔄 Robot reset to starting position!")
            return True
        else:
            print(f"❌ Failed to reset robot: {result.get('message', 'Unknown error')}")
            return False
            
    except Exception as e:
        print(f"🔌 Connection error: {e}")
        return False

# Example: Custom Robot Programming with Walls
print("🤖 Custom Robot Programming with Wall Building")
print("=" * 50)

# Step 1: Clear default walls and create custom maze
print("🧹 Clearing default walls...")
clear_walls()

print("🧱 Building custom maze...")
add_wall(1, 1)  # Add wall at (1,1) - just like program.add_wall(1, 1)!
add_wall(1, 2)  # Add wall at (1,2)
add_wall(3, 2)  # Add wall at (3,2)
add_wall(3, 3)  # Add wall at (3,3)

print("\n🎮 Testing robot movement in custom maze:")

# Step 2: Test robot movement
move_robot("MOVE_RIGHT")
time.sleep(1)

move_robot("MOVE_UP")
time.sleep(1)

move_robot("MOVE_UP")  # This should hit our custom wall
time.sleep(1)

move_robot("MOVE_RIGHT")
time.sleep(1)

move_robot("MOVE_DOWN")
time.sleep(1)

print("\n🎯 Try creating your own maze!")
print("Available commands:")
print("  - move_robot('MOVE_RIGHT')")
print("  - move_robot('MOVE_LEFT')") 
print("  - move_robot('MOVE_UP')")
print("  - move_robot('MOVE_DOWN')")
print("  - add_wall(x, y)        # Add wall at position (x,y)")
print("  - clear_walls()         # Remove all walls")
print("  - reset_robot()         # Reset robot to start position")




