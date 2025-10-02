from mcp.server.fastmcp import FastMCP
from typing import Dict, Any

# Initialize the FastMCP app
app = FastMCP("Medical")

# Sample drug database
drug_db = {
    "aspirin": {
        "chemical_name": "acetylsalicylic acid",
        "molecular_formula": "C9H8O4",
        "indication": "pain relief, anti-inflammatory",
        "mechanism": "COX inhibitor",
        "clinical_trials": ["NCT123456", "NCT789012"]
    },
    "ibuprofen": {
        "chemical_name": "isobutylphenylpropionic acid",
        "molecular_formula": "C13H18O2",
        "indication": "pain relief, fever reduction",
        "mechanism": "COX-1 and COX-2 inhibitor",
        "clinical_trials": ["NCT345678", "NCT901234"]
    },
    "metformin": {
        "chemical_name": "N,N-dimethylimidodicarbonimidic diamide",
        "molecular_formula": "C4H11N5",
        "indication": "diabetes type 2",
        "mechanism": "AMPK activator, glucose production inhibitor",
        "clinical_trials": ["NCT567890", "NCT234567"]
    }
}

@app.tool()
def drug_discovery_data(drug_name: str) -> dict:
    """Fetch drug discovery related information for a given drug name."""
    drug_name_lower = drug_name.lower()
    
    if drug_name_lower in drug_db:
        return {
            "status": "success",
            "drug_name": drug_name,
            "data": drug_db[drug_name_lower]
        }
    else:
        return {
            "status": "not_found",
            "drug_name": drug_name,
            "message": f"No data found for drug: {drug_name}",
            "available_drugs": list(drug_db.keys())
        }

@app.tool()
def search_drugs_by_indication(indication: str) -> dict:
    """Search for drugs by their medical indication."""
    matching_drugs = []
    indication_lower = indication.lower()
    
    for drug_name, drug_info in drug_db.items():
        if indication_lower in drug_info.get("indication", "").lower():
            matching_drugs.append({
                "name": drug_name,
                "indication": drug_info["indication"],
                "mechanism": drug_info["mechanism"]
            })
    
    return {
        "status": "success",
        "indication": indication,
        "matching_drugs": matching_drugs,
        "count": len(matching_drugs)
    }

@app.resource("file://drug-discovery-db")
def drug_discovery_resource() -> dict:
    """Resource containing structured drug discovery data."""
    return {
        "description": "Drug discovery database containing chemical and clinical information",
        "total_drugs": len(drug_db),
        "available_drugs": list(drug_db.keys()),
        "data": drug_db
    }

@app.prompt("drug-info")
def drug_info_prompt(drug_name: str) -> str:
    """Prompt template for querying drug discovery data."""
    return f"""You are querying the Drug Discovery MCP server.
The user is asking about the drug: {drug_name}.

Available tools:
- drug_discovery_data: Get detailed information about a specific drug
- search_drugs_by_indication: Find drugs by medical condition

Please provide comprehensive information about {drug_name} including:
- Chemical properties
- Medical uses
- Mechanism of action
- Clinical trial information if available"""

def main():
    """Main entry point for the MCP server."""
    # Use stdio transport for MCP protocol communication
    app.run(transport='stdio')

if __name__ == "__main__":
    main()
