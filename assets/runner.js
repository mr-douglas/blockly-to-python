/* Use a fresh interpreter state for each run. This file also runs in Node tests. */
const RESULT_MARKER = "__COURSE_RESULT__ ";

async function runPython(source, expression, setup = "") {
  let output = "";
  Sk.configure({
    __future__: Sk.python3,
    execLimit: 1800,
    output(text) {
      if (output.length + text.length > 8000) throw new Error("Output limit reached.");
      output += text;
    },
    read(path) {
      if (Object.hasOwn(Sk.builtinFiles.files, path)) return Sk.builtinFiles.files[path];
      throw new Error("Module is unavailable in the browser: " + path);
    },
    inputfun() {
      throw new Error("Use the supplied example values. Interactive input is unavailable in this runner.");
    },
  });

  const test = expression ? "\nprint('\\n" + RESULT_MARKER + "' + repr(" + expression + "))\n" : "";
  try {
    await Sk.misceval.asyncToPromise(() => Sk.importMainWithBody("<lesson>", false, (setup ? setup + "\n" : "") + source + test, true));
    if (!expression) return { output: output.trimEnd(), value: output.trimEnd() };
    const marker = output.lastIndexOf("\n" + RESULT_MARKER);
    if (marker === -1) throw new Error("The function did not return a result.");
    return { output: output.slice(0, marker).trimEnd(), value: output.slice(marker + RESULT_MARKER.length + 1).trimEnd() };
  } catch (error) {
    const message = String(error).replace(/ on line (\d+)$/, (location, line) => {
      const studentLine = Number(line) - (setup ? setup.split("\n").length : 0);
      return studentLine > 0 ? " on line " + studentLine : location;
    });
    return { output: output.trimEnd(), error: message };
  }
}

async function checkPython(source, exercise) {
  const results = [];
  for (const [label, expression, setup] of exercise.cases) {
    const expected = await runPython(exercise.solution, expression, setup);
    if (expected.error) throw new Error("This lesson's check is unavailable.");
    const actual = await runPython(source, expression, setup);
    results.push({ label, expression, setup, expected: expected.value, actual: actual.value,
      error: actual.error, passed: !actual.error && expected.value === actual.value });
  }
  return results;
}
