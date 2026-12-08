const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");

const root = path.join(__dirname, "..", "assets");
const context = vm.createContext({ console, setTimeout, clearTimeout });
for (const name of ["vendor/skulpt.min.js", "vendor/skulpt-stdlib.js", "runner.js", "checks.js"]) {
  vm.runInContext(fs.readFileSync(path.join(root, name), "utf8"), context, { filename: name });
}

vm.runInContext(`
(async () => {
  const results = [];
  for (const [id, exercise] of Object.entries(COURSE_CHECKS)) {
    const correct = await checkPython(exercise.solution, exercise);
    if (!correct.every(test => test.passed)) throw Error("Reference failed: " + id);
    const wrong = await checkPython("print('wrong answer')", exercise);
    if (!wrong.every(test => !test.passed)) throw Error("Wrong code passed: " + id);
    results.push(...correct);
  }
  const selection = await checkPython(
    'if score < 0:\\n    print("invalid")\\nelif score >= 80:\\n    print("accept")\\nelse:\\n    print("review")',
    COURSE_CHECKS.selection
  );
  if (selection.map(test => test.actual).join(",") !== "accept,accept,review,invalid") {
    throw Error("Starting values did not reach the student's script");
  }
  const fixtureError = await runPython("print(missing)", null, "score = 3");
  if (!fixtureError.error?.endsWith("on line 1")) throw Error("Fixture changes the reported student line");
  const syntax = await runPython("print(");
  if (!syntax.error) throw Error("Syntax error not reported");
  const loop = await runPython("while True:\\n    pass");
  if (!loop.error) throw Error("Runaway loop did not stop");
  return results.length;
})()
`, context).then((count) => {
  assert.ok(count >= 65);
  console.log(count + " checks verified in Skulpt, including reference, wrong code, syntax and time limits.");
}).catch((error) => { console.error(error); process.exitCode = 1; });
