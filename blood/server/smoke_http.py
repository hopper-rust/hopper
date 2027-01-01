import sys,subprocess,urllib.request,urllib.error,socket,time,json,pathlib,os,signal,tomllib,collections
root=pathlib.Path(sys.argv[2])
with socket.socket() as s:
    s.bind(('127.0.0.1',0)); port=s.getsockname()[1]
cmd=[sys.argv[1],str(root),str(port)]
env=os.environ.copy()
if len(sys.argv)>3:
    env["HOPPER_BLOOD_SERVER_BIN"]=str(pathlib.Path(sys.argv[1]).resolve())
    cmd=[sys.argv[3],"server-native",str(root),str(port)]
p=subprocess.Popen(cmd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
def get(path,method='GET'):
    req=urllib.request.Request(f'http://127.0.0.1:{port}{path}',method=method)
    try: resp=urllib.request.urlopen(req,timeout=2)
    except urllib.error.HTTPError as e: resp=e
    with resp: return resp.status,dict(resp.headers),resp.read()
try:
    for _ in range(200):
        if p.poll() is not None: raise RuntimeError(p.communicate())
        try: a=get('/health');break
        except OSError: time.sleep(.05)
    else: raise RuntimeError('Server did not start')
    print('health',a)
    assert a[0]==200 and json.loads(a[2])=={'status':'ok','mode':'blood-preview'}
    assert get('/api/builds')[0]==200
    newest=tomllib.loads((root/'core/data/builds.toml').read_text())['build'][-1]['horizon']
    assert json.loads(get('/api/builds')[2])['horizon'][0]['short']==newest[:7]
    statuses=collections.Counter(tomllib.loads(p.read_text())['info']['status'] for p in (root/'library').rglob('*.toml'))
    surveyed=sum(json.loads((root/'survey/all/survey.json').read_text())['verdicts'].values())
    expected={'entries':sum(statuses.values()),'mods_checked':surveyed,**{k:statuses.get(k,0) for k in ('direct','partial','missing')}}
    assert expected['entries']>0
    actual=json.loads(get('/api/library')[2])
    print('library',actual)
    assert actual==expected
    doc=get('/docs')
    assert doc[0]==200 and b'Hopper' in doc[2]
    assert get('/site.css')[2]==(root/'server/static/site.css').read_bytes()
    assert get('/logo.png')[2]==(root/'assets/logo.png').read_bytes()
    assert get('/api/check?mod=sodium')[0]==501
    assert get('/api/builds','POST')[0]==405
    assert get('/../../etc/passwd')[0]==404
    assert get('/%2e%2e/%2e%2e/etc/passwd')[0] in (400,404)
    assert get('/health','HEAD')[2]==b''
    assert get('/api/builds')[1].get('X-Frame-Options')=='DENY' or get('/api/builds')[1].get('x-frame-options')=='DENY'
    print('Local HTTP checks passed')
finally:
    if p.poll() is None:
        os.killpg(p.pid, signal.SIGTERM)
    try: p.communicate(timeout=3)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid,signal.SIGKILL)
        p.communicate()
