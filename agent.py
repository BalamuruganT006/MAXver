"""
This script defines a voice AI assistant using the LiveKit agents framework.

The assistant uses Google's Gemini 2.0 Flash model for language processing
and Puck for voice. It also includes noise cancellation for clearer audio.
"""
from dotenv import load_dotenv

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    google,
    noise_cancellation,
)

load_dotenv(".env.local")


class Assistant(Agent):
    """
    Represents the voice AI assistant agent.

    This agent is initialized with instructions to be a helpful voice AI assistant.
    """

    def __init__(self) -> None:
        super().__init__(instructions="You are a helpful voice AI assistant.")


async def entrypoint(ctx: agents.JobContext):
    """
    Initializes and runs the voice AI assistant session.

    This function sets up the agent session with the specified LLM, voice,
    and noise cancellation, and then starts the session. It also generates
    an initial greeting to the user.
    """
    # Configure the agent session with the desired LLM, voice, and other options
    session = AgentSession(
        llm=google.beta.realtime.RealtimeModel(
            model="gemini-2.0-flash-exp",  # The language model to use
            voice="Puck",  # The voice for the assistant
            temperature=0.8,  # The creativity of the responses
            instructions="You are a helpful assistant",  # The initial instructions for the assistant
        ),
    )

    # Start the agent session and connect to the room
    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            # For telephony applications, use `BVCTelephony` instead for best results
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    # Generate the initial greeting
    await session.generate_reply(
        instructions="Greet the user and offer your assistance."
    )


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))