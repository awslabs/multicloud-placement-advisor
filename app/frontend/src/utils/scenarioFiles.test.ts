/* Tests that every committed scenario file under tests/scenarios opens through the scenario adapters. */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { describe, expect, it } from 'vitest';
import { scenarioFromWire, scenarioToInternal } from './adapters';

/**
 * The adapters accept one scenario format, so a committed scenario that does not match it fails
 * here rather than on a user's upload.
 */
const SCENARIOS = resolve(__dirname, '../../../../tests/scenarios');

const jsonFiles = (dir: string): string[] => readdirSync(dir).flatMap((name) => {
  const path = join(dir, name);
  if (statSync(path).isDirectory()) return jsonFiles(path);
  return path.endsWith('.json') ? [path] : [];
});

describe('committed scenario files', () => {
  const files = jsonFiles(SCENARIOS);

  it('finds the scenarios', () => {
    expect(files.length).toBeGreaterThan(0);
  });

  it.each(files.map((file) => [file.slice(SCENARIOS.length + 1), file]))('%s opens', (_name, file) => {
    const scenario = scenarioFromWire(JSON.parse(readFileSync(file, 'utf8')));
    expect(scenarioToInternal(scenario).answers).toBeDefined();
  });
});
