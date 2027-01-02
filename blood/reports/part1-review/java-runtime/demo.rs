#[derive(Debug, Clone)]
pub struct Demo {
    pub i: i32,
}

impl Demo {
    pub fn bump(&mut self) -> i32 {
        self.i += 1;
        7
    }

    pub fn run(&mut self) -> i32 {
        let mut a = vec![0, 0];
        {
            let at = self.i as usize;
            a[at] = self.bump();
        }
        a[0]
    }

    pub fn collision() -> i32 {
        let mut at = vec![0];
        {
            let at_1 = at[0] as usize;
            at[at_1] += 1;
        }
        at[0]
    }

    pub fn div(x: i32, y: i32) -> i32 {
        x.wrapping_div(y)
    }

    pub fn rem(x: i32, y: i32) -> i32 {
        x.wrapping_rem(y)
    }

    pub fn divl(x: i64, y: i64) -> i64 {
        x.wrapping_div(y)
    }

    pub fn reml(x: i64, y: i64) -> i64 {
        x.wrapping_rem(y)
    }

    pub fn min(a: f64, b: f64) -> f64 {
        { let (a, b): (f64, f64) = (a, b); if a.is_nan() { a } else if b.is_nan() { b } else if a == 0.0 && b == 0.0 { if a.is_sign_negative() { a } else { b } } else if a < b { a } else { b } }
    }

    pub fn max(a: f32, b: f32) -> f32 {
        { let (a, b): (f32, f32) = (a, b); if a.is_nan() { a } else if b.is_nan() { b } else if a == 0.0 && b == 0.0 { if a.is_sign_positive() { a } else { b } } else if a > b { a } else { b } }
    }

    pub fn round(x: f64) -> i64 {
        { let value: f64 = x; let floor = value.floor(); (if value - floor >= 0.5 { floor + 1.0 } else { floor }) as i64 }
    }

    pub fn roundf(x: f32) -> i32 {
        { let value: f32 = x; let floor = value.floor(); (if value - floor >= 0.5 { floor + 1.0 } else { floor }) as i32 }
    }

    pub fn self_append() -> String {
        let mut s = "x".to_string();
        s = format!("{}{}", s, s);
        s.clone()
    }

    pub fn escaped(n: i32) -> String {
        format!("\u{7f}{{x}}{}", n)
    }

    pub fn formatted(n: i32) -> String {
        format!("\u{7f}{{{}}}", n)
    }

    pub fn quoted_index() -> i32 {
        let mut a = vec![0];
        {
            let at = ("a]".encode_utf16().count() as i32 - 2) as usize;
            a[at] = 7;
        }
        a[0]
    }

    pub fn new() -> Self {
        Self { i: 0 }
    }
}
