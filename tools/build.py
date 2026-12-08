"""Render the static course and the browser check data."""
import json
from html import escape
from pathlib import Path

from lessons import LESSONS, TEACHING_NOTES

ROOT = Path(__file__).resolve().parents[1]


def page(title, content, prefix="", interactive=False):
    scripts = (
        f'<link rel="stylesheet" href="{prefix}assets/vendor/codemirror.css">'
        if interactive else ""
    )
    footer_scripts = (
        '<script defer src="../assets/vendor/codemirror.js"></script>'
        '<script defer src="../assets/vendor/python.js"></script>'
        '<script defer src="../assets/practice.js?v=explicit-float-1"></script>'
        if interactive else ""
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="stylesheet" href="{prefix}assets/course.css">{scripts}
</head>
<body>
<header><div class="wrap"><a href="{prefix}index.html">Blockly to Python</a></div></header>
<main class="wrap">
{content}
</main>
<footer><div class="wrap"><a href="{prefix}index.html">Course contents</a> · <a href="https://github.com/mr-douglas/blockly-to-python">Source</a></div></footer>
{footer_scripts}
</body>
</html>
"""


def editor(identifier, label, source, checks=None, example=None):
    sample = f' data-example="{escape(example, quote=True)}"' if example else ""
    check = f'<button type="button" data-action="check" data-check="{checks}"{sample}>Check my code</button>' if checks else ""
    return f"""<div class="practice-controls">
<label for="{identifier}">{escape(label)}</label>
<textarea id="{identifier}" spellcheck="false" autocapitalize="off" autocomplete="off">
{escape(source)}</textarea>
<div class="practice-actions"><button type="button" data-action="run">Run code</button>{check}<button type="button" data-action="reset">Reset code</button></div>
<p><strong>Output</strong></p>
<pre class="output" role="status" aria-live="polite">Run the code to see what it does.</pre>
</div>"""


def write(path, content):
    (ROOT / path).write_text(content, encoding="utf-8")


rows = "\n".join(
    f'<li><a href="lessons/{entry["slug"]}.html"><strong>{escape(entry["title"])}</strong></a>'
    f'<p>{escape(entry["goal"])}</p></li>' for entry in LESSONS
)
home = f"""<h1>From Blocks to Python</h1>
<p>Learn Python in {len(LESSONS)} short lessons, then build an application that uses a local AI model.</p>
<ol class="lesson-list">
{rows}
</ol>
<h2 id="python-setup">Run a program with a local model</h2>
<ol>
<li>Finish the first lessons in your browser. No installation or account is needed.</li>
<li>For the final labs, use a teacher-approved computer with Python 3.10+ and Ollama. Ask your teacher which model to use.</li>
<li><a href="downloads/club_guide.py" download>Download the Club Guide example</a>. Run <code>python club_guide.py</code> to try the recorded response.</li>
<li>With Ollama running and the model installed, run <code>python club_guide.py --live</code>. The example defaults to <code>qwen2.5-coder:7b</code>. Use <code>--model</code> to choose a different installed model.</li>
</ol>
<p>The browser lessons use sample data and recorded replies. Live requests run from the downloaded Python program on your computer.</p>"""
write("index.html", page("From Blocks to Python | Blockly to Python", home))

checks = {}
for index, entry in enumerate(LESSONS):
    slug = entry["slug"]
    num = index + 1
    previous = (f' · <a href="{LESSONS[index - 1]["slug"]}.html">Lesson {num - 1}</a>' if index else "")
    next_link = (f'<a href="{LESSONS[index + 1]["slug"]}.html">Next lesson · {escape(LESSONS[index + 1]["title"])}</a>'
                 if num < len(LESSONS) else '<a href="../index.html">Back to course contents</a>')
    example = editor("example", "Example code", entry["example"])
    comparison = f'<h2>Read the Python example</h2><section class="panel">{example}</section>'
    if entry["image"]:
        image, alt = entry["image"]
        comparison = f"""<h2>Read the same program in two forms</h2>
<div class="comparison">
<figure class="panel"><h3>Blockly</h3><img src="../assets/blocks/{image}.png" alt="{escape(alt, quote=True)}"></figure>
<section class="panel"><h3>Python</h3>{example}</section>
</div>"""

    note = f"<p>{escape(TEACHING_NOTES[slug])}</p>" if slug in TEACHING_NOTES else ""
    debugging = ""
    if entry["debug"]:
        buggy, instruction = entry["debug"]
        keys = {"blocks-to-python": 'print("Ready")\nprint(5)\n',
                "condition-controlled-loops": "remaining = 3\nwhile remaining > 0:\n    print(remaining)\n    remaining = remaining - 1\n"}
        key = slug + "-debug"
        checks[key] = {"solution": keys[slug], "cases": [("Example", None)]}
        debugging = f"""<h2>Debugging task</h2><p>{escape(instruction)}</p>
<section class="panel">{editor("debug", "Debugging code", buggy, key)}</section>"""

    local = ""
    if slug in ("local-models", "independent-project"):
        local = """<p><a href="../downloads/club_guide.py" download>Download the Club Guide Python example</a> · <a href="../index.html#python-setup">Local model setup</a></p>"""
    checks[slug] = {"solution": entry["solution"], "cases": entry["cases"]}
    sample = entry["cases"][0]
    inputs = ""
    if len(sample) == 3:
        fixture = sample[2] + (f"\n\n{sample[1]}" if sample[1] else "")
        inputs = f'<p><strong>Example input.</strong> Run code supplies this example. Check my code also tries the other cases.</p><pre class="sample-input"><code>{escape(fixture)}</code></pre>\n'

    content = f"""<nav aria-label="Lesson navigation"><a href="../index.html">Course contents</a>{previous} · Lesson {num}</nav>
<h1>{escape(entry["title"])}</h1>
<p><strong>Learning objective.</strong> {escape(entry["goal"])}</p>
{comparison}
{note}
<h2>Predict the output</h2>
<p>{escape(entry["predict"])}</p>
<details><summary>Check the prediction</summary><p>{escape(entry["reveal"])}</p></details>
<h2>Guided task</h2>
<p>{escape(entry["task"])}</p>
{inputs}<section class="panel">{editor("task", "Your Python code", entry["starter"], slug, entry["cases"][0][1])}</section>
<details><summary>Show a hint</summary><p>{escape(entry["hint"])}</p></details>
{debugging}
<h2>Apply it to your project</h2>
<p>{escape(entry["apply"])}</p>
{local}
<h2>Optional extension</h2>
<p>{escape(entry["extend"])}</p>
<h2>Reflection</h2>
<p>{escape(entry["reflect"])}</p>
<nav aria-label="Continue to the next lesson">{next_link}</nav>"""
    write(f"lessons/{slug}.html", page(f"Lesson {num} · {entry['title']}", content, "../", True))

write("assets/checks.js", "const COURSE_CHECKS = " + json.dumps(checks, ensure_ascii=True, indent=2) + ";\n")
