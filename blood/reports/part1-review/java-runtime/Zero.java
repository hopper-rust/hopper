class Zero { static int div(int x){return x/0;} public static void main(String[] xs){try{div(1);System.out.println(false);}catch(ArithmeticException e){System.out.println(true);}} }
