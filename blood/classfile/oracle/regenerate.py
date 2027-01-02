import struct, pathlib, subprocess, ast, json, argparse, tempfile, os
parser=argparse.ArgumentParser(description='Rebuild Blood expected values from the original Hopper Rust classfile parser.')
parser.add_argument('hopper',type=pathlib.Path,help='Path to the unmodified Rust Hopper tree')
parser.add_argument('--rustc',default='rustc')
parser.add_argument('--legacy-let-chains',action='store_true',help='Use pre-1.88 Rust with RUSTC_BOOTSTRAP=1 only for oracle compilation')
parser.add_argument('--out',type=pathlib.Path,default=pathlib.Path('classfile_tests.generated.blood'))
args=parser.parse_args()
workspace=tempfile.TemporaryDirectory(prefix='hopper-classfile-oracle-')
root=pathlib.Path(workspace.name)
out=args.out
source=(args.hopper/'core/src/classfile.rs').resolve(strict=True)
template=pathlib.Path(__file__).with_name('rust_oracle.rs.in').read_text(encoding="utf-8")
oracle=root/'oracle.rs'
def rust_string(value):
    # Rust does not accept JSON's four-digit Unicode, backspace or form-feed
    # escapes in string literals. Emit those code points using Rust syntax.
    escapes = {'"': r'\"', '\\': r'\\', '\n': r'\n', '\r': r'\r', '\t': r'\t'}
    return '"' + ''.join(escapes.get(c, rf'\u{{{ord(c):x}}}' if ord(c) < 32 or ord(c) == 127 else c) for c in value) + '"'
oracle.write_text(template.replace('__CLASSFILE_PATH__', rust_string(str(source))), encoding="utf-8")
env=os.environ.copy()
flags=[]
if args.legacy_let_chains:
    env['RUSTC_BOOTSTRAP']='1'
    flags=['--cfg','oracle_legacy_let_chains']
subprocess.run([args.rustc,'--edition=2024',*flags,str(oracle),'-o',str(root/'oracle')],env=env,check=True)
u1=lambda n:bytes([n])
u2=lambda n:struct.pack('>H',n)
u4=lambda n:struct.pack('>I',n)
def build():
    pool=[None]
    def put(tag, data, extra=False):
        i=len(pool); pool.append(u1(tag)+data)
        if extra: pool.append(None)
        return i
    def txt(s):
        b=s.encode() if isinstance(s,str) else s
        return put(1,u2(len(b))+b)
    def cls(s):return put(7,u2(txt(s)))
    def text(s):return put(8,u2(txt(s)))
    def element(tag,i):return tag.encode()+u2(i)
    def annotation(ty,pairs):
        return u2(txt(ty))+u2(len(pairs))+b''.join(u2(txt(key))+v for key,v in pairs)
    def astr(s):return element('s',txt(s))
    def acls(s):return element('c',txt(s))
    def en(name):return b'e'+u2(txt('LDist;'))+u2(txt(name))
    def arr(*v):return b'['+u2(len(v))+b''.join(v)
    def attr(name,body):return u2(txt(name))+u4(len(body))+body
    def anns(*v):return attr('RuntimeVisibleAnnotations',u2(len(v))+b''.join(v))
    def member(name,desc,attributes):
        return u2(1)+u2(txt(name))+u2(txt(desc))+u2(len(attributes))+b''.join(attributes)
    this=cls('demo/Main'); parent=cls('java/lang/Object'); api=cls('net/minecraft/server/World')
    cls('[Ljava/lang/String;'); cls('[I'); cls('X'); cls(''); cls('net/minecraft/client/A')
    put(5,b'0'*8,True); put(6,b'1'*8,True); put(3,b'0'*4); put(4,b'2'*4)
    nat=put(12,u2(txt('run'))+u2(txt('()V')))
    for tag in (9,10,11):put(tag,u2(api)+u2(nat))
    put(15,u1(5)+u2(api));put(16,u2(txt('()V')));put(17,u2(0)+u2(nat));put(18,u2(1)+u2(nat));put(19,u2(txt('module')));put(20,u2(txt('package')))
    text('test:stuff'); text('two words'); text('é漢'); text('a\nb'); text(b'\xc0\x80x'); text('x'); text('x'*201);text('abc-def_$.x/y')
    nested=annotation('Lnested;', [('value',arr(acls('Ldemo/Nested;'),astr('not-in-flatten')))])
    field=member('s','I',[anns(annotation('Lorg/Test;',[('types',arr(acls('[Ldemo/Field;'),b'@'+nested))]))])
    method=member('tick','(IZ[Lnet/neoforged/bus/api/IEventBus;Ljava/lang/String;Lnet/neoforged/fml/ModContainer;)V',
        [anns(annotation('Lorg/spongepowered/asm/mixin/injection/Inject;', [('method',arr(astr('Lnet/minecraft/Owner;render(Lx;)V'),astr('render()V'),astr('other:I'),astr(''),b'@'+nested))])),
        attr('Code',b'\xff\xfe\xfd')])
    attr1=anns(annotation('Lorg/spongepowered/asm/mixin/Mixin;', [('value',arr(acls('Lnet/minecraft/A;'),acls('Lnet/minecraft/B;'))),('targets',arr(astr('net/minecraft/A'),astr('net.minecraft.C')))]),
        annotation('Lnet/neoforged/fml/common/Mod;',[('value',astr('demo')),('dist',arr(en('CLIENT'),en('DEDICATED_SERVER')))]),
        annotation('Lmezz/jei/api/JeiPlugin;',[]))
    tail=u2(0)+u2(this)+u2(parent)+u2(0)+u2(1)+field+u2(1)+method+u2(1)+attr1
    return bytes.fromhex('cafebabe0000003d')+u2(len(pool))+b''.join(x for x in pool if x)+tail
