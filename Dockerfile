FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose the port that the ADK server will run on
EXPOSE 8000

# Set the command to run the ADK server
CMD ["adk", "serve", "app", "--enable_web_interface"]
