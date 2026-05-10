
import chainlit as cl

# @cl.on_message fires every time the user sends a message
@cl.on_message
async def main(message: cl.Message):
    # Simply echo back what the user said — no history stored
    response = f"Received: {message.content}"
    await cl.Message(content=response).send()
