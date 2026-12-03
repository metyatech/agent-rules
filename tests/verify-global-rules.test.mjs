import assert from 'node:assert/strict';
import { mkdtemp, readFile, rm, stat } from 'node:fs/promises';
import { spawnSync } from 'node:child_process';
import os from 'node:os';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const repoRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');

test('profile JSON maps mixed Node and Python projects to their machine-readable domains', async () => {
  const { profiles } = JSON.parse(await readFile(path.join(repoRoot, 'agent-profiles.json'), 'utf8'));
  assert.deepEqual(profiles['node-python']?.domains, ['node', 'python']);
});

test('canonical ruleset selects the local source, profile and generated outputs', async () => {
  const ruleset = JSON.parse(await readFile(path.join(repoRoot, 'agent-ruleset.json'), 'utf8'));
  assert.deepEqual(ruleset, {
    sources: ['.'],
    profile: 'agent-rules',
    claude: {
      enabled: true,
      output: 'CLAUDE.md',
    },
    output: 'AGENTS.md',
  });
});

test('effective global rules fit the hard budget without modifying the repository', async () => {
  const gitStatus = () => {
    const result = spawnSync('git', ['-C', repoRoot, 'status', '--porcelain'], { encoding: 'utf8' });
    assert.equal(result.status, 0, result.stderr);
    return result.stdout;
  };
  const generated = () => Promise.all(['AGENTS.md', 'CLAUDE.md'].map((file) =>
    readFile(path.join(repoRoot, file))));
  const before = gitStatus();
  const generatedBefore = await generated();
  const traceRoot = await mkdtemp(path.join(os.tmpdir(), 'agent-rules-budget-'));
  try {
    const tracePath = path.join(traceRoot, 'git-trace.log');
    const result = spawnSync('compose-agentsmd', ['check-budget', '--root', repoRoot, '--json'], {
      encoding: 'utf8',
      maxBuffer: 10 * 1024 * 1024,
      shell: process.platform === 'win32',
      env: { ...process.env, GIT_TRACE: tracePath },
    });
    assert.equal(result.status, 0, result.stderr || result.stdout);
    const { budget } = JSON.parse(result.stdout);
    assert.equal(budget.totalBudget, 8000);
    assert.ok(Number.isInteger(budget.totalTokens) && budget.totalTokens > 0);
    assert.equal(budget.totalTokens, Math.max(budget.actualTokens, budget.canonicalTokens));
    assert.ok(budget.totalTokens <= 8000);
    assert.equal(budget.totalExceeded, false);
    await assert.rejects(stat(tracePath), { code: 'ENOENT' });
    assert.deepEqual(await generated(), generatedBefore);
    assert.equal(gitStatus(), before);
  } finally {
    await rm(traceRoot, { recursive: true, force: true });
  }
});
