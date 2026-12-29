// node --test working-space/tools/timer/test_worker.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { beforeEach, test } from "node:test";
import { tick } from "./worker.js";

const env = { REPO: "o/r", WORKFLOW: "w.yml", GITHUB_TOKEN: "t", DRY_RUN: "0" };
const at = (minute) => Date.parse(`2027-01-04T17:${minute}:00Z`);
let runs, status, dispatches, queries;

beforeEach(() => {
  runs = []; status = 200; dispatches = []; queries = [];
  globalThis.fetch = async (url, init) => {
    if (status !== 200) return new Response("bad key", { status });
    if (url.endsWith("/dispatches")) {
      dispatches.push(JSON.parse(init.body));
      return new Response(null, { status: 204 });
    }
    queries.push(new URL(url).searchParams);
    return Response.json({ workflow_runs: runs });
  };
});

test("starts a real run when there is none", async () => {
  assert.equal(await tick(env, at(17)), "started");
  assert.deepEqual(dispatches, [{ ref: "main", inputs: { dry_run: "false" } }]);
  assert.equal(queries[0].get("created"), ">=2027-01-04T17:00:00Z");
});

test("does not start a second run", async () => {
  runs = [{ html_url: "u" }];
  assert.equal(await tick(env, at(32)), "already-running");
  assert.equal(dispatches.length, 0);
});

test("tries again when the first call left no run", async () => {
  assert.equal(await tick(env, at(32)), "started");
});

test("trial mode asks for a trial run", async () => {
  await tick({ ...env, DRY_RUN: "1" }, at(17));
  assert.equal(dispatches[0].inputs.dry_run, "true");
});

test("the last tick still tries when there is no run", async () => {
  assert.equal(await tick(env, at(47)), "started");
});

test("a bad key fails with its status and never leaks", async () => {
  status = 401;
  await assert.rejects(tick(env, at(17)), (e) => /401/.test(e.message) && !e.message.includes("Bearer"));
});

test("the schedule names Monday, and stays in one hour", () => {
  const cron = readFileSync(new URL("./wrangler.jsonc", import.meta.url), "utf8").match(/"crons": \["([^"]+)"/)[1];
  assert.equal(cron, "17,32,47 17 * * MON");
});
