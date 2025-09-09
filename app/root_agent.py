
import os
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from app.agent import add_agent
from app.tools.add import calculate_sum

# --- Example Agent using a model based on environment variables ---

# Get configuration from environment variables with fallbacks
api_base_url = os.getenv("MODEL_API_BASE", "http://10.96.184.114:8001/vllm/v1")
model_name = os.getenv("MODEL_NAME", "hosted_vllm/hosted_vllm/Qwen3-235B-A22B-GPTQ-Int4")
api_key = os.getenv("MODEL_API_KEY", "abc123")

# Define the root_agent that ADK will look for
root_agent = LlmAgent(
    model=LiteLlm(
        model=model_name,
        api_base=api_base_url,
        api_key=api_key
    ),
    name="vllm_agent",
    instruction="/no_think You are a helpful assistant. Based on the user's request and conversation history, use the appropriate agent to handle the task:\n1. For addition calculations, use the add_agent\n2. For translations between English and Chinese (especially for regulatory and business content), use the trans_agent",
    sub_agents=[add_agent.agent],
)