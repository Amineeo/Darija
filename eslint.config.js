import js from '@eslint/js';
import reactHooks from 'eslint-plugin-react-hooks';
import ts from 'typescript-eslint';

export default ts.config(
  { ignores: ['dist', 'coverage', 'sources', '.claude', 'docs'] },
  js.configs.recommended,
  ...ts.configs.strict,
  reactHooks.configs.flat.recommended,
  { files: ['**/*.{ts,tsx}'], rules: { 'no-undef': 'off' } },
);
