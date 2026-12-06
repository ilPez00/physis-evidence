# Context Briefing

**Task:** How does physis.remember validate its arguments and what does it return?

## Key Symbols

### `physis` (field)

- **ID:** `main-src5/apps/physis-overlay/src/main.rs::Cli.physis`
- **File:** `main-src5/apps/physis-overlay/src/main.rs:86`

### `physis` (field)

- **ID:** `main-src5/apps/physis-overlay/src/main.rs::OverlayApp.physis`
- **File:** `main-src5/apps/physis-overlay/src/main.rs:239`

### `validate` (function)

- **ID:** `main-src5/crates/physis-cognition/src/cogprim.rs::validate`
- **File:** `main-src5/crates/physis-cognition/src/cogprim.rs:1257`
- **Signature:** `fn validate(def: &CogPrimitive, known: &[String]) -> Result<(), String>`

```rust
pub fn validate(def: &CogPrimitive, known: &[String]) -> Result<(), String> {
    if def.id.is_empty() {
        return Err("primitive id is empty".into());
    }
    if !is_valid_id(&def.id) {
        return Err(format!(
            "primitive id `{}` is not a valid dotted-snake_case identifier",
            def.id
        ));
    }
    if def.name.is_empty() {
        return Err(format!("primitive `{}` has empty name", def.id));
    }
    if def.description.is_empty() {
        return Err(format!("primitive `{}` has empty description", def.id));
    }
    if def.implementation.is_graph() && def.inputs.is_empty() {
        return Err(format!(
            "primitive `{}` ({}-graph) requires at least one input port",
            def.id,
            match def.implementation {
                Implementation::GraphReverse { .. } => "GraphReverse",
                Implementation::GraphForward { .. } => "GraphForward",
                Implementation::GraphQuery { .. } => "GraphQuery",
                _ => unreachable!(),
            }
        ));
    }
    for dep in &def.dependencies {
        if !known.contains(dep) {
            return Err(format!(
                "primitive `{}` depends on unknown primitive `{}`",
                def.id, dep
            ));
        }
    }
    Ok(())
}
```

### `validate` (function)

- **ID:** `main-src5/apps/physis-cli/src/cmd_declare.rs::validate`
- **File:** `main-src5/apps/physis-cli/src/cmd_declare.rs:35`
- **Signature:** `fn validate( source: &str, predicate: &str, target: &str, valid_from: Option<&str>, valid_until: Option<&str>, actor: Option<&str>, ) -> Result<Declaration, String>`

```rust
pub fn validate(
    source: &str,
    predicate: &str,
    target: &str,
    valid_from: Option<&str>,
    valid_until: Option<&str>,
    actor: Option<&str>,
) -> Result<Declaration, String> {
    let predicate = RelationType::parse(predicate).ok_or_else(|| {
        format!("unknown predicate: {predicate} (not in the measured vocabulary)")
    })?;
    for (role, id) in [("source", source), ("target", target)] {
        if id.is_empty() {
            return Err(format!("{role} id is empty"));
        }
        if id.contains('|') {
            return Err(format!(
                "{role} id contains '|', which the rel| grammar cannot carry: {id}"
            ));
        }
    }
    for (flag, raw) in [("--valid-from", valid_from), ("--valid-until", valid_until)] {
        if let Some(raw) = raw {
            chrono::DateTime::parse_from_rfc3339(raw)
                .map_err(|_| format!("{flag} is not an RFC 3339 timestamp: {raw}"))?;
        }
    }
    Ok(Declaration {
        source: source.to_string(),
        predicate,
        target: target.to_string(),
        valid_from: valid_from.map(str::to_string),
        valid_until: valid_until.map(str::to_string),
        actor: actor.map(str::to_string),
    })
}
```

### `remember` (method)

- **ID:** `main-src5/crates/physis-runtime/src/dialogue.rs::ChatSession.remember`
- **File:** `main-src5/crates/physis-runtime/src/dialogue.rs:674`
- **Signature:** `fn remember(&mut self, id: &str)`

```rust
    fn remember(&mut self, id: &str) {
        self.last_entities.retain(|e| e != id);
        self.last_entities.push(id.to_string());
        if self.last_entities.len() > MAX_CONTEXT {
            self.last_entities.remove(0);
        }
    }
```

### `validate` (method)

- **ID:** `main-src5/crates/physis-cognition/src/reflex.rs::ReflexTree.validate`
- **File:** `main-src5/crates/physis-cognition/src/reflex.rs:887`
- **Signature:** `fn validate( &mut self, procedure_id: &str, cases: &[Case], world: &dyn WorldView, ) -> Result<(), Verification>`

### `ImpasseReturn` (type)

- **ID:** `main-src5/crates/physis-cognition/src/mechanism.rs::ImpasseReturn`
- **File:** `main-src5/crates/physis-cognition/src/mechanism.rs:2227`

### `validate` (function)

- **ID:** `main-src5/crates/physis-agent/src/harness_surface.rs::validate`
- **File:** `main-src5/crates/physis-agent/src/harness_surface.rs:386`
- **Signature:** `fn validate( surface: &SurfaceSpec, tree: &Tree, allow_subagents: bool, always_on_max: Option<usize>, reserved_scripts: Option<&BTreeSet<String>>, ) -> Result<ValidateCensus, String>`

## Files to Edit

- `main-src5/apps/physis-cli/src/cmd_declare.rs`
- `main-src5/apps/physis-overlay/src/main.rs`
- `main-src5/crates/physis-agent/src/harness_surface.rs`
- `main-src5/crates/physis-cognition/src/cogprim.rs`
- `main-src5/crates/physis-cognition/src/mechanism.rs`
- `main-src5/crates/physis-cognition/src/reflex.rs`
- `main-src5/crates/physis-runtime/src/dialogue.rs`

---
*Generated by `gortex export_context`*

