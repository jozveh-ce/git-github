"""Short-lived local Git sessions for the new practice sections, no shell required."""
from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


class Studio:
    def __init__(self, root):
        self.root = root.resolve()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env.update(
            GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull,
            GIT_CEILING_DIRECTORIES=str(self.root.parent), GIT_TERMINAL_PROMPT='0',
            GIT_AUTHOR_NAME='Jozveh Student', GIT_COMMITTER_NAME='Jozveh Student',
            GIT_AUTHOR_EMAIL='student@example.org', GIT_COMMITTER_EMAIL='student@example.org',
            GIT_AUTHOR_DATE='2026-04-07T10:00:00+03:30', GIT_COMMITTER_DATE='2026-04-07T10:00:00+03:30',
            GIT_PAGER='cat', GIT_EDITOR='true', LANG='C.UTF-8', LC_ALL='C.UTF-8',
        )
        self.init('app')

    def path(self, name, repo='app'):
        target = (self.root / repo / name).resolve()
        if not target.is_relative_to(self.root):
            raise ValueError('Use the lesson directory only')
        return target

    def init(self, repo):
        self.path('.', repo).mkdir(parents=True, exist_ok=True)
        self.git('init', '-q', '-b', 'main', repo=repo)

    def git(self, *args, repo='app', answers=None, editor=None):
        env = dict(self.env)
        if editor:
            env['GIT_SEQUENCE_EDITOR'] = editor
        result = subprocess.run(
            ['git', '-c', 'color.ui=false', '-c', 'core.autocrlf=false', *args],
            cwd=self.path('.', repo), env=env, input=answers, capture_output=True,
            text=True, encoding='utf-8', errors='replace', timeout=45,
        )
        if result.returncode:
            message = result.stderr.replace(str(self.root), '<practice>')
            raise RuntimeError(message or 'git command failed')
        return result.stdout.strip()

    def blob(self, spec):
        """Return the exact committed or staged bytes, including final newlines."""
        return subprocess.check_output(
            ['git', 'cat-file', 'blob', spec],
            cwd=self.path('.'), env=self.env, timeout=45,
        )

    def write(self, name, content, repo='app'):
        target = self.path(name, repo)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8', newline='\n')

    def record(self, name, content, message, repo='app'):
        self.write(name, content, repo)
        self.git('add', '--', name, repo=repo)
        self.git('commit', '-qm', message, repo=repo)


@contextmanager
def studio():
    """Use an independent scratch directory; remove only data created in this context."""
    if not shutil.which('git'):
        raise RuntimeError('Install Git first')
    with tempfile.TemporaryDirectory(prefix='jozveh-', ignore_cleanup_errors=True) as directory:
        yield Studio(Path(directory))
