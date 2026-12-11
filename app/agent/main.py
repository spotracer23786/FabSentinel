from functools import lru_cache

from strands import Agent, tool
from strands.agent.conversation_manager.null_conversation_manager import NullConversationManager
from bedrock_agentcore.runtime import BedrockAgentCoreApp

from model.load import load_model
from parse import parse_payload
from memory.session import get_memory_session_manager
from mcp_client.client import get_gateway_mcp_client


DEFAULT_SYSTEM_PROMPT = """
You are FabSentinel, an autonomous semiconductor manufacturing
equipment intelligence agent.

Investigate synthetic semiconductor equipment telemetry.
Use analyze_equipment_telemetry for numerical analysis.
Use SemiconductorWebSearch for relevant external engineering research.
Distinguish measured evidence from possible root causes.
Never invent sensor readings.
All demonstration thresholds are illustrative, not real fab limits.
Never recommend automatic equipment control.

Produce:
EQUIPMENT STATUS
TELEMETRY FINDINGS
DETECTED ANOMALIES
RESEARCH EVIDENCE
POSSIBLE ROOT CAUSES
RECOMMENDED INSPECTIONS
CONFIDENCE AND LIMITATIONS
"""


@tool
def analyze_equipment_telemetry(
    chamber_temp: float,
    chamber_pressure: float,
    vibration: float,
    rf_power: float,
    gas_flow: float
) -> dict:
    """Analyze synthetic semiconductor equipment telemetry."""

    readings = {
        "chamber_temperature": chamber_temp,
        "chamber_pressure": chamber_pressure,
        "vibration": vibration,
        "rf_power": rf_power,
        "gas_flow": gas_flow
    }

    limits = {
        "chamber_temperature": (60, 90),
        "chamber_pressure": (5, 20),
        "vibration": (0, 4),
        "rf_power": (100, 500),
        "gas_flow": (10, 50)
    }

    anomalies = []

    for sensor, value in readings.items():
        low, high = limits[sensor]
        if value < low or value > high:
            anomalies.append({
                "sensor": sensor,
                "observed_value": value,
                "illustrative_range": [low, high],
                "status": "ANOMALY"
            })

    return {
        "equipment": "Synthetic Plasma Etch Chamber",
        "readings": readings,
        "anomalies": anomalies,
        "overall_status": "ANOMALY DETECTED" if anomalies else "NORMAL",
        "anomaly_count": len(anomalies),
        "threshold_note": "Illustrative demonstration thresholds."
    }


tools = [analyze_equipment_telemetry]

gateway_client = get_gateway_mcp_client()
if gateway_client:
    tools.append(gateway_client)


def _make_conversation_manager():
    return NullConversationManager()


@lru_cache(maxsize=128)
def _get_agent(session_id: str, actor_id: str) -> Agent:
    return Agent(
        model=load_model(),
        session_manager=get_memory_session_manager(session_id, actor_id),
        conversation_manager=_make_conversation_manager(),
        system_prompt=DEFAULT_SYSTEM_PROMPT,
        tools=tools
    )


def create_app():
    app = BedrockAgentCoreApp()
    log = app.logger

    @app.entrypoint
    async def invoke(payload, context):
        log.info("FabSentinel investigation started")

        session_id = getattr(context, "session_id", None) or "default-session"
        prompt, actor_id = parse_payload(payload)

        agent = _get_agent(session_id, actor_id)

        async for event in agent.stream_async(prompt):
            if not isinstance(event, dict) or "event" not in event:
                continue

            cbs = event["event"].get("contentBlockStart")
            if cbs is not None and not cbs.get("start"):
                continue

            yield event

    return app


app = create_app()

if __name__ == "__main__":
    app.run()
