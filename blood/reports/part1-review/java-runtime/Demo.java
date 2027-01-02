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
