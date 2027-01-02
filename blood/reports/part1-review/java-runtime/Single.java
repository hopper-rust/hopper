class Runner {
    public static void main(String[] args) {
        System.out.println(new Demo().run()+":"+Demo.collision()+":"+Demo.quotedIndex());
        System.out.println(Demo.div(Integer.MIN_VALUE,-1)+":"+Demo.rem(Integer.MIN_VALUE,-1)+":"+Demo.divl(Long.MIN_VALUE,-1)+":"+Demo.reml(Long.MIN_VALUE,-1));
        try { Demo.div(1,0); System.out.println(false); } catch (ArithmeticException e){System.out.println(true);}
        System.out.println(Demo.selfAppend()+":"+Demo.escaped(7)+":"+Demo.formatted(7));
        double[] vals = {Double.NaN,-0.0,0.0,-1.0,1.0,Double.NEGATIVE_INFINITY,Double.POSITIVE_INFINITY};
        float[] fvals = {Float.NaN,-0.0f,0.0f,-1.0f,1.0f,Float.NEGATIVE_INFINITY,Float.POSITIVE_INFINITY};
        for(double a:vals)for(double b:vals)System.out.println(Long.toUnsignedString(Double.doubleToLongBits(Demo.min(a,b)),16));
        for(float a:fvals)for(float b:fvals)System.out.println(Integer.toUnsignedString(Float.floatToIntBits(Demo.max(a,b)),16));
        for(double v:new double[]{Math.nextDown(0.5),0.5,Math.nextUp(0.5),Math.nextDown(-0.5),-0.5,Math.nextUp(-0.5),Double.NaN,Double.NEGATIVE_INFINITY,Double.POSITIVE_INFINITY,0,-0.0,1e20,-1e20,4503599627370495.5,4503599627370496.0})System.out.println(Demo.round(v));
        for(float v:new float[]{Math.nextDown(0.5f),0.5f,Math.nextUp(0.5f),Math.nextDown(-0.5f),-0.5f,Math.nextUp(-0.5f),Float.NaN,Float.NEGATIVE_INFINITY,Float.POSITIVE_INFINITY,0,-0.0f,1e20f,-1e20f,8388607.5f,8388608.0f})System.out.println(Demo.roundf(v));
    }
}
class Demo {
    int i=0;
    int bump(){i++; return 7;}
    int run(){int[] a={0,0}; a[this.i]=bump(); return a[0];}
    static int collision(){int[] at={0}; at[at[0]]++; return at[0];}
    static int div(int x,int y){return x/y;}
    static int rem(int x,int y){return x%y;}
    static long divl(long x,long y){return x/y;}
    static long reml(long x,long y){return x%y;}
    static double min(double a,double b){return Math.min(a,b);}
    static float max(float a,float b){return Math.max(a,b);}
    static long round(double x){return Math.round(x);}
    static int roundf(float x){return Math.round(x);}
    static String selfAppend(){String s="x"; s+=s; return s;}
    static String escaped(int n){return "\u007f{x}"+n;}
    static String formatted(int n){return String.format("\u007f{%d}",n);}
    static int quotedIndex(){int[] a={0}; a["a]".length()-2]=7; return a[0];}
}
