from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import json
import logging
import asyncio
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/")
async def get_dashboard():
    """返回仪表板页面"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>ChaosMesh-Sentinel Dashboard</title>
        <script src="https://cdn.jsdelivr.net/npm/cytoscape@3.26.0/dist/cytoscape.min.js"></script>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            #cy { width: 100%; height: 600px; border: 1px solid #ccc; }
            .status { margin: 10px 0; padding: 10px; border-radius: 5px; }
            .healthy { background-color: #d4edda; color: #155724; }
            .unhealthy { background-color: #f8d7da; color: #721c24; }
        </style>
    </head>
    <body>
        <h1>ChaosMesh-Sentinel Dashboard</h1>
        <div id="status" class="status healthy">System Status: Healthy</div>
        <div id="cy"></div>
        <script>
            var cy = cytoscape({
                container: document.getElementById('cy'),
                elements: [
                    { data: { id: 'probe-1', label: 'Probe 1' } },
                    { data: { id: 'engine', label: 'Engine' } },
                    { data: { source: 'probe-1', target: 'engine' } }
                ],
                style: [
                    {
                        selector: 'node',
                        style: {
                            'background-color': '#666',
                            'label': 'data(label)',
                            'color': '#fff'
                        }
                    },
                    {
                        selector: 'edge',
                        style: {
                            'width': 2,
                            'line-color': '#ccc'
                        }
                    }
                ],
                layout: {
                    name: 'circle'
                }
            });
            
            // WebSocket 连接
            var ws = new WebSocket('ws://localhost:8000/ws');
            ws.onmessage = function(event) {
                var data = JSON.parse(event.data);
                if (data.type === 'topology_update') {
                    cy.add(data.elements);
                    cy.layout({ name: 'circle' });
                }
            };
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket 端点"""
    await websocket.accept()
    logger.info("WebSocket connection established")
    
    try:
        while True:
            # 发送拓扑更新
            update = {
                "type": "topology_update",
                "elements": [
                    {"data": {"id": f"node-{time.time()}", "label": f"Node {time.time()}"}}
                ]
            }
            await websocket.send_json(update)
            await asyncio.sleep(1)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
    finally:
        await websocket.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
