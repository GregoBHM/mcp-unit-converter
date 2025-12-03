Unit Converter MCP Server

This is a custom Model Context Protocol (MCP) server built with Python. It provides AI agents (like Claude Desktop or Cursor) with precise tools to convert units of measurement, avoiding hallucinations in mathematical calculations.

🛠 Features

The server exposes the following tools:

Temperature: celsius_to_fahrenheit, fahrenheit_to_celsius

Length: meters_to_feet, feet_to_meters

Weight: kg_to_pounds, pounds_to_kg

🚀 Installation

Clone the repository:

git clone <YOUR_GITHUB_URL_HERE>
cd <YOUR_REPO_FOLDER>


Set up the environment:

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt


💻 Usage

Option 1: Test Locally

Use the MCP Inspector to test the tools without an AI client:

mcp dev converter.py


Option 2: Connect to Cursor/Windsurf

Add this to your mcp.json configuration file:

{
  "mcpServers": {
    "unit_converter": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": ["/absolute/path/to/converter.py"]
    }
  }
}


(Replace /absolute/path/to/... with the real path on your computer).