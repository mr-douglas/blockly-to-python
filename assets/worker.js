importScripts("vendor/skulpt.min.js", "vendor/skulpt-stdlib.js", "runner.js" + self.location.search, "checks.js" + self.location.search);

self.onmessage = async ({ data }) => {
  try {
    const exercise = data.exercise ? COURSE_CHECKS[data.exercise] : null;
    const [, expression, setup] = exercise?.cases[0] ?? [];
    const result = data.check ? await checkPython(data.source, exercise)
      : await runPython(data.source, expression, setup);
    self.postMessage({ result });
  } catch (error) {
    self.postMessage({ error: String(error) });
  }
};
