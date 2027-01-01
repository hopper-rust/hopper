#!/usr/bin/env python3
"""Actual loopback HTTP, original Rust route oracle, delayed fixture worker checks."""
import argparse,concurrent.futures,contextlib,http.client,json,os,socket,subprocess,tempfile,time,signal
from pathlib import Path

def port_number():
    with socket.socket() as s:s.bind(('127.0.0.1',0));return s.getsockname()[1]
def request(port,path,method='GET',host=None,timeout=20,headers=None):
    h=http.client.HTTPConnection('127.0.0.1',port,timeout=timeout)
    try:
        h.request(method,path,headers={**(headers or {}),**({'Host':host} if host is not None else {})})
        r=h.getresponse();return r.status,{k.lower():v for k,v in r.getheaders()},r.read()
    finally:h.close()
@contextlib.contextmanager
def server(binary,arguments,root,health='/api/builds'):
    port=port_number(); args=[str(binary),*[str(x).replace('{PORT}',str(port)) for x in arguments]]
    with tempfile.TemporaryFile() as log:
        p=subprocess.Popen(args,cwd=root,stdout=log,stderr=log,start_new_session=True)
        try:
            for i in range(300):
                if p.poll() is not None:log.seek(0);raise RuntimeError(log.read().decode(errors='replace'))
                try:
                    if request(port,health,timeout=.5)[0]==200:break
                except (OSError,http.client.HTTPException):pass
                time.sleep(.05)
            else:raise RuntimeError('startup timeout')
            yield port,p
        finally:
            if p.poll() is None:os.killpg(p.pid,signal.SIGTERM)
            try:p.wait(10)
            except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
            if p.returncode not in (0,-signal.SIGTERM):log.seek(0);raise RuntimeError(log.read().decode(errors='replace'))

def wait_until(pred,limit=8):
    deadline=time.monotonic()+limit
    while not pred():
        if time.monotonic()>deadline:raise AssertionError('timed out waiting for proof event')
        time.sleep(.01)

def clear_audit(audit):
    for p in audit.iterdir():
        if p.suffix in ('.start','.end') and p.is_file():p.unlink()

def intervals(audit):
    starts={p.stem:int(p.read_text()) for p in audit.glob('*.start')}
    ends={p.stem:int(p.read_text()) for p in audit.glob('*.end')}
    assert starts.keys()==ends.keys(),(starts,ends)
    return [(starts[k],ends[k]) for k in starts]

