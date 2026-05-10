
import os
from typing import cast
import chainlit as cl
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider
from agents.run import RunConfig

GROQ_API_KEY = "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"
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
GROQ_MODEL    = "llama-3.3-70b-versatile"


@cl.on_chat_start
async def start():
    """Initialise agent, model, config and history when a new chat begins."""

    # 1. Create the Groq-compatible AsyncOpenAI client
    groq_client = AsyncOpenAI(
        api_key=GROQ_API_KEY,
        base_url=GROQ_BASE_URL
    )

    # 2. Define the model instance
    model_instance = OpenAIChatCompletionsModel(
        model=GROQ_MODEL,
        openai_client=groq_client
    )

    # 3. Define the model provider
    provider_instance = OpenAIProvider(openai_client=groq_client)

    # 4. Build RunConfig
    config = RunConfig(
        model=model_instance,
        model_provider=provider_instance,
        tracing_disabled=True
    )

    # 5. Create the AI agent
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant.",
        model=model_instance
    )

    # 6. Store in session
    cl.user_session.set("agent", agent)
    cl.user_session.set("config", config)
    cl.user_session.set("chat_history", [])

    await cl.Message(
        content="⚡ Welcome! I am your AI Assistant powered by Groq + LLaMA 3. How can I help you today?"
    ).send()


@cl.on_message
async def main(message: cl.Message):
    """Process each incoming user message with full conversation context."""

    msg = cl.Message(content="Thinking...")
    await msg.send()

    agent   = cast(Agent,     cl.user_session.get("agent"))
    config  = cast(RunConfig, cl.user_session.get("config"))
    history = cl.user_session.get("chat_history") or []

    history.append({"role": "user", "content": message.content})

    try:
        result = await Runner.run(
            starting_agent=agent,
            input=history,
            run_config=config
        )
        response_content = result.final_output
        msg.content = response_content
        await msg.update()
        cl.user_session.set("chat_history", result.to_input_list())

        print(f"User: {message.content}")
        print(f"Assistant: {response_content}")

    except Exception as e:
        msg.content = f"❌ Error: {str(e)}"
        await msg.update()
        print(f"Error: {str(e)}")
