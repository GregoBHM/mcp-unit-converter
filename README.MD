# 🔄 Unit Converter MCP Server

This is a custom **Model Context Protocol (MCP)** server built with Python. It provides AI agents (like Claude Desktop or Cursor) with precise tools to convert units of measurement, avoiding hallucinations in mathematical calculations.

---

## 🛠 Features

The server exposes the following tools:

| Category      | Tools                                        |
|---------------|----------------------------------------------|
| 🌡 Temperature | `celsius_to_fahrenheit`, `fahrenheit_to_celsius` |
| 📏 Length      | `meters_to_feet`, `feet_to_meters`           |
| ⚖️ Weight      | `kg_to_pounds`, `pounds_to_kg`               |

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_URL_HERE>
cd <YOUR_REPO_FOLDER>
```

### 2. Set up the environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## 💻 Usage

### Option 1: Test Locally

Use the **MCP Inspector** to test the tools without an AI client:

```bash
mcp dev converter.py
```

### Option 2: Connect to Cursor/Windsurf

Add this to your `mcp.json` configuration file:

```json
{
  "mcpServers": {
    "unit_converter": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": ["/absolute/path/to/converter.py"]
    }
  }
}
```

> ⚠️ **Note:** Replace `/absolute/path/to/...` with the real path on your computer.

---

## 📄 Code Overview

Here's the main `converter.py` implementation:

```python
from mcp.server.fastmcp import FastMCP

# Initialize the server
mcp = FastMCP("UnitConverter")

# --- Temperature Tools ---

@mcp.tool()
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

@mcp.tool()
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

# --- Length Tools ---

@mcp.tool()
def meters_to_feet(meters: float) -> float:
    """Convert Meters to Feet"""
    return meters * 3.28084

@mcp.tool()
def feet_to_meters(feet: float) -> float:
    """Convert Feet to Meters"""
    return feet / 3.28084

# --- Weight Tools ---

@mcp.tool()
def kg_to_pounds(kg: float) -> float:
    """Convert Kilograms to Pounds"""
    return kg * 2.20462

@mcp.tool()
def pounds_to_kg(pounds: float) -> float:
    """Convert Pounds to Kilograms"""
    return pounds / 2.20462

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

---

## 📦 Requirements

```txt
mcp[cli]
```

---

## 📝 License

MIT License - Feel free to use and modify!