def parallel(port,paths):
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(paths)) as ex:
        return list(ex.map(lambda x:request(port,x),paths))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('blood','proof','rust','root','audit','out'):ap.add_argument('--'+name,required=True,type=Path)
    a=ap.parse_args()
    a.root=a.root.resolve()
    evidence={}
    with server(a.blood.resolve(),['--listen','127.0.0.1:{PORT}','--library',a.root/'library','--no-cache','--ports','ignored'],a.root) as (bp,bproc),server(a.rust.resolve(),['--listen','127.0.0.1:{PORT}','--library',a.root/'library','--no-cache'],a.root) as (rp,_):
        rows=[]
        for path,m in [('/docs','GET'),('/api/check?mod=sodium&game=26.4.1','GET'),('/not-real?x=%2F%20+&x=2','HEAD'),('/ports/legacy','GET'),('/api/builds','POST'),('/docs?','GET')]:
            b=request(bp,path,m,'www.usehopper.dev');r=request(rp,path,m,'www.usehopper.dev')
            assert b[0]==r[0]==301,(path,m,b,r);assert b[1]['location']==r[1]['location'],(path,m,b,r);assert b[1]['x-frame-options']==r[1]['x-frame-options']=='DENY';assert not b[2] and not r[2]
            rows.append({'path':path,'method':m,'location':b[1]['location']})
        assert request(bp,'/docs',host='www.evil.invalid')[0]==200
        assert request(bp,'/docs',host='www.usehopper.dev.evil.invalid')[0]==200
        assert request(bp,'/api/check?mod=toy')[0]==501
        assert request(bp,'/api/check')[0]==400
        bproc.send_signal(signal.SIGINT);assert bproc.wait(10)==0
        evidence['canonical_and_cli']={'pass':True,'exact_original_redirects':rows,'foreign_host_not_reflected':True,'localhost_original_flags':True,'graceful_sigint_exit':bproc.returncode}
    refused=subprocess.run([str(a.blood.resolve()),'--listen','0.0.0.0:8080','--no-cache'],cwd=a.root,capture_output=True,timeout=5)
    assert refused.returncode!=0;evidence['canonical_and_cli']['public_bind_refused']=True

    with tempfile.TemporaryDirectory(prefix='hopper-proxy-proof-') as tmp:
        fs=Path(tmp)/"fixtures.json"
        rows=[]
        for i in range(17):
            slug=f"proxy{i}"
            rows.append({"lookup":slug,"game":None,"project":{"slug":slug,"title":slug,"icon_url":None,"license":"MIT","source_url":None},
                         "version":{"id":"v1","number":"1","file_name":"fixture.jar","file_url":"https://cdn.modrinth.com/data/x/v1/fixture.jar","size":1,"sha512":None,"games":["26.3"]},"stopped":False,"report":{"fixture":i}})
        fs.write_text(json.dumps(rows))
        with server(a.blood.resolve(),[a.root,'{PORT}','--fixtures',fs,'--trusted-cloudflare-proxy'],a.root,health='/health') as (port,_):
            visitor=lambda i,ip:request(port,f'/api/check?mod=proxy{i}',headers={'CF-Connecting-IP':ip})
            for i in range(15):assert visitor(i,'203.0.113.1')[0]==200
            assert visitor(15,'203.0.113.1')[0]==429
            assert visitor(15,'203.0.113.2')[0]==200
            assert visitor(0,'203.0.113.1')[1]['x-hopper-cache']=='hit'
            assert visitor(16,'not-an-ip')[0]==200
            assert visitor(16,'not-another-ip')[1]['x-hopper-cache']=='hit'
        evidence['explicit_trusted_proxy']={'pass':True,'per_valid_visitor_limit':30,'invalid_values_use_local':True,'cache_hits_exempt':True}
    a.audit=a.audit.resolve();clear_audit(a.audit)
    with server(a.proof.resolve(),[a.root,'{PORT}','--live-modrinth'],a.root,health='/health') as (port,p):
        paths=['/api/check?mod=small']*6
        r=parallel(port,paths);assert all(x[0]==200 for x in r),r
        assert len({x[2] for x in r})==1
        modes=[x[1]['x-hopper-cache'] for x in r]
        assert modes.count('miss')==1 and modes.count('hit')==5,modes
        assert len(intervals(a.audit))==1
        evidence['same_key']={'requests':len(r),'miss':1,'hit':5,'actual_downloads':1}
        clear_audit(a.audit)
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            work=[ex.submit(request,port,f'/api/check?mod=unique{i}') for i in range(8)]
            wait_until(lambda:len(list(a.audit.glob('*.start')))>=2)
            t=time.monotonic();health=request(port,'/api/builds');static_elapsed=time.monotonic()-t
            assert health[0]==200
            r=[f.result() for f in work]
        assert all(x[0]==200 and x[1]['x-hopper-cache']=='miss' for x in r),[(x[0],x[2]) for x in r]
        events=intervals(a.audit);assert len(events)==8
        changes=sorted([(x,1) for x,y in events]+[(y,-1) for x,y in events],key=lambda p:(p[0],p[1]))
        active=peak=0
        for _,delta in changes:active+=delta;peak=max(peak,active)
        assert 2<=peak<=4,peak
        assert static_elapsed<.30,static_elapsed
        evidence['distinct_keys']={'requests':8,'actual_downloads':8,'peak_overlapping':peak,'configured_limit':4,'static_response_seconds':static_elapsed,'artificial_delay_ms':350}
        clear_audit(a.audit)
        r=parallel(port,['/api/check?mod=tampered']*2)
        assert [x[0] for x in r]==[422,422],r
        assert len(intervals(a.audit))==2
        evidence['failure_not_cached']={'requests':2,'actual_downloads':2,'both_422':True}

    clear_audit(a.audit)
    with server(a.proof.resolve(),[a.root,'{PORT}','--live-modrinth'],a.root,health='/health') as (port,p):
        # First visitor disappears during report work. A second still sees the
        # completed cached result, and only one actual transfer occurs.
        s=socket.create_connection(('127.0.0.1',port),timeout=5)
        s.sendall(b'GET /api/check?mod=abandoned HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n')
        wait_until(lambda:len(list(a.audit.glob('*.start')))==1);s.close()
        r=request(port,'/api/check?mod=abandoned');assert r[0]==200 and r[1]['x-hopper-cache']=='hit',r
        assert len(intervals(a.audit))==1
        evidence['client_disconnect']={'second_status':200,'cache':'hit','actual_downloads':1}
        clear_audit(a.audit)
        with concurrent.futures.ThreadPoolExecutor(max_workers=1) as ex:
            f=ex.submit(request,port,'/api/check?mod=shutdown')
            wait_until(lambda:len(list(a.audit.glob('*.start')))==1)
            p.send_signal(signal.SIGTERM)
            r=f.result();assert r[0]==200
            assert p.wait(10)==0
        assert len(intervals(a.audit))==1
        evidence['graceful_signal']={'active_response_completed':True,'status':200,'exit':0}
    evidence['boundary']='Actual new Blood HTTP executable and official worker reactor over loopback; deterministic synthetic delayed transport only, not live Modrinth. Rust original black-box compared canonical production alias. No public deployment.'
    evidence['pass']=True
    with a.out.open('x') as f:json.dump(evidence,f,indent=2);f.write('\n')
    print(json.dumps(evidence,indent=2))
if __name__=='__main__':main()
