#![forbid(unsafe_code)]

use std::collections::{BTreeMap, BTreeSet, VecDeque};

use crate::json::JsonValue;

pub mod json {
    use std::collections::BTreeMap;

    #[derive(Debug, Clone, PartialEq)]
    pub enum JsonValue {
        Null,
        Bool(bool),
        Int(i64),
        Float(f64),
        Str(String),
        Array(Vec<JsonValue>),
        Object(BTreeMap<String, JsonValue>),
    }

    impl JsonValue {
        pub fn as_str(&self) -> Option<&str> {
            match self {
                JsonValue::Str(s) => Some(s.as_str()),
                _ => None,
            }
        }

        pub fn as_f64(&self) -> Option<f64> {
            match self {
                JsonValue::Float(f) => Some(*f),
                JsonValue::Int(i) => Some(*i as f64),
                _ => None,
            }
        }

        pub fn as_i64(&self) -> Option<i64> {
            match self {
                JsonValue::Int(i) => Some(*i),
                JsonValue::Float(f) if f.is_finite() && f.fract() == 0.0 => Some(*f as i64),
                _ => None,
            }
        }

        pub fn as_array(&self) -> Option<&[JsonValue]> {
            match self {
                JsonValue::Array(a) => Some(a.as_slice()),
                _ => None,
            }
        }

        pub fn as_object(&self) -> Option<&BTreeMap<String, JsonValue>> {
            match self {
                JsonValue::Object(m) => Some(m),
                _ => None,
            }
        }

        pub fn to_json_string(&self) -> String {
            let mut out = String::new();
            self.write_json(&mut out);
            out
        }

        fn write_json(&self, out: &mut String) {
            match self {
                JsonValue::Null => out.push_str("null"),
                JsonValue::Bool(b) => out.push_str(if *b { "true" } else { "false" }),
                JsonValue::Int(i) => out.push_str(&format!("{i}")),
                JsonValue::Float(n) => {
                    if !n.is_finite() {
                        out.push_str("null");
                    } else if *n == 0.0 {
                        out.push_str("0.0");
                    } else {
                        let s = format!("{n}");
                        out.push_str(&s);
                        if !s.contains('.') && !s.contains('e') && !s.contains('E') {
                            out.push_str(".0");
                        }
                    }
                }
                JsonValue::Str(s) => write_escaped_str(s, out),
                JsonValue::Array(arr) => {
                    out.push('[');
                    for (i, item) in arr.iter().enumerate() {
                        if i > 0 {
                            out.push(',');
                        }
                        item.write_json(out);
                    }
                    out.push(']');
                }
                JsonValue::Object(map) => {
                    out.push('{');
                    for (i, (k, v)) in map.iter().enumerate() {
                        if i > 0 {
                            out.push(',');
                        }
                        write_escaped_str(k, out);
                        out.push(':');
                        v.write_json(out);
                    }
                    out.push('}');
                }
            }
        }
    }

    fn write_escaped_str(s: &str, out: &mut String) {
        out.push('"');
        for ch in s.chars() {
            match ch {
                '"' => out.push_str("\\\""),
                '\\' => out.push_str("\\\\"),
                '\n' => out.push_str("\\n"),
                '\r' => out.push_str("\\r"),
                '\t' => out.push_str("\\t"),
                c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
                c => out.push(c),
            }
        }
        out.push('"');
    }

