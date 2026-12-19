import json
import os
import sys
from dotenv import load_dotenv
import typer

app = typer.Typer(help="Validate .env files against a JSON schema.")

def load_schema(schema_path: str) -> dict:
    with open(schema_path, 'r') as f:
        return json.load(f)

def validate_type(value: str, expected_type: str) -> bool:
    if expected_type == "int":
        try:
            int(value)
            return True
        except ValueError:
            return False
    elif expected_type == "bool":
        return value.lower() in ["true", "false", "1", "0"]
    elif expected_type == "str":
        return True
    return True # Default to true for unknown types

@app.command()
def check(env_file: str = typer.Option(".env", help="Path to .env file"),
          schema_file: str = typer.Option("schema.json", help="Path to schema.json file")):
    
    if not os.path.exists(env_file):
        typer.echo(f"❌ Error: {env_file} not found.", err=True)
        raise typer.Exit(code=1)
        
    if not os.path.exists(schema_file):
        typer.echo(f"❌ Error: {schema_file} not found.", err=True)
        raise typer.Exit(code=1)

    load_dotenv(env_file)
    schema = load_schema(schema_file)
    
    errors = []
    
    for key, expected_type in schema.items():
        value = os.getenv(key)
        if value is None:
            errors.append(f"Missing required variable: {key}")
        elif not validate_type(value, expected_type):
            errors.append(f"Invalid type for {key}: expected {expected_type}, got '{value}'")
            
    if errors:
        typer.echo("❌ Validation Failed:")
        for err in errors:
            typer.echo(f"  - {err}")
        raise typer.Exit(code=1)
    else:
        typer.echo("✅ All environment variables are valid!")

if __name__ == "__main__":
    app()
