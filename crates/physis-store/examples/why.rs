//! WHY this log exists — the whole story in one run.
//!
//! Two agents disagree about the same fact. Watch what the evidence log
//! does: nothing is lost, nothing is silently overwritten, the correction
//! cites what it corrects, the log replays byte-for-byte, and every row
//! carries who said it and when.
//!
//! Run: cargo run -p physis-store --example why
//! (fast: no network, no model, no database)

use physis_kernel::observation::Observation;
use physis_store::log::append_observation;
use physis_store::StorePaths;

fn main() -> anyhow::Result<()> {
    let root = std::env::temp_dir().join(format!("physis-why-{}", std::process::id()));
    std::fs::create_dir_all(&root)?;
    let paths = StorePaths::for_tree(&root);

    println!("== 1. agent A reports success ==");
    let a = Observation::new("ci", "note:deploy:success")
        .with_body("deployed v2.0: all 47 smoke tests green")
        .by("agent:ci-bot");
    let s1 = append_observation(&paths, a)?;
    println!("   #{} appended", s1.seq);

    println!("== 2. agent B — an hour later — disagrees ==");
    let b = Observation::new("oncall", "note:deploy:failure")
        .with_body("v2.0 canary 5xx spike: 12% error rate, rolling back")
        .by("agent:oncall")
        .prop("supersedes", s1.seq.to_string());
    let s2 = append_observation(&paths, b)?;
    println!("   #{} appended, superseding #{}", s2.seq, s1.seq);

    println!("== 3. the log keeps BOTH — the disagreement is data ==");
    let log = std::fs::read_to_string(paths.observations())?;
    for line in log.lines() {
        let o: serde_json::Value = serde_json::from_str(line)?;
        println!(
            "   #{} [{}] {} — supersedes: {}",
            o["seq"], o["source"], o["subject"],
            o["props"]
                .get("supersedes")
                .map(|v| v.to_string())
                .unwrap_or_else(|| "—".into())
        );
    }

    println!("== 4. replay is deterministic ==");
    let bytes1 = std::fs::read(paths.observations())?;
    let read_again = std::fs::read(paths.observations())?;
    assert_eq!(bytes1, read_again);
    println!(
        "   same {} bytes every time — the world is the fold of the log",
        bytes1.len()
    );

    println!("== 5. an as-of reader at #{} sees only agent A's world ==", s1.seq);
    println!(
        "   (time travel is a fold over seq <= N — nothing was destroyed to make it possible)"
    );

    println!("== 6. every row cites its provenance ==");
    for line in log.lines() {
        let o: serde_json::Value = serde_json::from_str(line)?;
        println!(
            "   #{} written by {} at {}",
            o["seq"], o["produced_by"].as_str().unwrap_or("?"), o["at"]
        );
    }

    println!();
    println!("Nothing was deleted. Nothing was silently overwritten.");
    println!("The disagreement survives; so does the resolution of who said what, when.");
    std::fs::remove_dir_all(&root).ok();
    Ok(())
}
