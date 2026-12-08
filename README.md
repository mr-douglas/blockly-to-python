# Blockly to Python

Twenty short secondary-school lessons, starting with Blockly comparisons and
ending with a Python application that can use a local model. The published site
is [Blockly to Python](https://mr-douglas.github.io/blockly-to-python/).

## Use the course

Open the contents and choose a lesson. Follow the prediction, edit the starter
in Python, then use **Run code** to try it and **Check my code** to check it.
For an exercise with starting values, **Run code** uses the values shown above
the editor. When the task defines a function, **Run code** calls it with the first
example input. **Check my code** runs the available normal, boundary and invalid cases
and reports differences. The examples run in a browser worker with Skulpt.
CodeMirror provides indentation and highlighting. The lesson does not send
student code to a server.

The early lessons reuse Blockly images from the companion GDScript course.
Later tasks introduce Python libraries, input validation, model prompts and
handling model replies. The final lessons link to a downloadable Python
example that uses recorded responses by default and can call a model through
Ollama on the user's own computer with `--live`.

Reference answers are kept out of the student interface. The checker runs in
the browser, so someone inspecting the site's JavaScript can find them. Use
the checks for formative practice.

## Run and edit locally

Run `python -m http.server 8000` from the repository root and open
<http://localhost:8000/>. For live AI, follow the local model steps on the course
contents page. Browser exercises require no AI installation.

Before the functions lesson, students write ordinary scripts. A test can supply
starting assignments as the optional third element of a case in `tools/lessons.py`.

Edit `tools/lessons.py` and run `python tools/build.py` to regenerate the contents,
individual lesson pages and exercise tests. Commit the generated files with the
source. Run `node tools/test-runner.cjs` and `python tools/test-course.py` to verify
the exercises, links and offline project example. These checks also run in GitHub
Actions before Pages publication.

The course layout and early comparison images come from
[Blockly to GDScript](https://github.com/mr-douglas/blockly-to-gdscript).
The bundled versions of CodeMirror (5.65.18) and Skulpt (1.2.0) have their
licences next to them in `assets/vendor`.
