"""Check that a failing browser test really leaves a screenshot and a trace behind."""
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

SAMPLE = '''
def test_fails(page):
    page.set_content('<h1>Sample page</h1>')
    assert page.locator('h1').inner_text() == 'Something else'

def test_passes(page):
    page.set_content('<h1>Sample page</h1>')
'''


@pytest.mark.ui
def test_failing_test_saves_screenshot_and_trace(tmp_path):
    shutil.copy(Path(__file__).with_name('conftest.py'), tmp_path)
    (tmp_path / 'test_sample.py').write_text(SAMPLE)

    result = subprocess.run([sys.executable, '-m', 'pytest', '--rootdir', str(tmp_path), str(tmp_path)],
                            cwd=tmp_path, capture_output=True, text=True, timeout=120)

    assert '1 failed, 1 passed' in result.stdout, result.stdout + result.stderr
    evidence = tmp_path / 'test-results' / 'test_fails'
    assert (evidence / 'screenshot.png').read_bytes().startswith(b'\x89PNG')
    assert zipfile.is_zipfile(evidence / 'trace.zip')
    assert not (tmp_path / 'test-results' / 'test_passes').exists()
