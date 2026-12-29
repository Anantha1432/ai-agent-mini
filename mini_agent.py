"""
mini_agent.py - a tiny rule-based AI agent.

This is a self-contained "mini agent" that demonstrates the classic
agent loop (perceive -> plan -> act -> observe) using a small set of
built-in tools. It runs entirely offline (Python standard library only).

Try it:

    python mini_agent.py
"""

import datetime
import sys


# --------------------------------------------------------------------------- #
# Tools
# --------------------------------------------------------------------------- #

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def echo(text):
    return text


def get_time():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def joke():
    return "Why do programmers prefer dark mode? Because light attracts bugs."


TOOLS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "echo": echo,
    "time": get_time,
    "joke": joke,
}

# Tools that need two numeric arguments.
NUMERIC_TOOLS = {"add", "subtract", "multiply", "divide"}
# Tools that need exactly one text argument.
TEXT_TOOLS = {"echo"}
# Tools that need no arguments.
NO_ARG_TOOLS = {"time", "joke"}


class UnknownCommandError(Exception):
    """Raised when a command does not match any known tool."""


def _to_number(text):
    """Parse a string as int when possible, otherwise as float."""
    try:
        return int(text)
    except ValueError:
        return float(text)


class MiniAgent:
    """A minimal agent that maps a command to one of its tools."""

    def __init__(self):
        self.memory = []

    # -- tool dispatch ----------------------------------------------------- #

    def _run_tool(self, name, args):
        if name not in TOOLS:
            raise UnknownCommandError(f"unknown tool: {name}")
        if name in NUMERIC_TOOLS:
            if len(args) != 2:
                raise ValueError(f"{name} expects 2 numeric arguments")
            a = _to_number(args[0])
            b = _to_number(args[1])
            return TOOLS[name](a, b)
        if name in TEXT_TOOLS:
            if len(args) != 1:
                raise ValueError(f"{name} expects 1 argument")
            return TOOLS[name](args[0])
        if len(args) != 0:
            raise ValueError(f"{name} expects no arguments")
        return TOOLS[name]()

    # -- agent step -------------------------------------------------------- #

    def respond(self, message):
        message = message.strip()
        if not message:
            return "Please type a command."
        parts = message.split()
        command = parts[0].lower()
        args = parts[1:]
        if command in TOOLS:
            try:
                result = self._run_tool(command, args)
            except (ValueError, ZeroDivisionError) as exc:
                return f"Error: {exc}"
            return str(result)
        if command == "help":
            return "Available tools: " + ", ".join(sorted(TOOLS))
        return message

    def run(self):
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            print(self.respond(line))
            sys.stdout.flush()


def main():
    MiniAgent().run()


if __name__ == "__main__":
    main()