    struct Parser<'a> {
        bytes: &'a [u8],
        pos: usize,
    }

    impl<'a> Parser<'a> {
        fn new(s: &'a str) -> Self {
            Self {
                bytes: s.as_bytes(),
                pos: 0,
            }
        }

        fn skip_ws(&mut self) {
            while self.pos < self.bytes.len() && self.bytes[self.pos].is_ascii_whitespace() {
                self.pos += 1;
            }
        }

        fn peek(&self) -> Option<u8> {
            self.bytes.get(self.pos).copied()
        }

        fn next(&mut self) -> Option<u8> {
            let b = self.peek()?;
            self.pos += 1;
            Some(b)
        }

        fn parse_value(&mut self) -> Result<JsonValue, String> {
            self.skip_ws();
            match self.peek() {
                Some(b'"') => self.parse_string().map(JsonValue::Str),
                Some(b'{') => self.parse_object(),
                Some(b'[') => self.parse_array(),
                Some(b't') => self.parse_literal(b"true", JsonValue::Bool(true)),
                Some(b'f') => self.parse_literal(b"false", JsonValue::Bool(false)),
                Some(b'n') => self.parse_literal(b"null", JsonValue::Null),
                Some(b'-') | Some(b'0'..=b'9') => self.parse_number(),
                Some(c) => Err(format!("Unexpected character '{}' at {}", c as char, self.pos)),
                None => Err("Unexpected end of JSON".to_string()),
            }
        }

        fn parse_literal(&mut self, lit: &[u8], val: JsonValue) -> Result<JsonValue, String> {
            if self.bytes[self.pos..].starts_with(lit) {
                self.pos += lit.len();
                Ok(val)
            } else {
                Err(format!("Invalid literal at {}", self.pos))
            }
        }

        fn parse_string(&mut self) -> Result<String, String> {
            if self.next() != Some(b'"') {
                return Err("Expected '\"'".to_string());
            }
            let mut out = String::new();
            while let Some(b) = self.next() {
                match b {
                    b'"' => return Ok(out),
                    b'\\' => match self.next() {
                        Some(b'"') => out.push('"'),
                        Some(b'\\') => out.push('\\'),
                        Some(b'/') => out.push('/'),
                        Some(b'b') => out.push('\u{0008}'),
                        Some(b'f') => out.push('\u{000c}'),
                        Some(b'n') => out.push('\n'),
                        Some(b'r') => out.push('\r'),
                        Some(b't') => out.push('\t'),
                        Some(b'u') => {
                            let hex = self.read_hex4()?;
                            if (0xD800..=0xDBFF).contains(&hex) {
                                if self.next() != Some(b'\\') || self.next() != Some(b'u') {
                                    return Err("Invalid UTF-16 surrogate pair".to_string());
                                }
                                let low = self.read_hex4()?;
                                let code = 0x10000
                                    + (((hex as u32 - 0xD800) << 10) | (low as u32 - 0xDC00));
                                let ch = char::from_u32(code).ok_or("Invalid codepoint")?;
                                out.push(ch);
                            } else {
                                let ch = char::from_u32(hex as u32).ok_or("Invalid codepoint")?;
                                out.push(ch);
                            }
                        }
                        _ => return Err("Invalid escape sequence".to_string()),
                    },
                    c if c < 0x80 => out.push(c as char),
                    _ => {
                        self.pos -= 1;
                        let rest = std::str::from_utf8(&self.bytes[self.pos..])
                            .map_err(|_| "Invalid UTF-8".to_string())?;
                        let ch = rest.chars().next().ok_or("EOF in string")?;
                        self.pos += ch.len_utf8();
                        out.push(ch);
                    }
                }
            }
            Err("Unterminated string".to_string())
        }

        fn read_hex4(&mut self) -> Result<u16, String> {
            let mut val: u16 = 0;
            for _ in 0..4 {
                let b = self.next().ok_or("Unexpected EOF in \\uXXXX")?;
                let d = match b {
                    b'0'..=b'9' => (b - b'0') as u16,
                    b'a'..=b'f' => (b - b'a' + 10) as u16,
                    b'A'..=b'F' => (b - b'A' + 10) as u16,
                    _ => return Err("Invalid hex digit".to_string()),
                };
                val = (val << 4) | d;
            }
            Ok(val)
        }

        fn parse_number(&mut self) -> Result<JsonValue, String> {
            let start = self.pos;
            if self.peek() == Some(b'-') {
                self.pos += 1;
            }
            let mut is_float = false;
            while matches!(self.peek(), Some(b'0'..=b'9')) {
                self.pos += 1;
            }
            if self.peek() == Some(b'.') {
                is_float = true;
                self.pos += 1;
                while matches!(self.peek(), Some(b'0'..=b'9')) {
                    self.pos += 1;
                }
            }
            if matches!(self.peek(), Some(b'e') | Some(b'E')) {
                is_float = true;
                self.pos += 1;
                if matches!(self.peek(), Some(b'+') | Some(b'-')) {
                    self.pos += 1;
                }
                while matches!(self.peek(), Some(b'0'..=b'9')) {
                    self.pos += 1;
                }
            }
            let s = std::str::from_utf8(&self.bytes[start..self.pos])
                .map_err(|_| "Invalid number".to_string())?;
            if is_float {
                let f: f64 = s.parse().map_err(|_| format!("Invalid float: {s}"))?;
                Ok(JsonValue::Float(f))
            } else {
                let i: i64 = s.parse().map_err(|_| format!("Invalid int: {s}"))?;
                Ok(JsonValue::Int(i))
            }
        }

        fn parse_array(&mut self) -> Result<JsonValue, String> {
            self.next();
            let mut arr = Vec::new();
            self.skip_ws();
            if self.peek() == Some(b']') {
                self.next();
                return Ok(JsonValue::Array(arr));
            }
            loop {
                arr.push(self.parse_value()?);
                self.skip_ws();
                match self.next() {
                    Some(b',') => continue,
                    Some(b']') => return Ok(JsonValue::Array(arr)),
                    _ => return Err("Expected ',' or ']' in array".to_string()),
                }
            }
        }

        fn parse_object(&mut self) -> Result<JsonValue, String> {
            self.next();
            let mut map = BTreeMap::new();
            self.skip_ws();
            if self.peek() == Some(b'}') {
                self.next();
                return Ok(JsonValue::Object(map));
            }
            loop {
                self.skip_ws();
                let key = self.parse_string()?;
                self.skip_ws();
                if self.next() != Some(b':') {
                    return Err("Expected ':' in object".to_string());
                }
                let val = self.parse_value()?;
                map.insert(key, val);
                self.skip_ws();
                match self.next() {
                    Some(b',') => continue,
                    Some(b'}') => return Ok(JsonValue::Object(map)),
                    _ => return Err("Expected ',' or '}' in object".to_string()),
                }
            }
        }
    }

    pub fn parse_json(s: &str) -> Result<JsonValue, String> {
        let mut p = Parser::new(s);
        let val = p.parse_value()?;
        p.skip_ws();
        if p.pos != p.bytes.len() {
            return Err("Trailing data after JSON value".to_string());
        }
        Ok(val)
    }
}

