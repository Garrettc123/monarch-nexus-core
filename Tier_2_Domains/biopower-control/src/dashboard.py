import uvicorn, random
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()
class BiophotonCore:
    def __init__(self):
        self.spectrum = {"BLUE": 50, "RED": 50, "FAR_RED": 0, "IR": 0}
        self.steps = 0
    def step(self):
        self.steps += 1
        k = random.choice(list(self.spectrum.keys()))
        self.spectrum[k] = max(0, min(100, self.spectrum[k] + random.choice([-5, 5])))
        r, fr = self.spectrum["RED"], self.spectrum["FAR_RED"]
        synergy = 1.65 if (r > 40 and fr > 20 and 1.2 < (r/fr) < 2.0) else 1.0
        base = (self.spectrum["BLUE"]*0.8 + r*1.2)
        eff = max(0.5, (base * synergy)/100)
        return {"step": self.steps, "spectrum": self.spectrum, "yield": round(eff*100, 1)}
sim = BiophotonCore()
HTML = """<!DOCTYPE html><html><body><h1>MONARCH NEXUS OMEGA</h1><div id="y">0%</div><script>setInterval(async()=>{const d=await(await fetch('/api/data')).json();document.getElementById('y').innerText=d.yield+'%';},500);</script></body></html>"""
@app.get("/")
async def root(): return HTMLResponse(HTML)
@app.get("/api/data")
async def data(): return sim.step()
if __name__ == "__main__": uvicorn.run(app, host="0.0.0.0", port=8000)
