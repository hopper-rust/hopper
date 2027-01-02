mod demo;
use demo::Demo;
fn main() {
    println!("{}:{}:{}",Demo::new().run(),Demo::collision(),Demo::quoted_index());
    println!("{}:{}:{}:{}",Demo::div(i32::MIN,-1),Demo::rem(i32::MIN,-1),Demo::divl(i64::MIN,-1),Demo::reml(i64::MIN,-1));
    std::panic::set_hook(Box::new(|_|{}));
    println!("{}",std::panic::catch_unwind(||Demo::div(1,0)).is_err());
    println!("{}:{}:{}",Demo::self_append(),Demo::escaped(7),Demo::formatted(7));
    let vals = [f64::NAN,-0.0,0.0,-1.0,1.0,f64::NEG_INFINITY,f64::INFINITY];
    let fvals = [f32::NAN,-0.0,0.0,-1.0,1.0,f32::NEG_INFINITY,f32::INFINITY];
    for a in vals{for b in vals{let v=Demo::min(a,b);println!("{:x}",if v.is_nan(){f64::NAN.to_bits()}else{v.to_bits()});}}
    for a in fvals{for b in fvals{let v=Demo::max(a,b);println!("{:x}",if v.is_nan(){f32::NAN.to_bits()}else{v.to_bits()});}}
    for v in [0.5f64.next_down(),0.5,0.5f64.next_up(),(-0.5f64).next_down(),-0.5,(-0.5f64).next_up(),f64::NAN,f64::NEG_INFINITY,f64::INFINITY,0.0,-0.0,1e20,-1e20,4503599627370495.5,4503599627370496.0]{println!("{}",Demo::round(v));}
    for v in [0.5f32.next_down(),0.5,0.5f32.next_up(),(-0.5f32).next_down(),-0.5,(-0.5f32).next_up(),f32::NAN,f32::NEG_INFINITY,f32::INFINITY,0.0,-0.0,1e20,-1e20,8388607.5,8388608.0]{println!("{}",Demo::roundf(v));}
}
