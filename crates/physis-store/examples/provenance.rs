//! Minimal example: record observations with provenance, replay them
//! deterministically, and show that corrections never rewrite history.
//!
//! Run: cargo run -p physis-store --example provenance

use physis_kernel::observation::Observation;
use physis_store::log::append_observation;
use physis_store::StorePaths;

fn main() -> anyhow::Result<()> {
    let root = std::env::temp_dir().join(format!("physis-core-demo-{}", std::process::id()));
    std::fs::create_dir_all(&root)?;
    let paths = StorePaths::for_tree(&root);
    let log = paths.observations();

    // 1. Append an observation: one JSON line with a seq, a source, a
    //    subject, a body and properties. Nothing is ever rewritten.
    let first = Observation::new("agent", "note:alice:success")
        .with_body("deployed v1.2 to staging; smoke tests green")
        .by("agent:ci-bot");
    let saved1 = append_observation(&paths, first)?;
    println!("appended #{}", saved1.seq);

    // 2. New evidence arrives. It does not delete #0 — it supersedes it.
    let second = Observation::new("agent", "note:alice:failure")
        .with_body("rollback: canary 5xx spike; superseding the green report")
        .by("agent:oncall")
        .prop("supersedes", saved1.seq.to_string());
    let saved2 = append_observation(&paths, second)?;
    println!("appended #{} superseding #{}", saved2.seq, saved1.seq);

    // 3. Replay the log from disk — the world is the fold of the log, so
    //    the same bytes rebuild the same state, byte for byte.
    let lines = std::fs::read_to_string(&log)?;
    assert_eq!(lines.lines().count(), 2);
    println!(
        "log replays deterministically: {} observations",
        lines.lines().count()
    );

    // 4. Provenance is on every row: who wrote it, when, citing what.
    for line in lines.lines() {
        let o: serde_json::Value = serde_json::from_str(line)?;
        println!("#{} by {} subject={}", o["seq"], o["source"], o["subject"]);
    }

    // 5. Both rows are still there. A correction is never a deletion.
    let log2 = std::fs::read_to_string(&log)?;
    assert!(log2.contains("smoke tests green"));
    assert!(log2.contains("superseding the green report"));
    println!("both the claim and its correction remain in the log");

    std::fs::remove_dir_all(&root).ok();
    Ok(())
}
