"use strict";

const scriptUrl = new URL(document.currentScript.src);
const workerUrl = new URL("worker.js" + scriptUrl.search, scriptUrl);

function startRunner(message) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(workerUrl);
    const finish = (callback, value) => {
      clearTimeout(timer);
      worker.terminate();
      callback(value);
    };
    const timer = setTimeout(() => finish(reject, new Error("The run stopped after taking too long. Check your loops.")), 8000);
    worker.onmessage = ({ data }) => {
      if (data.error) finish(reject, new Error(data.error));
      else finish(resolve, data.result);
    };
    worker.onerror = () => finish(reject, new Error("Couldn't start Python. Reload this lesson and try again."));
    worker.postMessage(message);
  });
}

for (const panel of document.querySelectorAll(".practice-controls")) {
  const textarea = panel.querySelector("textarea");
  const seed = textarea.value;
  const output = panel.querySelector(".output");
  const buttons = [...panel.querySelectorAll("button")];
  const editor = window.CodeMirror?.fromTextArea(textarea, {
    mode: { name: "python", version: 3 },
    lineNumbers: true, indentUnit: 4, indentWithTabs: false,
    screenReaderLabel: panel.querySelector("label").textContent,
    extraKeys: { Tab: "indentMore", "Shift-Tab": "indentLess" },
  });
  const getSource = () => editor ? editor.getValue() : textarea.value;
  const setSource = (source) => { if (editor) editor.setValue(source); else textarea.value = source; };

  panel.addEventListener("click", async (event) => {
    const button = event.target.closest("button[data-action]");
    if (!button) return;
    if (button.dataset.action === "reset") {
      setSource(seed);
      output.textContent = "Starter code restored.";
      return;
    }
    buttons.forEach((item) => { item.disabled = true; });
    output.textContent = "Running…";
    const source = getSource();
    const checkButton = panel.querySelector("[data-action=check]");
    try {
      const message = { source, exercise: checkButton?.dataset.check, check: button.dataset.action === "check" };
      const result = await startRunner(message);
      if (Array.isArray(result)) {
        const passed = result.filter((test) => test.passed).length;
        const lines = result.map((test) => {
          const input = [test.setup, test.expression].filter(Boolean).join("\n");
          const feedback = test.error || (test.passed ? "" : "Expected " + test.expected + ", got " + test.actual);
          return (test.passed ? "✓ " : "✗ ") + test.label + (input ? "\n  " + input.replaceAll("\n", "\n  ") : "") + (feedback ? "\n  " + feedback : "");
        });
        output.textContent = passed + " / " + result.length + " checks passed\n\n" + lines.join("\n");
      } else {
        const summary = result.error || (checkButton?.dataset.example ? "Returned " + result.value : "");
        output.textContent = [result.output, summary].filter(Boolean).join("\n") || "The program ran without printing anything.";
      }
    } catch (error) {
      output.textContent = error.message;
    } finally {
      buttons.forEach((item) => { item.disabled = false; });
    }
  });
}
