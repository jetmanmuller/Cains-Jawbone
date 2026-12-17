#!/usr/bin/env python3
"""Offline regression tests for CJ-011's existing workflow validation contract.

Run from any directory with Python 3; no third-party dependencies or network.
All mutated files live in TemporaryDirectory fixtures, not the real repository.
This tests structural workflow checks, not puzzle evidence or live dispatch.
"""
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
VALIDATOR = Path(__file__).with_name(
    'CJ-011__arena-merge-repair-20261215__validate-workflow.py')
spec = importlib.util.spec_from_file_location('workflow_validator', VALIDATOR)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


def table(header, rows):
    return ('| ' + ' | '.join(header) + ' |\n'
            + '| ' + ' | '.join(['---'] * len(header)) + ' |\n'
            + '\n'.join('| ' + ' | '.join(r) + ' |' for r in rows) + '\n')


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cj-066-bull-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'solving/history').mkdir(parents=True)
        self.q = self.root / 'solving/WORK_QUEUE.md'
        self.h = self.root / 'solving/HISTORY.md'
        for name in ('README.md', 'solving/README.md', 'solving/DISPATCHED.md',
                     'solving/history/run.md', 'solving/evidence file.md'):
            (self.root / name).write_text('# Fixture\n', encoding='utf-8')
        self.qrows = [
            ['1', 'CJ-001', 'Fixture', 'Artifact', '—',
             'DONE [log](history/run.md)'],
            ['2', 'CJ-002', 'Fixture', 'Artifact', 'CJ-001', 'OPEN'],
        ]
        self.hrows = [
            ['20261217', 'fixture', 'CJ-001', 'local',
             '[log](history/run.md)', 'Complete'],
        ]
        self.write_tables()

    def write_tables(self):
        self.q.write_text(table(validator.QUEUE_HEADER, self.qrows), encoding='utf-8')
        self.h.write_text(table(validator.HISTORY_HEADER, self.hrows), encoding='utf-8')

    def errors(self):
        return validator.validate(self.root)[0]

    def assert_error(self, phrase):
        errors = self.errors()
        self.assertTrue(any(phrase in e for e in errors), (phrase, errors))

    def test_valid_fixture_counts(self):
        self.assertEqual(validator.validate(self.root), ([], 2, 1))

    def test_queue_failures(self):
        cases = [
            (0, 0, '0', 'invalid priority'),
            (1, 0, '1', 'duplicate priority'),
            (1, 1, 'CJ-001', 'duplicate task'),
            (1, 1, 'not-a-task', 'invalid task ID'),
            (1, 4, 'CJ-999', 'unknown dependency'),
            (1, 4, 'CJ-002', 'cannot depend on itself'),
            (1, 5, 'MAYBE', 'invalid status'),
            (0, 5, 'DONE', 'DONE task needs a PR/finding link'),
            (0, 5, 'CLAIMED', 'non-DONE dependency'),
        ]
        original = [r[:] for r in self.qrows]
        for row, col, value, message in cases:
            with self.subTest(message=message):
                self.qrows = [r[:] for r in original]
                self.qrows[row][col] = value
                self.write_tables()
                self.assert_error(message)

    def test_out_of_order_priority(self):
        self.qrows[0][0], self.qrows[1][0] = '3', '2'
        self.write_tables()
        self.assert_error('priority is out of order')

    def test_table_structure(self):
        original = self.q.read_text()
        cases = [
            (original.replace('Priority', 'Wrong', 1), 'missing table header'),
            (original.replace('| --- |', '| xxx |', 1), 'missing table separator'),
            (original + '| bad |\n', 'malformed table row'),
            (original.replace('| 2 |', '\n| 2 |'), 'outside the contiguous table'),
            (table(validator.QUEUE_HEADER, []), 'no table rows'),
        ]
        for content, message in cases:
            with self.subTest(message=message):
                self.q.write_text(content)
                self.assert_error(message)

    def test_conflict_markers_in_both_indexes(self):
        for path in (self.q, self.h):
            original = path.read_text()
            for marker in ('<<<<<<< HEAD', '=======', '>>>>>>> branch'):
                with self.subTest(path=path.name, marker=marker):
                    path.write_text(original + marker + '\n')
                    self.assert_error('unresolved conflict marker')
            path.write_text(original)

    def test_history_failures(self):
        original = [r[:] for r in self.hrows]
        cases = [(0, '17-12-2026', 'date must use yyyymmdd'),
                 (1, '', 'agent and task must be present'),
                 (2, '', 'agent and task must be present')]
        for col, value, message in cases:
            with self.subTest(message=message, col=col):
                self.hrows = [r[:] for r in original]
                self.hrows[0][col] = value
                self.write_tables()
                self.assert_error(message)

    def test_duplicate_history_row(self):
        self.hrows.append(self.hrows[0][:])
        self.write_tables()
        self.assert_error('duplicate history row')
        self.assert_error('duplicate session-log reference')

    def test_duplicate_log_with_changed_outcome(self):
        self.hrows.append(self.hrows[0][:])
        self.hrows[1][-1] = 'Different summary is still same log'
        self.write_tables()
        self.assert_error('duplicate session-log reference')
        self.assertFalse(any('duplicate history row' in e for e in self.errors()))

    def test_different_runs_for_same_agent_task_allowed(self):
        (self.root / 'solving/history/second.md').write_text('# Second run\n')
        self.hrows.append(self.hrows[0][:])
        self.hrows[1][4] = '[log](history/second.md)'
        self.write_tables()
        self.assertEqual(self.errors(), [])

    def test_local_links_scanned_in_all_document_types(self):
        names = ['README.md', 'solving/README.md', 'solving/DISPATCHED.md',
                 'solving/WORK_QUEUE.md', 'solving/HISTORY.md',
                 'solving/history/run.md']
        for name in names:
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_text()
                path.write_text(original + '[missing](does-not-exist.md)\n')
                self.assert_error('broken local link: does-not-exist.md')
                path.write_text(original)

    def test_link_forms_and_escaped_pipe(self):
        self.qrows[1][2] = r'Literal \| pipe'
        self.qrows[1][3] = '[file](evidence%20file.md#anchor)'
        self.qrows[1][5] = '**OPEN** — fixture'
        self.write_tables()
        with self.q.open('a') as f:
            f.write('[web](https://example.invalid/not-fetched) [anchor](#only)\n')
        self.assertEqual(self.errors(), [])
        self.assertEqual(validator.row_cells(r'| left\|right | value |'),
                         ('left|right', 'value'))

    def test_cli_exit_codes(self):
        scripts = self.root / 'solving/scripts'
        scripts.mkdir()
        entry = scripts / VALIDATOR.name
        shutil.copyfile(VALIDATOR, entry)
        good = subprocess.run([sys.executable, str(entry)], capture_output=True, text=True)
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertIn('2 unique queue tasks, 1 history rows', good.stdout)
        self.qrows[1][5] = 'INVALID'
        self.write_tables()
        bad = subprocess.run([sys.executable, str(entry)], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn('invalid status', bad.stderr)
        self.assertEqual(bad.stdout, '')


if __name__ == '__main__':
    unittest.main(verbosity=2)
