"""Compare native port-review with the real port command's prompts and decisions on safe temp outputs only."""
from pathlib import Path
import json,os,tempfile
def compare_port(work,rust,blood,files,projects,log,run):
 with tempfile.TemporaryDirectory(dir=work,prefix='port-review-proof-') as td:
  base=Path(td);jars=base/'jars';jars.mkdir()
  for n,b in files.items():(jars/(n+'.jar')).write_bytes(b)
  rows=[];denied='Nothing was written.\n';notice='Dry run: reviewing the original consent step only. No project or package will be written.\n';done='Review complete; nothing was written or compiled.\n'
  def case(label,target,opts=(),answer='n\n',expected=0,same=None,prior=False,gate=False):
   if same:projects['same-id']['license']['id']=same
   ro=base/('rust-'+label);bo=base/('blood-'+label)
   if prior:ro.mkdir();bo.mkdir()
   options=['--library',work/'library',*opts];env=os.environ|{'HOPPER_BLOOD_NATIVE_PORT_REVIEW':'online'}
   log.clear();r=run([rust,'port',target,'--out',ro,*options],cwd=work,env=env,input=answer);rr=list(log)
   log.clear();b=run([blood,'port-review',target,'--out',bo,*options],cwd=work,env=env,input=answer);br=list(log)
   normal=lambda t:t.replace(str(ro),'[OUTPUT]').replace(str(bo),'[OUTPUT]')
   rt,bt=normal(r.stdout),normal(b.stdout);be=normal(b.stderr);re=normal(r.stderr)
   # Dry completion text is distinct. Compare upstream's actual confirmation and file-origin text prefix byte for byte.
   orig=bt.removesuffix(done);text_equal=rt.startswith(orig) if expected==0 else rt==orig
   status=r.returncode==b.returncode==expected;errs=(be.removeprefix(notice)==re)
   absent=not bo.exists() or (prior and not list(bo.iterdir()))
   o=dict(case=label,pass_=status and text_equal and errs and absent and rr==br,upstream_exit=r.returncode,native_exit=b.returncode,prompt_bytes_equal=text_equal,stderr_equal_except_dry_notice=errs,request_sequence_equal=rr==br,dry_output_absent=absent)
   if expected==0:
    o['upstream_wrote_project']=ro.is_dir();o['pass_'] &= o['upstream_wrote_project']
    # Structured form is explicitly native review; its projected scan equals the actual Rust check --json result.
    jc=run([blood,'port-review',target,'--out',bo,*options,'--json'],env=env,cwd=work,input='')
    check=run([rust,'check',target,*options,'--json'],env=env,cwd=work)
    j=json.loads(jc.stdout) if jc.returncode==0 and jc.stdout else {}
    projected=check.returncode==0 and j.get('report')==json.loads(check.stdout)
    asked='Write the project? [y/N] ' in orig; flags=(j.get('required_input')==asked and j.get('wrote_project') is False and j.get('compiled') is False)
    o['json_report_equals_rust_check']=projected;o['json_consent_exact']=bool(flags);o['pass_'] &= projected and bool(flags) and not bo.exists()
   if not o['pass_']:o['details']={'rust':[r.returncode,rt[:3500],re[:600],rr],'blood':[b.returncode,bt[:3500],be[:600],br]}
   o['pass']=bool(o.pop('pass_'));rows.append(o)
  case('unknown-no',jars/'empty.jar',['--license','MIT'],expected=1)
  case('unknown-yes',jars/'empty.jar',['--license','MIT'],answer=' Y \n')
  case('unknown-flag',jars/'empty.jar',['--license','MIT','--yes'])
  case('same-license-flag',jars/'warn.jar',['--license','MIT','--yes'],same='MIT')
  case('same-different-no',jars/'warn.jar',['--license','MIT','--yes'],expected=1,same='ARR')
  case('same-different-confirm',jars/'warn.jar',['--license','MIT','--yes'],answer='y\n',same='ARR')
  case('local-game-unused',jars/'empty.jar',['--license','MIT','--yes','--game','26.3'])
  case('known-uses-published',jars/'data.jar',['--license','ARR'])
  case('refused-embedded',jars/'closed.jar',['--license','MIT','--yes'],expected=1)
  case('refused-published',jars/'arr.jar',['--license','MIT','--yes'],expected=1)
  case('existing-output',jars/'empty.jar',['--license','MIT','--yes'],prior=True,expected=1)
  case('unknown-build',jars/'empty.jar',['--license','MIT','--yes','--build','not-a-build'],expected=1)
  case('remote-review','data',['--target','sunrise'])
  case('missing-local',jars/'missing.jar',['--yes'],expected=1)
  return {'pass':all(x['pass'] for x in rows),'cases':len(rows),'rows':rows}
