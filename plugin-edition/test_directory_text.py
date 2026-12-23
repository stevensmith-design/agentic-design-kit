"""Run with python3 plugin-edition/test_directory_text.py."""
import tempfile
import unittest
from pathlib import Path

import build


class UpdateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.page = self.root / 'skills/design-refine/references/edit/refine.md'
        self.page.parent.mkdir(parents=True)
        self.page.touch()
        self.sibling = self.page.with_name('apply.md')
        self.sibling.touch()

    def test_reject_ambiguous_references_and_unknown_blocks(self):
        for line in ('`rules.md`', 'getdesign.md', 'name@example.com', 'body.style.zoom',
                     'scan.sh', '~~~', '```js', '[bad](two words)', '[bad](./missing.md)',
                     '[offsite](https://example.org)', '[escape](../../../../../x.md)'):
            with self.subTest(line=line):
                self.assertTrue(build.update_errors(self.root, self.page, line))

    def test_local_reference(self):
        text = build.directory_markdown(self.root, self.page, 'Read `apply.md` first.')
        self.assertEqual(text, 'Read `design-refine/references/edit/apply` first.')
        self.assertFalse(build.update_errors(self.root, self.page, text))

    def test_design_values(self):
        example = '```css\n--space-1: 4px; /* icon gap */\n```'
        text = build.directory_markdown(self.root, self.page, example)
        for value in ('--space-1', '4px', 'icon gap'):
            self.assertIn(value, text)
        self.assertNotIn('```', text)

    def test_no_automatic_conversion_of_unknown_language(self):
        source = '```js\nconst width = 500\n```'
        text = build.directory_markdown(self.root, self.page, source)
        self.assertTrue(build.update_errors(self.root, self.page, text))


if __name__ == '__main__':
    unittest.main()
