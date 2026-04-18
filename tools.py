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
        "description": "Runs a SELECT query on the opportunities table and returns results.",
        "parameters": {
            "type": "object",
            "properties": {
                "sql": {"type": "string", "description": "A safe SELECT SQL query"}
            },
            "required": ["sql"]
        }
    }
}