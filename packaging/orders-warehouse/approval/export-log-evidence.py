#!/usr/bin/env python3
"""Offline extraction of fixed, bounded demo evidence frames; never starts clients."""
import argparse,base64,hashlib,json,os,re
from pathlib import Path

def main():
    a=argparse.ArgumentParser();a.add_argument('--log',required=True,type=Path);a.add_argument('--run-id',required=True);a.add_argument('--output',required=True,type=Path);args=a.parse_args()
    if not re.fullmatch('[a-z0-9-]{8,64}',args.run_id):raise ValueError('invalid run ID')
    with args.log.open('rb') as f:raw=f.read(524289)
    if len(raw)>524288:raise ValueError('log limit exceeded')
    expected={'journey.jsonl',*(f'{args.run_id}-{i}.warehouse.json' for i in range(4))}
    files={};exits=[]
    for line in raw.decode().splitlines():
        if line.startswith('KAAS_EVIDENCE_FILE '):
            _,name,encoded=line.split(' ',2)
            if name not in expected or name in files:raise ValueError('unexpected/duplicate evidence file')
            data=base64.b64decode(encoded,validate=True)
            if not data or len(data)>65536:raise ValueError('evidence size limit')
            files[name]=data
        elif line.startswith('KAAS_CLIENT_EXIT '):exits.append(int(line.split()[1]))
    if len(exits)!=1:raise ValueError('missing/ambiguous client exit marker')
    args.output.mkdir(mode=0o700,exist_ok=False)
    hashes={}
    for name,data in files.items():
        with (args.output/name).open('xb') as f:
            os.chmod(f.fileno(),0o600);f.write(data);f.flush();os.fsync(f.fileno())
        hashes[name]=hashlib.sha256(data).hexdigest()
    record={'status':'EXTRACTED_NOT_A_QUALIFICATION_VERDICT','run_id':args.run_id,'client_exit':exits[0],'missing_files':sorted(expected-files.keys()),'files_sha256':hashes,'source_log_sha256':hashlib.sha256(raw).hexdigest(),'originals_remain_on_pvc':True}
    with (args.output/'export.json').open('x') as f:json.dump(record,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
    print(json.dumps(record,indent=2))

if __name__=='__main__':main()
