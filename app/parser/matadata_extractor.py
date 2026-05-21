def extract_metadata(parsed_data):
    return {
        "function_count": len(parsed_data["functions"]),
        "class_count": len(parsed_data["classes"]),
        "import_count": len(parsed_data["imports"])
    }