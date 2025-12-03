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