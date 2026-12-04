#!/usr/bin/env python3
"""Assemble pinned local files only. Never builds, starts containers or contacts a service."""
import argparse, hashlib, json, pathlib, shutil, subprocess

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=pathlib.Path)
    ap.add_argument('--binary', required=True, type=pathlib.Path)
    ap.add_argument('--output', required=True, type=pathlib.Path)
    a = ap.parse_args()
    here = pathlib.Path(__file__).resolve().parent
    lock = json.loads((here / 'source-lock.json').read_text())
    for name, expected in lock['source_files_sha256'].items():
        data = subprocess.check_output(['git', '-C', str(a.repo), 'show', lock['source_commit'] + ':' + lock['source_path'] + '/' + name])
        if hashlib.sha256(data).hexdigest() != expected:
            raise SystemExit('STOP source hash mismatch')
    binary = a.binary.read_bytes()
    if hashlib.sha256(binary).hexdigest() != lock['binary_sha256']:
        raise SystemExit('STOP binary does not match pinned offline compilation')
    if binary[:6] != b'\x7fELF\x02\x01' or int.from_bytes(binary[18:20], 'little') != 62:
        raise SystemExit('STOP expected Linux ELF64 x86_64 binary')
    a.output.mkdir(exist_ok=False)  # Fail instead of replacing any existing context.
    (a.output / 'orders-warehouse').write_bytes(binary)
    for name in ['Dockerfile', 'source-lock.json']:
        shutil.copyfile(here / name, a.output / name)
    print('Assembled pinned context only; no image build or application execution.')

if __name__ == '__main__':
    main()
