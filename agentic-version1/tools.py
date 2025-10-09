#!/usr/bin/env python3
"""
Game rules tools for agentic AI system.
Provides tools for listing games and viewing specific rule sections.
"""

import json
from typing import List, Dict, Any
from pathlib import Path
from pypdf import PdfReader

# Global cache for PDF content
_pdf_cache = {}
DATA_DIR = Path("../data")


def get_tool_definitions() -> List[Dict[str, Any]]:
    """Define the tools available to the OpenAI assistant."""
    return [
        {
            "type": "function",
            "function": {
                "name": "list_games",
                "description": "List all available game PDF files in the data directory",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "view_rules",
                "description": "View specific lines from a game's rule PDF. Use this to read sections of game rules.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "game_file": {
                            "type": "string",
                            "description": "The PDF filename (e.g., 'monopoly.pdf')"
                        },
                        "start_line": {
                            "type": "integer",
                            "description": "Starting line number (1-based indexing)",
                            "default": 1
                        },
                        "num_lines": {
                            "type": "integer",
                            "description": "Number of lines to retrieve",
                            "default": 50
                        }
                    },
                    "required": ["game_file"]
                }
            }
        }
    ]


def load_pdf_content(pdf_file: str) -> List[str]:
    """Load PDF content and split into lines for easy access."""
    if pdf_file in _pdf_cache:
        return _pdf_cache[pdf_file]

    pdf_path = DATA_DIR / pdf_file

    reader = PdfReader(pdf_path)
    full_text = ""

    for page in reader.pages:
        full_text += page.extract_text() + "\n"

    # Split into lines and cache (add blank line at start for 1-based indexing)
    lines = [''] + full_text.split('\n')
    _pdf_cache[pdf_file] = lines
    return lines


def list_games() -> str:
    """Tool function: List available game PDFs."""
    pdf_files = []
    for file in DATA_DIR.glob("*.pdf"):
        pdf_files.append(file.name)

    result = "Available games:\n"
    for i, game in enumerate(pdf_files, 1):
        # Remove .pdf extension and clean up name for display
        game_name = game.replace('.pdf', '').replace('_', ' ').replace('-', ' ')
        result += f"{i}. {game_name} (file: {game})\n"

    return result


def view_rules(game_file: str, start_line: int = 1, num_lines: int = 50) -> str:
    """Tool function: View specific lines from a game's rules."""
    lines = load_pdf_content(game_file)

    # Direct indexing (lines list now has 1-based indexing)
    start_idx = max(1, start_line)
    end_idx = min(len(lines), start_idx + num_lines)

    if start_idx >= len(lines):
        return f"Start line {start_line} is beyond the document (total lines: {len(lines) - 1})"

    # Get the requested lines
    selected_lines = lines[start_idx:end_idx]

    result = f"Content from {game_file} (lines {start_line}-{start_idx + len(selected_lines) - 1}):\n"
    result += f"Total document lines: {len(lines) - 1}\n\n"

    for i, line in enumerate(selected_lines, start_line):
        if line.strip():  # Only show non-empty lines
            result += f"{i:3d}: {line}\n"

    return result


def execute_tool_call(tool_call) -> str:
    """Execute a tool call and return the result."""
    function_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments)

    if function_name == "list_games":
        return list_games()
    elif function_name == "view_rules":
        return view_rules(**arguments)
    else:
        return f"Unknown function: {function_name}"