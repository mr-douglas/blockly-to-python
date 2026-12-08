#!/usr/bin/env python3
"""A tiny local AI application. Run with --live to use Ollama."""
import argparse
import json
from urllib.error import URLError
from urllib.request import Request, urlopen

CATALOGUE = {
    "art": "Art Club meets on Monday in Room 4.",
    "chess": "Chess Club meets on Tuesday in the Library.",
    "robotics": "Robotics Club meets on Thursday in Lab 2.",
}


def find_club(question):
    """Return the matching catalogue entry, or None for an unclear question."""
    words = question.lower().replace("?", "").replace(".", "").split()
    matches = [entry for name, entry in CATALOGUE.items() if name in words]
    return matches[0] if len(matches) == 1 else None


def recorded_reply(question, source):
    return source


def ollama_reply(question, source, model):
    body = json.dumps({
        "model": model,
        "stream": False,
        "messages": [
            {"role": "system", "content": "Answer in one short sentence using only the supplied catalogue entry."},
            {"role": "user", "content": json.dumps({"source": source, "question": question})},
        ],
    }).encode("utf-8")
    request = Request("http://127.0.0.1:11434/api/chat", data=body,
                      headers={"Content-Type": "application/json"}, method="POST")
    with urlopen(request, timeout=60) as response:
        return json.load(response)["message"]["content"]


def guide(question, send):
    if not question.strip():
        return "Ask a question about one club."
    source = find_club(question)
    if source is None:
        return "I couldn't find one matching club in the catalogue."
    try:
        reply = send(question, source)
    except (URLError, TimeoutError, ValueError, KeyError, TypeError):
        reply = None
    if not isinstance(reply, str) or not reply.strip():
        return "AI reply unavailable. From the catalogue: " + source
    return reply.strip() + "\nCatalogue entry: " + source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?", help="Question to ask. Omit it to type one when prompted.")
    parser.add_argument("--live", action="store_true", help="Call Ollama on this computer.")
    parser.add_argument("--model", default="qwen2.5-coder:7b", help="An Ollama model installed on this computer.")
    options = parser.parse_args()
    send = recorded_reply
    if options.live:
        def send(question, source):
            return ollama_reply(question, source, options.model)
    question = options.question if options.question is not None else input("Ask about art, chess or robotics: ")
    print(guide(question, send))


if __name__ == "__main__":
    main()
