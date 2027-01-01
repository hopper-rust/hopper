#!/usr/bin/env python3
"""Run the same valid Java fixtures on a deterministic recording Java host.
Compare actual JVM output with the existing original/native Rust adapter
runtime receipt; the host is a fixture double, not Minecraft.
"""
import argparse, pathlib, subprocess, json, hashlib, tempfile, re
import hud_scope_wave_proof as h

prefix=r'''
import java.util.*;
interface ClientModInitializer{void onInitializeClient();}
record Identifier(String s){static Identifier parse(String s){return new Identifier(s);}}
class Window {int getGuiScaledWidth(){return 120;} int getGuiScaledHeight(){return 80;}}
class Font {int width(String s){return s.length()*6;}}
class Minecraft{
 static final Minecraft INSTANCE=new Minecraft(); final Font font=new Font(); final Window window=new Window();
 static Minecraft getInstance(){return INSTANCE;} Window getWindow(){return window;}
}
class Component {static String literal(String x){return x;}}
interface Hud { void draw(GuiGraphicsExtractor g,float delta); }
class HudElementRegistry {
 static GuiGraphicsExtractor actual;
 static void addLast(Identifier id,Hud cb){cb.draw(actual,0);}
}
class GuiGraphicsExtractor {
 final ArrayDeque<float[]> clips=new ArrayDeque<>();
 final ArrayList<String> poses=new ArrayList<>();
 final ArrayDeque<Integer> poseDepth=new ArrayDeque<>();
 final ArrayList<String> rows=new ArrayList<>();
 float scale=1.0f;
 int guiWidth(){return 120;}int guiHeight(){return 80;}
 GuiGraphicsExtractor pose(){return this;}
 void pushMatrix(){poseDepth.push(poses.size());}
 void popMatrix(){int old=poseDepth.pop();while(poses.size()>old)poses.removeLast();scale=1.0f;for(String p:poses){scale*=Float.parseFloat(p.substring(6,p.indexOf(',')));}}
 void scale(float v){scale(v,v);}
 void scale(float a,float b){if(a!=b)throw new AssertionError();scale*=a;poses.add("Scale("+a+", "+b+")");}
 void enableScissor(int l,int t,int r,int b){
  float[] x={l*scale,t*scale,r*scale,b*scale};
  if(!clips.isEmpty()){float[] p=clips.peek();x=new float[]{Math.max(x[0],p[0]),Math.max(x[1],p[1]),Math.min(x[2],p[2]),Math.min(x[3],p[3])};if(x[0]>=x[2]||x[1]>=x[3])x=new float[]{0,0,0,0};}
  clips.push(x);
 }
 void disableScissor(){clips.pop();}
 boolean containsPointInScissor(int x,int y){if(clips.isEmpty())return true;float[] c=clips.peek();return x>=c[0]&&x<c[2]&&y>=c[1]&&y<c[3];}
 void record(String x){String c="None";if(!clips.isEmpty()){float[] a=clips.peek();c="Some("+Arrays.toString(new float[]{a[0],a[1],a[2]-a[0],a[3]-a[1]})+")";}rows.add(x+" clip="+c+" pose="+poses);}
 void fill(int a,int b,int c,int d,int color){record("fill "+Arrays.toString(new int[]{a,b,c-a,d-b})+" "+Integer.toUnsignedString(color));}
 void horizontalLine(int a,int b,int y,int color){fill(Math.min(a,b),y,Math.max(a,b)+1,y+1,color);}
 void verticalLine(int x,int a,int b,int color){fill(x,Math.min(a,b)+1,x+1,Math.max(a,b),color);}
 void outline(int x,int y,int w,int h,int color){fill(x,y,x+w,y+1,color);fill(x,y+h-1,x+w,y+h,color);fill(x,y+1,x+1,y+h-1,color);fill(x+w-1,y+1,x+w,y+h-1,color);}
 void text(Font f,String s,int x,int y,int color){record("text \""+s+"\" "+Arrays.toString(new int[]{x,y})+" "+Integer.toUnsignedString(color)+" true");}
}
'''
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--java',default='java')
 a.add_argument('--receipt',type=pathlib.Path,default=pathlib.Path(__file__).with_name('hud-scope-wave-proof.json'))
 args=a.parse_args()
 parts=[prefix]
 for i,src in enumerate(h.CASES.values()):
  parts.append(re.sub(r'^import .*?;\s*','',src,flags=re.M).replace('class Test implements','class Test'+str(i)+' implements'))
 parts.append('class Main{public static void main(String[] args){'+''.join('HudElementRegistry.actual=new GuiGraphicsExtractor();new Test'+str(i)+'().onInitializeClient();if(!HudElementRegistry.actual.clips.isEmpty()||!HudElementRegistry.actual.poseDepth.isEmpty())throw new AssertionError();System.out.println("CASE '+str(i)+'");for(String row:HudElementRegistry.actual.rows)System.out.println(row);' for i in range(len(h.CASES)))+'}}')
 with tempfile.TemporaryDirectory() as t:
  f=pathlib.Path(t)/'Main.java';f.write_text(parts[0].split('interface ClientModInitializer',1)[0]+parts[-1]+'\ninterface ClientModInitializer'+parts[0].split('interface ClientModInitializer',1)[1]+'\n'+'\n'.join(parts[1:-1]));a=subprocess.run([args.java,f],text=True,capture_output=True,timeout=90)
  if a.returncode: raise RuntimeError(a.stderr)
  rows=[]
  for line in a.stdout.splitlines():
   if line.startswith('CASE '):rows.append([])
   else: rows[-1].append(line)
  proof=json.loads(args.receipt.read_text())
  results={}
  for name,r in zip(h.CASES,rows):
   key=hashlib.sha256(json.dumps(r,ensure_ascii=False).encode()).hexdigest()
   matches=key==proof['runtime']['horizon'][name]['trace_sha256']==proof['runtime']['sunrise'][name]['trace_sha256']
   results[name]={'records':len(r),'trace_sha256':key,'both_rust_targets_equal':matches}
   assert matches
  print(json.dumps({'java_version':subprocess.run([args.java,'--version'],text=True,capture_output=True,check=True).stdout.splitlines()[0],
   'cases':results,'total_records':sum(v['records'] for v in results.values()),'scope':'Original Java fixture classes on deterministic recording host double, not Minecraft.'},indent=2))

if __name__=='__main__':
 main()
