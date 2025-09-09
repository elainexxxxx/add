
import os
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

# No need for sys.path manipulation since we're structuring the project correctly
from app.tools.add import calculate_sum

# --- Example Agent using a model based on environment variables ---

# Get configuration from environment variables with fallbacks
api_base_url = os.getenv("MODEL_API_BASE", "http://10.96.184.114:8001/vllm/v1")
model_name = os.getenv("MODEL_NAME", "hosted_vllm/hosted_vllm/Qwen3-235B-A22B-GPTQ-Int4")
api_key = os.getenv("MODEL_API_KEY", "")

# Initialize the agent with LiteLlm
agent = LlmAgent(
    model=LiteLlm(
        model=model_name,
        api_base=api_base_url,
        api_key=api_key
    ),
    name="add_agent",
    instruction="You need to calculate the sum based on the user's request. Use the tool to perform addition calculations. Always respond with just the final answer, no explanations.",
    tools=[calculate_sum],
    disallow_transfer_to_parent=True
)