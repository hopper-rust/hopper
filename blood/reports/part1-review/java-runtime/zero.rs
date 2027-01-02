fn div(x:i32)->i32{x.wrapping_div(0)}
fn main(){ std::panic::set_hook(Box::new(|_|{})); println!("{}", std::panic::catch_unwind(||div(1)).is_err()); }
