SAVE_TO_DB_TOOL = {
    "type": "function",
    "function": {
        "name": "save_to_db",
        "description": "Saves an extracted bid opportunity to the database.",
        "parameters": {
            "type": "object",
            "properties": {
                "name":         {"type": "string",  "description": "Name of the opportunity"},
                "client":       {"type": "string",  "description": "Client or company name"},
                "deadline":     {"type": "string",  "description": "Submission deadline (YYYY-MM-DD)"},
                "value":        {"type": "number",  "description": "Estimated contract value in USD"},
                "source_email": {"type": "string",  "description": "Email address the bid came from"},
                "summary":      {"type": "string",  "description": "Short summary of the opportunity"}
            },
            "required": ["name", "summary"]
        }
    }
}

QUERY_DB_TOOL = {
    "type": "function",
    "function": {
        "name": "query_database",
        "description": "Runs a single SELECT query on the opportunities table. Call this ONCE per user request. Do not call multiple times.",
        "parameters": {
            "type": "object",
            "properties": {
                "sql": {"type": "string", "description": "A valid SELECT SQL query"}
            },
            "required": ["sql"]
        }
    }
}

CREATE_PRESENTATION_TOOL = {
    "type": "function",
    "function": {
        "name": "create_presentation",
        "description": "Generates a .pptx presentation summarizing a bid opportunity and saves it to the desktop.",
        "parameters": {
            "type": "object",
            "properties": {
                "name":         {"type": "string"},
                "client":       {"type": "string"},
                "deadline":     {"type": "string"},
                "value":        {"type": "number"},
                "summary":      {"type": "string"},
                "source_email": {"type": "string"}
            },
            "required": ["name", "summary", "value", "deadline"]
        }
    }
}