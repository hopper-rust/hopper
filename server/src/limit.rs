//! A per-visitor limit on the work a check costs: asking Modrinth about a mod and downloading
//! it. Results someone already got are kept (`cache.rs`) and never count, so the limit only
//! stops one visitor from making the server fetch mod after mod.

use axum::http::HeaderMap;
use std::collections::{HashMap, VecDeque};
use std::sync::Mutex;
use std::time::{Duration, Instant};

/// How much work one visitor may cause in [`WINDOW`]: a new mod costs a Modrinth lookup and a
/// download, so this is about 15 mods nobody checked before.
pub const PER_WINDOW: usize = 30;
pub const WINDOW: Duration = Duration::from_secs(10 * 60);

/// Who is asking. The server only listens on localhost behind Cloudflare's tunnel, which sets
/// `CF-Connecting-IP` to the visitor's address and replaces any value the visitor sent.
pub fn client(headers: &HeaderMap) -> String {
    headers
        .get("cf-connecting-ip")
        .and_then(|v| v.to_str().ok())
        .map(str::trim)
        .filter(|v| !v.is_empty())
        .unwrap_or("local")
        .to_string()
}

#[derive(Default)]
pub struct Limiter {
    seen: Mutex<HashMap<String, VecDeque<Instant>>>,
}

impl Limiter {
    /// Counts one piece of work for `client`: false when they already did [`PER_WINDOW`] in the
    /// last [`WINDOW`].
    pub fn allow(&self, client: &str) -> bool {
        self.allow_at(client, Instant::now())
    }

    fn allow_at(&self, client: &str, now: Instant) -> bool {
        let mut seen = self.seen.lock().unwrap_or_else(|e| e.into_inner());
        if seen.len() > 10_000 {
            seen.retain(|_, times| times.back().is_some_and(|t| now.duration_since(*t) < WINDOW));
        }
        let times = seen.entry(client.to_string()).or_default();
        while times.front().is_some_and(|t| now.duration_since(*t) >= WINDOW) {
            times.pop_front();
        }
        if times.len() >= PER_WINDOW {
            return false;
        }
        times.push_back(now);
        true
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn stops_after_the_limit_and_lets_through_again_later() {
        let limiter = Limiter::default();
        let start = Instant::now();
        for _ in 0..PER_WINDOW {
            assert!(limiter.allow_at("a", start));
        }
        assert!(!limiter.allow_at("a", start));
        assert!(limiter.allow_at("b", start), "another visitor has their own count");
        assert!(limiter.allow_at("a", start + WINDOW), "the window passed");
    }

    #[test]
    fn reads_the_address_cloudflare_sets() {
        let mut headers = HeaderMap::new();
        assert_eq!(client(&headers), "local");
        headers.insert("cf-connecting-ip", "203.0.113.7".parse().unwrap());
        assert_eq!(client(&headers), "203.0.113.7");
    }
}
