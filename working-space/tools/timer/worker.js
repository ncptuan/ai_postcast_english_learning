// Starts stage 1 on GitHub once per slot, because GitHub's own schedule did not fire.
// Each tick looks for a run started since the top of the hour and starts one only when there is none.

async function github(env, path, init = {}) {
  const res = await fetch(`https://api.github.com/repos/${env.REPO}/actions/workflows/${env.WORKFLOW}/${path}`, {
    ...init,
    headers: {
      authorization: `Bearer ${env.GITHUB_TOKEN}`,
      accept: "application/vnd.github+json",
      "user-agent": "workflow-timer",
    },
    signal: AbortSignal.timeout(30_000),
  });
  if (!res.ok) throw new Error(`GitHub trả lỗi ${res.status}: ${(await res.text()).slice(0, 200)}`);
  return res;
}

async function findRun(env, since) {
  const query = new URLSearchParams({ event: "workflow_dispatch", branch: "main", created: `>=${since}`, per_page: "1" });
  return (await (await github(env, `runs?${query}`)).json()).workflow_runs[0];
}

export async function tick(env, time) {
  const slot = new Date(time);
  slot.setUTCMinutes(0, 0, 0);
  const since = slot.toISOString().replace(".000", "");

  if (await findRun(env, since)) return "already-running";
  // dry_run is true by default in the workflow, so it is always sent.
  await github(env, "dispatches", {
    method: "POST",
    body: JSON.stringify({ ref: "main", inputs: { dry_run: env.DRY_RUN === "1" ? "true" : "false" } }),
  });
  return "started";
}

export default {
  async scheduled(controller, env) {
    console.log(await tick(env, controller.scheduledTime));
  },
};