def deep(d):
    name=b'RuntimeVisibleAnnotations'; body=u2(1)+u2(1)+u2(1)+u2(1)+b'[\0\1'*d+b'[\0\0'
    return bytes.fromhex('cafebabe0000003d')+u2(2)+b'\x01'+u2(len(name))+name+u2(0)*6+u2(1)+u2(1)+u4(len(body))+body
def bs(s): return json.dumps(s,ensure_ascii=False).replace('$','$$')
def vec(xs):return '['+','.join(bs(x) for x in xs)+']'
def get(data,budget=536870912):
    file=root/'fixture.class';file.write_bytes(data)
    lines=subprocess.check_output([str(root/'oracle'),str(file),str(budget)],text=True).splitlines()
    return lines
def emit(name,data,budget=536870912):
    lines=get(data,budget)
    code=[f'test "{name}" {{',f'    let l = hopper.limits.Limits.default()',f'    l.names = {budget}u64',
          '    let wire: Vec<u8> = ['+','.join(map(str,data))+']',
          '    let r = try parse(wire, mut l)']
    if lines[0]=='OK':
        v=[ast.literal_eval(x) for x in lines[1:7]]
        name,refs,texts,ann,mix,neo=v
        ref='['+','.join('Ref { class: '+bs(a)+', member: '+('.Some('+bs(b)+')' if b else '.None')+' }' for a,b in refs)+']'
        mix_str='.None' if not mix else '.Some(MixinInfo {targets:'+vec(mix[0][0])+', methods:'+vec(mix[0][1])+'})'
        neo_str='.None' if not neo else '.Some(('+bs(neo[0][0])+','+vec(neo[0][1])+'))'
        code += ['    assert r is .Ok', '    let .Ok(info) = r else { return }',
                 '    assert info.name == '+bs(name),'    assert info.refs == '+ref,'    assert info.texts == '+vec(texts),'    assert info.annotated == '+vec(ann),
                 '    assert info.mixin == '+mix_str,'    assert info.neoforge_mod == '+neo_str,
                 '    assert info.started == '+lines[7], '    assert info.plugin == '+lines[8]]
    else: code += ['    assert r is .Err(_)', '    let .Err(e) = r else { return }','    assert e.message == '+bs(ast.literal_eval(lines[1]))]
    cl,n,err=lines[-1].split()
    code+=['    assert l.class_names == '+cl,'    assert l.names == '+n,'    assert ((try l.check()) is .Err) == '+err,'}']
    return '\n'.join(code)
raw=build()
print('fixture len',len(raw));print('\n'.join(get(raw)))
cases=[('rust parity complete pool mixin and neoforge',raw,536870912),('rust parity exhausted names',raw,600),('rust parity zero names',raw,0),('rust parity near boundary names',raw,67),('rust parity shallow annotation arrays',deep(5),536870912),('rust parity maximum nesting 31',deep(31),536870912),('rust parity excessive nesting 32',deep(32),536870912),('rust parity unknown pool tag',raw[:10]+bytes([2])+raw[11:],536870912),('rust parity wrong magic',b'abcde',536870912),('rust parity truncated attribute',raw[:-1],536870912)]
for z in (0,1,3,4,7,9,10,11,20,100,500,len(raw)-20):cases.append(('rust parity truncated at '+str(z),raw[:z],536870912))
out.write_text('namespace hopper.classfile\n\n'+'\n\n'.join(emit(*c) for c in cases)+'\n', encoding='utf-8')
print('generated',len(cases),'differential tests')
