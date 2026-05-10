# AI Agent Ecosystem: Multi-Model Handoffs & Practical Implementations

This repository showcases the implementation of sophisticated **Agentic AI** systems using the **OpenAI Agents SDK**. While the core logic follows the industry-standard SDK, this project specifically leverages **Groq** and **OpenRouter** as powerful, high-speed, and cost-effective alternatives to the Gemini API for building production-ready agents.

---

## 🚀 Free Alternative Strategy: Groq & OpenRouter

A key feature of this project is its flexibility in model provider integration. To overcome the limitations of single-provider free tiers, we utilize:

* **Groq**: Used for blazing-fast inference speeds, particularly with Llama-3 models, ensuring real-time responsiveness for chat and triage agents.
* **OpenRouter**: Integrated as a "meta-router" to access a wide array of free models (like `gemini-2.0-flash-exp:free`). It provides a single API interface to switch between Google, Meta, and Mistral models without multiple individual subscriptions.
* **Cost Efficiency**: By pointing our `AsyncOpenAI` client to OpenRouter's `base_url` (`https://openrouter.ai/api/v1`), we maintain the same professional agent code while utilizing free-tier credits and models.

---

## 📚 Detailed Learning Journey: AI Practical Work

The development of this project followed a structured curriculum designed to move from basic SDK setup to complex multi-agent handoff systems.

### 1. Foundation: Environment & Basic Agents

* 
**Modern Tooling**: We utilized **UV** for fast, reliable Python package management and virtual environment creation.


* 
**The First Agent**: Learned to initialize the `OpenAIChatCompletionsModel` and create a "Translator" agent that processes English to Urdu. This established the "Model -> Config -> Agent -> Runner" workflow.



### 2. UI Integration: Building Chatbots with Chainlit

* 
**Web Interfaces**: Moved beyond the terminal to build a web-based AI Assistant using **Chainlit**.


* 
**Lifecycle Management**: Gained expertise in using decorators like `@cl.on_message` and `@cl.on_chat_start` to manage user sessions.


* 
**Stateful vs. Stateless**: Developed a **Stateful Conversation** system where the agent remembers past interactions (e.g., user name or context) by managing chat history in the user session.



### 3. Advanced Agentic Capabilities: Tool Calling

* 
**Extending Knowledge**: Learned that LLMs are limited by their training cutoff data. We solved this using **Tool Calling (Function Calling)**.


* 
**Local Context Management**: Implemented `UserInfo` dataclasses to pass sensitive or dynamic data (like user IDs or names) directly into agent tools using `RunContextWrapper`.


* 
**Real-time Interaction**: Created custom tools like `fetch_user_age` that allow the agent to perform actions outside its own model parameters.



### 4. Professional Logic: Multi-Agent Handoff Systems

* 
**Specialization**: The pinnacle of the project is the **Triage System**. Instead of one large agent, we created specialized agents for **Billing** and **Refunds**.


* 
**Seamless Transfer**: Using the `handoff` function, we enabled a "Triage Agent" to intelligently route user queries to the correct specialist.


* 
**Custom Overrides**: Implemented `tool_name_override` and `tool_description_override` to give the triage agent clear guidance on when to transfer a task (e.g., identifying a "late delivery" vs. a "damaged item").



---

## 🛠️ Quick Setup (OpenRouter Example)

To run these agents using the OpenRouter free tier, configure your `connection.py` as follows:

```python
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
import os

external_client = AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Leverage the Auto-Router or a specific free model
model = OpenAIChatCompletionsModel(
    model="openrouter/auto", 
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

```

---

*This project serves as a comprehensive guide for developers looking to build scalable, agentic systems without being locked into a single expensive provider.*
