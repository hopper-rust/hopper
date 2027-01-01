#include "ffi_probe.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  uint8_t out[4096]={0};
  size_t n=hopper_i32_emit(out,sizeof out);
  assert(i32probe_last_trap_code()==0 && n>0 && n<=sizeof out);
  FILE *f=fopen("emitted.rs","w");
  assert(f && fwrite(out,1,n,f)==n && fclose(f)==0);
  for(int32_t x=-1000;x<1000;x++) {
    const int32_t y=3-x/2;
    int32_t s=x+y;
    int32_t observed=hopper_i32_eval(x,y);
    assert(i32probe_last_trap_code()==0);
    assert(observed==(s<0?-s:s));
    printf("%d,%d,%d\n",x,y,observed);
  }
  (void)hopper_i32_eval(INT32_MAX,1); assert(i32probe_last_trap_code()!=0);
  (void)hopper_i32_eval(INT32_MIN,0); assert(i32probe_last_trap_code()!=0);
  assert(hopper_i32_eval(2,3)==5 && i32probe_last_trap_code()==0);
}
