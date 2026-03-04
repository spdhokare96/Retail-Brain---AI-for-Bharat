"""WebSocket endpoints — real-time streaming."""

import asyncio
import json
import random
from datetime import datetime

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/live")
async def websocket_live(websocket: WebSocket):
    """Live data stream: alerts, RL episodes, sales, anomalies."""
    await websocket.accept()
    try:
        episode = 14200
        while True:
            # Send mixed event types
            event_type = random.choice(["rl_episode", "sale", "alert", "anomaly"])

            if event_type == "rl_episode":
                episode += 1
                data = {
                    "type": "rl_episode",
                    "episode": episode,
                    "reward": round(random.gauss(0.72, 0.1), 3),
                    "epsilon": round(max(0.05, 0.3 * (0.9995 ** episode)), 4),
                    "timestamp": datetime.utcnow().isoformat(),
                }
            elif event_type == "sale":
                data = {
                    "type": "live_sale",
                    "store_id": random.randint(1, 100),
                    "amount": round(random.uniform(50, 5000), 2),
                    "category": random.choice(["Electronics", "Clothing", "Beauty", "Home", "Groceries"]),
                    "timestamp": datetime.utcnow().isoformat(),
                }
            elif event_type == "alert":
                data = {
                    "type": "alert",
                    "severity": random.choice(["low", "medium", "high"]),
                    "title": random.choice([
                        "Unusual transaction pattern detected",
                        "Inventory below safety stock",
                        "Price anomaly on competitor platform",
                    ]),
                    "timestamp": datetime.utcnow().isoformat(),
                }
            else:
                data = {
                    "type": "anomaly",
                    "store_id": random.randint(1, 100),
                    "metric": "daily_revenue",
                    "deviation": round(random.uniform(-30, -10), 1),
                    "timestamp": datetime.utcnow().isoformat(),
                }

            await websocket.send_text(json.dumps(data))
            await asyncio.sleep(random.uniform(2, 5))

    except WebSocketDisconnect:
        pass


@router.websocket("/ws/advisor")
async def websocket_advisor(websocket: WebSocket):
    """Streaming chat for AI advisor."""
    await websocket.accept()
    try:
        while True:
            message = await websocket.receive_text()
            # Echo back with a streaming-style response
            response = f"Analyzing your query: '{message}'... Based on FreshMart pipeline data, "
            response += "here are the key insights from our ML models."

            # Simulate streaming
            for chunk in response.split(" "):
                await websocket.send_text(json.dumps({
                    "type": "stream",
                    "content": chunk + " ",
                }))
                await asyncio.sleep(0.05)

            await websocket.send_text(json.dumps({
                "type": "done",
                "confidence": 0.85,
            }))

    except WebSocketDisconnect:
        pass
