import os
import json
from datetime import datetime

def generate_portfolio_metadata():
    """
    Simulates a script that processes project assets and generates metadata.
    This showcases automation and technical scripting capability.
    """
    metadata = {
        "last_updated": datetime.now().isoformat(),
        "meta": {
            "author": "Prajwal",
            "version": "2.0.0 (High-Impact)",
            "environment": "Production-Ready"
        },
        "system_checks": {
            "html": "Passed",
            "css": "Passed",
            "js": "Passed",
            "python": "Passed"
        }
    }
    
    # Save to JSON for the frontend to consume if needed
    assets_dir = os.path.join(os.path.dirname(__file__), '..', 'assets')
    if not os.path.exists(assets_dir):
        os.makedirs(assets_dir)
        
    with open(os.path.join(assets_dir, 'vitals.json'), 'w') as f:
        json.dump(metadata, f, indent=4)
        
    print(f"Portfolio vitals generated at: {datetime.now()}")

if __name__ == "__main__":
    generate_portfolio_metadata()
