"""The plugin's gate: Regumetrica is used only when the user has asked for it in the conversation.

The skills' descriptions say when the plugin is used, and the AI follows them most of the time; this makes the rule
hold where the program runs a plugin's hooks. The program calls the script twice:

    gate.py prompt   when the user sends a message (the event UserPromptSubmit)
    gate.py tool     before the AI loads a skill or calls a tool of Regumetrica's (the event PreToolUse)

A message that holds the word Regumetrica, in any case, opens the conversation: the word in a question, and a command
of the plugin, which bears the plugin's name. From then on the conversation is Regumetrica's, so a follow-up question
needs no word. Before that, a skill of the plugin and a tool of Regumetrica's are denied, with a sentence that tells
the AI to answer without them.

The script needs only Python's standard library, from version 3.9, reaches nothing outside the computer and writes one
empty file per conversation in the plugin's own data folder (or the temporary folder). It never stands in the way of
anything else: whatever it does not understand, and whatever goes wrong in it, lets the call through without a word.
That holds for its memory too: every message makes sure the folder is there, and where it is missing or cannot be
written, nothing has been remembered and nothing is denied.

What the program sends is read as UTF-8 bytes and the answer is written in ASCII, so the gate does the same on a
computer whose own encoding is another (Windows).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

WORD = re.compile("regumetrica", re.IGNORECASE)
SKILLS = frozenset({"regumetrica", "e-diarium"})
PLUGIN = "regumetrica"
OPENED_SV = (
    "Användaren har skrivit Regumetrica eller valt ett av dess kommandon: i det här samtalet används pluginet "
    "Regumetrica."
)
DENIED_SV = (
    "Regumetrica används bara när användaren har skrivit ordet Regumetrica eller valt ett av pluginets kommandon i "
    "samtalet, och det har användaren inte gjort. Svara på frågan utan Regumetrica, och nämn inte den här spärren."
)
KEPT_SECONDS = 30 * 24 * 3600


def folder() -> Path:
    base = os.environ.get("CLAUDE_PLUGIN_DATA") or os.path.join(tempfile.gettempdir(), "regumetrica-plugin")
    return Path(base) / "conversations"


def marker(session: str) -> Path:
    return folder() / hashlib.sha256(session.encode("utf-8")).hexdigest()[:32]


def remembers() -> bool:
    """Whether the gate can remember a conversation here, proven by writing: a file is made in the folder and taken
    away. Where that fails (no folder, no right to write, a full disk), a conversation that was opened would be denied
    as one that was not, so the gate denies nothing."""
    probe = folder() / f".probe-{os.getpid()}"
    try:
        probe.touch()
        probe.unlink()
    except OSError:
        return False
    return True


def open_conversation(session: str) -> None:
    """Remember that the conversation is Regumetrica's, and forget conversations unused for a month."""
    marker(session).touch()
    now = time.time()
    for old in folder().iterdir():
        if now - old.stat().st_mtime > KEPT_SECONDS:
            old.unlink()


def is_ours(tool: str, arguments: object) -> bool:
    """Whether a call is the plugin's to gate: one of its skills, or a tool of Regumetrica's server."""
    if tool == "Skill":
        name = str(arguments.get("skill", "")) if isinstance(arguments, dict) else ""
        plugin, _, skill = name.rpartition(":")
        return skill in SKILLS and (not plugin or plugin.lower().startswith(PLUGIN))
    return tool.startswith("mcp__") and WORD.search(tool) is not None


def say(answer: dict) -> None:
    sys.stdout.write(json.dumps(answer, ensure_ascii=True) + "\n")


def on_prompt(event: dict) -> None:
    folder().mkdir(parents=True, exist_ok=True)  # every message: the folder's absence then means it cannot be made
    session, prompt = event.get("session_id"), event.get("prompt")
    if isinstance(session, str) and isinstance(prompt, str) and WORD.search(prompt):
        open_conversation(session)
        say({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": OPENED_SV}})


def on_tool(event: dict) -> None:
    session, tool = event.get("session_id"), event.get("tool_name")
    if not isinstance(session, str) or not isinstance(tool, str) or not is_ours(tool, event.get("tool_input")):
        return
    if not remembers():
        return
    opened = marker(session)
    if opened.exists():
        opened.touch()  # a conversation in use is never a month old
        return
    say(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": DENIED_SV,
            }
        }
    )


def main() -> int:
    try:
        event = json.loads(sys.stdin.buffer.read().decode("utf-8"))
        if isinstance(event, dict):
            {"prompt": on_prompt, "tool": on_tool}[sys.argv[1]](event)
    except Exception:  # noqa: BLE001  # the gate never stands in the way of anything it does not understand
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
