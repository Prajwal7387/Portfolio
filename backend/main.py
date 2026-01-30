from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Portfolio Backend", description="Technical backend for Prajwal's personal portfolio.")

# Enable CORS for the Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the Vite URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"status": "online", "message": "System thinking in action."}

@app.get("/vitals")
async def get_vitals():
    """Returns simulated system vitals to showcase backend integration."""
    return {
        "uptime": "99.99%",
        "active_projects": 5,
        "location": "Vadodara, India",
        "current_focus": "Distributed Systems & AI"
    }

@app.get("/projects/cultiv8")
async def get_cultiv8_data():
    """Returns detailed technical metadata for the Cultiv8 project."""
    return {
        "id": "cultiv8",
        "title": "Cultiv8 - Agri-Tech Hub",
        "architecture": "MERN + Flashback Logic",
        "impact": "Democratizing supply chain for regional farmers",
        "tech_stack": ["React", "Node.js", "Express", "MongoDB", "Socket.io"]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
