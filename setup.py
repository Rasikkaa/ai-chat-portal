#!/usr/bin/env python3
"""
Setup script for AI Chat Portal
Automates the initial setup process
"""

import os
import subprocess
import sys

def run_command(command, cwd=None):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, shell=True, cwd=cwd, check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running command: {command}")
        print(f"Error: {e}")
        return False

def setup_backend():
    """Setup Django backend"""
    print("Setting up backend...")
    
    backend_dir = "backend"
    
    # Create virtual environment
    if not run_command("python -m venv venv", cwd=backend_dir):
        return False
    
    # Install requirements
    pip_cmd = "venv\\Scripts\\pip" if os.name == 'nt' else "venv/bin/pip"
    if not run_command(f"{pip_cmd} install -r requirements.txt", cwd=backend_dir):
        return False
    
    # Run migrations
    python_cmd = "venv\\Scripts\\python" if os.name == 'nt' else "venv/bin/python"
    if not run_command(f"{python_cmd} manage.py makemigrations", cwd=backend_dir):
        return False
    
    if not run_command(f"{python_cmd} manage.py migrate", cwd=backend_dir):
        return False
    
    print("Backend setup complete!")
    return True

def setup_frontend():
    """Setup React frontend"""
    print("Setting up frontend...")
    
    frontend_dir = "frontend"
    
    # Install npm dependencies
    if not run_command("npm install", cwd=frontend_dir):
        return False
    
    print("Frontend setup complete!")
    return True

def main():
    """Main setup function"""
    print("AI Chat Portal Setup")
    print("===================")
    
    # Check if we're in the right directory
    if not os.path.exists("backend") or not os.path.exists("frontend"):
        print("Error: Please run this script from the project root directory")
        sys.exit(1)
    
    # Setup backend
    if not setup_backend():
        print("Backend setup failed!")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("Frontend setup failed!")
        sys.exit(1)
    
    print("\n✅ Setup complete!")
    print("\nNext steps:")
    print("1. Configure your .env file in the backend directory")
    print("2. Set up PostgreSQL database")
    print("3. Run: cd backend && python manage.py runserver")
    print("4. In another terminal: cd frontend && npm start")

if __name__ == "__main__":
    main()