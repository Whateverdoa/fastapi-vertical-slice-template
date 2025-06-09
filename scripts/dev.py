#!/usr/bin/env python3
"""Development utility script for the FastAPI order intake system."""

import subprocess
import sys
from pathlib import Path


def main() -> None:
    """Run the FastAPI development server."""
    try:
        # Change to the project root directory
        project_root = Path(__file__).parent.parent
        
        # Run uvicorn with development settings
        cmd = [
            "uvicorn",
            "src.main:app",
            "--host", "0.0.0.0",
            "--port", "8000",
            "--reload",
            "--reload-dir", "src",
            "--log-level", "debug",
        ]
        
        print("🚀 Starting FastAPI development server...")
        print(f"📁 Project root: {project_root}")
        print(f"⚡ Using uv for fast package management")
        print(f"🔧 Command: {' '.join(cmd)}")
        print("📡 Server will be available at: http://localhost:8000")
        print("📚 API docs will be available at: http://localhost:8000/docs")
        print("🔍 Alternative docs at: http://localhost:8000/redoc")
        print("\n" + "="*50 + "\n")
        
        subprocess.run(cmd, cwd=project_root, check=True)
        
    except KeyboardInterrupt:
        print("\n🛑 Development server stopped by user")
        sys.exit(0)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running development server: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 