struct SplitMix64 {
    state: u64,
}

impl SplitMix64 {
    fn new(seed: u64) -> Self {
        Self { state: seed }
    }

    fn next_u64(&mut self) -> u64 {
        self.state = self.state.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.state;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
}

fn round4(v: f64) -> f64 {
    if v >= 0.0 {
        (v * 10000.0 + 0.5).floor() / 10000.0
    } else {
        -(((-v) * 10000.0 + 0.5).floor() / 10000.0)
    }
}

pub fn analyze_competency_aporia(
    edges: &[JsonValue],
    mastered: &[String],
    target: &str,
) -> JsonValue {
    let mut nodes: BTreeSet<String> = BTreeSet::new();
    let mut prereqs: BTreeMap<String, BTreeSet<String>> = BTreeMap::new();
    let mut dependents: BTreeMap<String, BTreeSet<String>> = BTreeMap::new();

    for e in edges {
        let Some(m) = e.as_object() else { continue };
        let pre = m.get("prereq").and_then(|v| v.as_str()).unwrap_or("").trim();
        let sk = m.get("skill").and_then(|v| v.as_str()).unwrap_or("").trim();
        if pre.is_empty() || sk.is_empty() {
            continue;
        }
        nodes.insert(pre.to_string());
        nodes.insert(sk.to_string());
        prereqs.entry(sk.to_string()).or_default().insert(pre.to_string());
        dependents.entry(pre.to_string()).or_default().insert(sk.to_string());
    }

    let mastered_set: BTreeSet<String> = mastered
        .iter()
        .map(|s| s.trim().to_string())
        .filter(|s| !s.is_empty())
        .collect();
    for m in &mastered_set {
        nodes.insert(m.clone());
    }
    let target_trim = target.trim();
    if !target_trim.is_empty() {
        nodes.insert(target_trim.to_string());
    }

    let mut in_deg: BTreeMap<String, usize> = BTreeMap::new();
    for n in &nodes {
        in_deg.insert(n.clone(), prereqs.get(n).map(|s| s.len()).unwrap_or(0));
    }
    let mut queue: VecDeque<String> = in_deg
        .iter()
        .filter(|(_, d)| **d == 0)
        .map(|(n, _)| n.clone())
        .collect();
    let mut visited_topo = 0usize;
    while let Some(cur) = queue.pop_front() {
        visited_topo += 1;
        if let Some(deps) = dependents.get(&cur) {
            for nxt in deps {
                if let Some(d) = in_deg.get_mut(nxt) {
                    *d -= 1;
                    if *d == 0 {
                        queue.push_back(nxt.clone());
                    }
                }
            }
        }
    }
    let has_cycle = visited_topo < nodes.len();

    let mut adjacent_possible: Vec<String> = Vec::new();
    for n in &nodes {
        if mastered_set.contains(n) {
            continue;
        }
        let ok = prereqs
            .get(n)
            .map(|ps| ps.iter().all(|p| mastered_set.contains(p)))
            .unwrap_or(true);
        if ok {
            adjacent_possible.push(n.clone());
        }
    }

    let mut transitive_missing: BTreeSet<String> = BTreeSet::new();
    if !target_trim.is_empty() {
        let mut q = VecDeque::new();
        let mut seen = BTreeSet::new();
        q.push_back(target_trim.to_string());
        seen.insert(target_trim.to_string());
        while let Some(cur) = q.pop_front() {
            if !mastered_set.contains(&cur) {
                transitive_missing.insert(cur.clone());
            }
            if let Some(ps) = prereqs.get(&cur) {
                for p in ps {
                    if seen.insert(p.clone()) {
                        q.push_back(p.clone());
                    }
                }
            }
        }
    } else {
        for n in &nodes {
            if !mastered_set.contains(n) {
                transitive_missing.insert(n.clone());
            }
        }
    }

    let mut unlocks: Vec<(usize, String)> = Vec::new();
    for cand in &adjacent_possible {
        let mut q = VecDeque::new();
        let mut reached = BTreeSet::new();
        q.push_back(cand.clone());
        while let Some(cur) = q.pop_front() {
            if let Some(deps) = dependents.get(&cur) {
                for nxt in deps {
                    if !mastered_set.contains(nxt) && reached.insert(nxt.clone()) {
                        q.push_back(nxt.clone());
                    }
                }
            }
        }
        unlocks.push((reached.len(), cand.clone()));
    }
    unlocks.sort_by(|a, b| b.0.cmp(&a.0).then_with(|| a.1.cmp(&b.1)));

    let high_leverage: Vec<JsonValue> = unlocks
        .into_iter()
        .map(|(cnt, sk)| {
            let mut m = BTreeMap::new();
            m.insert("skill".to_string(), JsonValue::Str(sk));
            m.insert("unlock_count".to_string(), JsonValue::Int(cnt as i64));
            JsonValue::Object(m)
        })
        .collect();

    let mut out = BTreeMap::new();
    out.insert("has_cycle".to_string(), JsonValue::Bool(has_cycle));
    out.insert("node_count".to_string(), JsonValue::Int(nodes.len() as i64));
    out.insert("mastered_count".to_string(), JsonValue::Int(mastered_set.len() as i64));
    out.insert(
        "adjacent_possible".to_string(),
        JsonValue::Array(adjacent_possible.into_iter().map(JsonValue::Str).collect()),
    );
    out.insert(
        "transitive_missing".to_string(),
        JsonValue::Array(transitive_missing.into_iter().map(JsonValue::Str).collect()),
    );
    out.insert("high_leverage_unlocks".to_string(), JsonValue::Array(high_leverage));
    JsonValue::Object(out)
}

pub fn plan_kaizen_microstep(
    skill: &str,
    days: i64,
    base_minutes: f64,
    daily_gain: f64,
) -> JsonValue {
    let n_days = days.clamp(1, 365);
    let safe_base = base_minutes.max(1.0);
    let safe_gain = daily_gain.clamp(0.001, 0.1);
    let compound_multiplier = round4((1.0 + safe_gain).powi(n_days as i32));
    let final_daily_minutes = round4((safe_base * compound_multiplier).min(90.0));
    let mut total = 0.0f64;
    for d in 0..n_days {
        let m = safe_base * (1.0 + safe_gain).powi(d as i32);
        total += m.min(90.0);
    }
    let total_invested_minutes = round4(total);

    let mut checkpoints: BTreeSet<i64> = BTreeSet::new();
    for d in [1, 7, 14, 30] {
        if d <= n_days {
            checkpoints.insert(d);
        }
    }
    checkpoints.insert(n_days);

    let milestones: Vec<JsonValue> = checkpoints
        .into_iter()
        .map(|d| {
            let mult = round4((1.0 + safe_gain).powi(d as i32));
            let mins = round4((safe_base * mult).min(90.0));
            let mut m = BTreeMap::new();
            m.insert("day".to_string(), JsonValue::Int(d));
            m.insert("multiplier".to_string(), JsonValue::Float(mult));
            m.insert("minutes".to_string(), JsonValue::Float(mins));
            JsonValue::Object(m)
        })
        .collect();

    let mut out = BTreeMap::new();
    out.insert("skill".to_string(), JsonValue::Str(skill.to_string()));
    out.insert("days".to_string(), JsonValue::Int(n_days));
    out.insert("daily_gain".to_string(), JsonValue::Float(round4(safe_gain)));
    out.insert("compound_multiplier".to_string(), JsonValue::Float(compound_multiplier));
    out.insert("final_daily_minutes".to_string(), JsonValue::Float(final_daily_minutes));
    out.insert(
        "total_invested_minutes".to_string(),
        JsonValue::Float(total_invested_minutes),
    );
    out.insert("milestones".to_string(), JsonValue::Array(milestones));
    JsonValue::Object(out)
}

pub fn generate_kawashima_drill(
    seed: u64,
    count: i64,
    answers: &[i64],
    elapsed_seconds: f64,
) -> JsonValue {
    let n = count.clamp(1, 50) as usize;
    let mut rng = SplitMix64::new(seed);
    let mut problems: Vec<JsonValue> = Vec::with_capacity(n);
    let mut expected_vals: Vec<i64> = Vec::with_capacity(n);

    for idx in 0..n {
        let op_idx = (rng.next_u64() % 3) as usize;
        let (a, b, op, ans) = match op_idx {
            0 => {
                let x = 2 + (rng.next_u64() % 28) as i64;
                let y = 2 + (rng.next_u64() % 28) as i64;
                (x, y, "+", x + y)
            }
            1 => {
                let x = 10 + (rng.next_u64() % 30) as i64;
                let y = 2 + (rng.next_u64() % (x as u64 - 1)) as i64;
                (x, y, "-", x - y)
            }
            _ => {
                let x = 2 + (rng.next_u64() % 11) as i64;
                let y = 2 + (rng.next_u64() % 11) as i64;
                (x, y, "*", x * y)
            }
        };
        expected_vals.push(ans);
        let mut p = BTreeMap::new();
        p.insert("index".to_string(), JsonValue::Int(idx as i64));
        p.insert("prompt".to_string(), JsonValue::Str(format!("{a} {op} {b}")));
        p.insert("expected".to_string(), JsonValue::Int(ans));
        problems.push(JsonValue::Object(p));
    }

    let answered_count = answers.len().min(n);
    let mut correct_count = 0usize;
    for i in 0..answered_count {
        if answers[i] == expected_vals[i] {
            correct_count += 1;
        }
    }
    let accuracy = if answered_count == 0 {
        0.0
    } else {
        round4((correct_count as f64) / (n as f64))
    };
    let safe_elapsed = elapsed_seconds.max(1.0);
    let throughput_per_min = round4(((answered_count as f64) / safe_elapsed) * 60.0);
    let readiness = if answered_count > 0 && accuracy >= 0.85 {
        "primed"
    } else {
        "warming_up"
    };

    let mut out = BTreeMap::new();
    out.insert("seed".to_string(), JsonValue::Int(seed as i64));
    out.insert("count".to_string(), JsonValue::Int(n as i64));
    out.insert("problems".to_string(), JsonValue::Array(problems));
    out.insert("answered_count".to_string(), JsonValue::Int(answered_count as i64));
    out.insert("correct_count".to_string(), JsonValue::Int(correct_count as i64));
    out.insert("accuracy".to_string(), JsonValue::Float(accuracy));
    out.insert("throughput_per_min".to_string(), JsonValue::Float(throughput_per_min));
    out.insert("prefrontal_readiness".to_string(), JsonValue::Str(readiness.to_string()));
    JsonValue::Object(out)
}

pub fn ok_response(result: JsonValue) -> JsonValue {
    let mut m = BTreeMap::new();
    m.insert("ok".to_string(), JsonValue::Bool(true));
    m.insert("result".to_string(), result);
    JsonValue::Object(m)
}

pub fn err_response(msg: &str) -> JsonValue {
    let mut m = BTreeMap::new();
    m.insert("ok".to_string(), JsonValue::Bool(false));
    m.insert("error".to_string(), JsonValue::Str(msg.to_string()));
    JsonValue::Object(m)
}

pub fn dispatch_request(req: &JsonValue) -> JsonValue {
    let Some(map) = req.as_object() else {
        return err_response("Request must be a JSON object");
    };
    let op = map.get("op").and_then(|v| v.as_str()).unwrap_or("");
    let payload = map.get("payload").and_then(|v| v.as_object());

    match op {
        "ping" => {
            let mut res = BTreeMap::new();
            res.insert("worker".to_string(), JsonValue::Str("aporia-dag-worker".to_string()));
            res.insert("version".to_string(), JsonValue::Str(env!("CARGO_PKG_VERSION").to_string()));
            res.insert("forbid_unsafe".to_string(), JsonValue::Bool(true));
            ok_response(JsonValue::Object(res))
        }
        "analyze_competency_aporia" => {
            let edges = payload
                .and_then(|p| p.get("edges"))
                .and_then(|v| v.as_array())
                .unwrap_or(&[]);
            let mastered: Vec<String> = payload
                .and_then(|p| p.get("mastered"))
                .and_then(|v| v.as_array())
                .unwrap_or(&[])
                .iter()
                .filter_map(|v| v.as_str().map(String::from))
                .collect();
            let target = payload
                .and_then(|p| p.get("target"))
                .and_then(|v| v.as_str())
                .unwrap_or("");
            ok_response(analyze_competency_aporia(edges, &mastered, target))
        }
        "plan_kaizen_microstep" => {
            let skill = payload
                .and_then(|p| p.get("skill"))
                .and_then(|v| v.as_str())
                .unwrap_or("practice");
            let days = payload.and_then(|p| p.get("days")).and_then(|v| v.as_i64()).unwrap_or(30);
            let base = payload.and_then(|p| p.get("base_minutes")).and_then(|v| v.as_f64()).unwrap_or(5.0);
            let gain = payload.and_then(|p| p.get("daily_gain")).and_then(|v| v.as_f64()).unwrap_or(0.01);
            ok_response(plan_kaizen_microstep(skill, days, base, gain))
        }
        "generate_kawashima_drill" => {
            let seed = payload.and_then(|p| p.get("seed")).and_then(|v| v.as_i64()).unwrap_or(42).max(0) as u64;
            let count = payload.and_then(|p| p.get("count")).and_then(|v| v.as_i64()).unwrap_or(12);
            let answers: Vec<i64> = payload
                .and_then(|p| p.get("answers"))
                .and_then(|v| v.as_array())
                .unwrap_or(&[])
                .iter()
                .filter_map(|v| v.as_i64())
                .collect();
            let elapsed = payload.and_then(|p| p.get("elapsed_seconds")).and_then(|v| v.as_f64()).unwrap_or(60.0);
            ok_response(generate_kawashima_drill(seed, count, &answers, elapsed))
        }
        _ => err_response(&format!("Unknown op '{op}'")),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_aporia_dag_and_kaizen_and_kawashima() {
        let mut e1 = BTreeMap::new();
        e1.insert("prereq".to_string(), JsonValue::Str("algebra".to_string()));
        e1.insert("skill".to_string(), JsonValue::Str("calculus".to_string()));
        let mut e2 = BTreeMap::new();
        e2.insert("prereq".to_string(), JsonValue::Str("calculus".to_string()));
        e2.insert("skill".to_string(), JsonValue::Str("ml".to_string()));

        let res = analyze_competency_aporia(&[JsonValue::Object(e1), JsonValue::Object(e2)], &["algebra".to_string()], "ml");
        let obj = res.as_object().unwrap();
        assert_eq!(obj["has_cycle"], JsonValue::Bool(false));
        assert_eq!(
            obj["adjacent_possible"].as_array().unwrap()[0].as_str(),
            Some("calculus")
        );

        let kz = plan_kaizen_microstep("rust", 30, 5.0, 0.01);
        assert!(kz.as_object().unwrap()["compound_multiplier"].as_f64().unwrap() > 1.3);

        let kw = generate_kawashima_drill(42, 4, &[], 60.0);
        assert_eq!(kw.as_object().unwrap()["problems"].as_array().unwrap().len(), 4);
    }
}
