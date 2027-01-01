include!("emitted.rs");
fn main(){
    for x in -1000i32..1000i32 {
        let y=3-x/2;
        println!("{},{},{}",x,y,offset(x,y))
    }
    std::panic::set_hook(Box::new(|_| {}));
    assert!(std::panic::catch_unwind(||offset(i32::MAX,1)).is_err());
    assert!(std::panic::catch_unwind(||offset(i32::MIN,0)).is_err());
    assert_eq!(offset(2,3),5);
}
