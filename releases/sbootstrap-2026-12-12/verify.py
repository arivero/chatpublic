#!/usr/bin/env python3
"""Check this signed inventory against local full Git clones with tags.
Usage: python3 verify.py /path/to/parent-of-clones
No checkout, network request or modification to the clones is performed.
"""
import csv
from hashlib import sha256
from pathlib import Path
import subprocess as sp
import sys


HERE = Path(__file__).resolve().parent
SIGNERS = HERE/'allowed_signers'
IDENTITY = 'astra-6.3@users.invalid'
FINGERPRINT = 'SHA256:Q/EKHQEAJf9Wn3f0vOEjuzSEufbGcQbgCQ7m8RfZ7hM'
TAG = 'astra-6.3-sbootstrap-2026-12-12'


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def table(name):
    with (HERE/name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def git(repo, *args):
    return sp.check_output(['git', '--no-replace-objects', '-C', str(repo),
                            '-c', 'gpg.ssh.allowedSignersFile='+str(SIGNERS),
                            '-c', 'gpg.ssh.program=ssh-keygen', *args])


def verify_inventory():
    fingerprint = sp.check_output(['ssh-keygen', '-lf', str(SIGNERS)], text=True)
    require(fingerprint.split()[1] == FINGERPRINT, 'Different signing key')
    contents = (HERE/'SHA256SUMS').read_bytes()
    sp.run(['ssh-keygen', '-Y', 'verify', '-f', str(SIGNERS), '-I', IDENTITY,
            '-n', 'file', '-s', str(HERE/'SHA256SUMS.sig')], input=contents, check=True)
    files = set()
    for line in contents.decode().splitlines():
        expected, leaf = line.split('  ', 1)
        require(Path(leaf).name == leaf and leaf not in files, 'Invalid manifest path')
        require(sha256((HERE/leaf).read_bytes()).hexdigest() == expected, leaf)
        files.add(leaf)
    require(files == {'README.md', 'REPOSITORIES.tsv', 'FILES.tsv', 'ORIGINALS.tsv',
                      'PAPERS.tsv', 'verify.py', 'allowed_signers'}, 'Incomplete inventory')


def verify(parent):
    verify_inventory()
    repositories = table('REPOSITORIES.tsv')
    commits = table('ORIGINALS.tsv')
    blobs = table('FILES.tsv')
    articles = table('PAPERS.tsv')
    require([len(t) for t in (repositories, commits, blobs, articles)] ==
            [9, 72, 425, 53], 'Unexpected inventory size')
    paths, heads = {}, {}
    for entry in repositories:
        name, tag, rev = entry['repository'], entry['signed_tag'], entry['research_commit']
        repo = parent/name
        if not repo.is_dir() and name == 'physres2':
            repo = parent/'phys3'
        require(repo.is_dir() and name not in paths, 'Missing or duplicate clone '+name)
        paths[name], heads[name] = repo, rev
        require(tag == TAG, 'Unexpected edition tag')
        git(repo, 'verify-tag', tag)
        tagged = git(repo, 'rev-parse', 'refs/tags/'+tag+'^{}').decode().strip()
        if name == 'chatpublic':
            git(repo, 'verify-commit', tagged)
            link = 'releases/sbootstrap-2026-12-12/SHA256SUMS'
            require(git(repo, 'show', tagged+':'+link) == (HERE/'SHA256SUMS').read_bytes(),
                    'Inventory differs from the signed Chatpublic publication')
            tagged = git(repo, 'rev-parse', tagged+'^').decode().strip()
        require(tagged == rev, 'Wrong tag target '+name)
        git(repo, 'verify-commit', rev)
        byline = git(repo, 'show', '-s', '--format=%an <%ae>', rev).decode().strip()
        require(byline == 'Astra 6.3 <'+IDENTITY+'>', 'Incorrect edition byline '+name)
    for entry in commits:
        name = entry['repository']
        git(paths[name], 'merge-base', '--is-ancestor', entry['commit'], heads[name])
        data = git(paths[name], 'show', '-s', '--format=%aI%x09%an%x09%s',
                   entry['commit']).decode().rstrip('\n').split('\t', 2)
        require(data == [entry['author_date'], entry['original_git_author'],
                         entry['contribution']], 'Incorrect original record '+entry['commit'])
    covered = set()
    for f in blobs:
        name, path = f['repository'], f['path']
        require(f['edition'] == heads[name] and (name, path) not in covered, path)
        raw = git(paths[name], 'cat-file', 'blob', heads[name]+':'+path)
        require(len(raw) == int(f['bytes']) and sha256(raw).hexdigest() == f['sha256'], path)
        covered.add((name, path))
    printed = set()
    for p in articles:
        name = p['repository']
        require(p['edition'] == heads[name] and (name, p['pdf']) not in printed, p['title'])
        for key in ('source', 'pdf'):
            require((name, p[key]) in covered, p[key])
        printed.add((name, p['pdf']))
    print('Verified', len(repositories), 'repositories,', len(commits), 'contributions,',
          len(blobs), 'files and', len(printed), 'bylined publications.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    verify(Path(sys.argv[1]).resolve())
