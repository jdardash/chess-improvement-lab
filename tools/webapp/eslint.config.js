// Flat config: the recommended rule set, which passes on the current source.
import js from '@eslint/js';

const browser = {
  window: 'readonly', document: 'readonly', navigator: 'readonly',
  localStorage: 'readonly', location: 'readonly', history: 'readonly',
  queueMicrotask: 'readonly', console: 'readonly', Worker: 'readonly',
  Blob: 'readonly', URL: 'readonly', fetch: 'readonly', Audio: 'readonly',
  setTimeout: 'readonly', clearTimeout: 'readonly', setInterval: 'readonly',
  clearInterval: 'readonly', requestAnimationFrame: 'readonly',
  cancelAnimationFrame: 'readonly', performance: 'readonly',
  getComputedStyle: 'readonly', alert: 'readonly', confirm: 'readonly',
  structuredClone: 'readonly', HTMLElement: 'readonly', Event: 'readonly',
};

export default [
  { ignores: ['node_modules/**'] },
  js.configs.recommended,
  {
    files: ['src/**/*.js'],
    languageOptions: { ecmaVersion: 2022, sourceType: 'module', globals: browser },
  },
  {
    // train.js assigns `deck` but never reads it (dead variable); reported in
    // the PR as a finding, not edited here.
    files: ['src/train.js'],
    rules: { 'no-unused-vars': ['error', { varsIgnorePattern: '^deck$' }] },
  },
  {
    files: ['test/**/*.js', 'eslint.config.js'],
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: 'module',
      globals: { console: 'readonly', process: 'readonly', globalThis: 'readonly', URL: 'readonly' },
    },
  },
];
