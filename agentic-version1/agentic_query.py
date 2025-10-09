#!/usr/bin/env python3
"""
Simple agentic AI system for answering questions about board game rules.
Demonstrates the core agentic pattern: AI agent uses tools to accomplish tasks.
"""

import sys
import json
import openai
from pathlib import Path
import tools


def load_system_prompt() -> str:
    """Load system prompt from file."""
    with open("system_prompt.txt", "r") as f:
        return f.read().strip()


def query(question: str) -> str:
    """The core agentic loop: AI agent uses tools to answer questions."""
    client = openai.OpenAI()
    system_prompt = load_system_prompt()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    # Keep calling the AI until it stops using tools
    iteration = 0
    while True:
        iteration += 1

        # Ask the AI what to do next
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools.get_tool_definitions(),
            tool_choice="auto"
        )

        message = response.choices[0].message
        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": message.tool_calls
        })

        # If AI didn't call any tools, we have the final answer
        if not message.tool_calls:
            return message.content

        # Execute the tool the AI requested (expect only one)
        assert len(message.tool_calls) == 1, \
            f"Expected 1 tool call, got {len(message.tool_calls)}"
        tool_call = message.tool_calls[0]

        function_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        print(f"\n🔧 AI is using tool (iteration {iteration}): "
              f"{function_name}({arguments})")

        # Execute the tool and add result to conversation
        result = tools.execute_tool_call(tool_call)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
        })
        print("-" * 40)


def main():
    """Simple command line interface."""
    # Ensure we're running from the correct directory
    assert Path("../data").exists(), "Please run the script from the agentic-version1 subdirectory"
    
    if len(sys.argv) < 2:
        print("Usage: python agentic_query.py "
              "'your question about game rules'")
        return

    question = " ".join(sys.argv[1:])

    print(f"Question: {question}")
    print("=" * 50)

    answer = query(question)
    print(f"\nFinal Answer:\n{answer}")


if __name__ == "__main__":
    main()