importScripts("vendor/skulpt.min.js", "vendor/skulpt-stdlib.js", "runner.js", "checks.js");

self.onmessage = async ({ data }) => {
  try {
    const result = data.check ? await checkPython(data.source, COURSE_CHECKS[data.check])
      : await runPython(data.source, data.example);
    self.postMessage({ result });
  } catch (error) {
    self.postMessage({ error: String(error) });
  }
};
