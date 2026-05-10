
import os
import asyncio
from typing import cast
import chainlit as cl
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider
from agents.run import RunConfig

GEMINI_API_KEY = "AIzaSyCXeXG_gszk3m29yAV_wQT8-5YLDCDdZIY"

@cl.on_chat_start
async def start():
    """Called once when a new chat session begins."""

    # Set up the Gemini-compatible OpenAI client
    external_client = AsyncOpenAI(
        api_key=GEMINI_API_KEY,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    # Define the model
    model_instance = OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",
        openai_client=external_client
    )

    # Define the model provider
    provider_instance = OpenAIProvider(openai_client=external_client)

    # Build the run config
    config = RunConfig(
        model=model_instance,
        model_provider=provider_instance,
        tracing_disabled=True
    )

    # Create the AI agent
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant.",
        model=model_instance
    )

    # Store agent, config, and empty history in the session
    cl.user_session.set("agent", agent)
    cl.user_session.set("config", config)
    cl.user_session.set("chat_history", [])

    await cl.Message(content="👋 Welcome! I am your AI Assistant. How can I help you today?").send()


@cl.on_message
async def main(message: cl.Message):
    """Called every time the user sends a message."""

    # Show a thinking indicator
    msg = cl.Message(content="Thinking...")
    await msg.send()

    # Retrieve stored agent, config, and history
    agent  = cast(Agent,     cl.user_session.get("agent"))
    config = cast(RunConfig, cl.user_session.get("config"))
    history = cl.user_session.get("chat_history") or []

    # Append the new user message to history
    history.append({"role": "user", "content": message.content})

    try:
        # Run the agent with the full conversation history
        result = await Runner.run(
            starting_agent=agent,
            input=history,
            run_config=config
        )
        response_content = result.final_output

        # Update the message and save updated history
        msg.content = response_content
        await msg.update()
        cl.user_session.set("chat_history", result.to_input_list())

    except Exception as e:
        msg.content = f"❌ Error: {str(e)}"
        await msg.update()
