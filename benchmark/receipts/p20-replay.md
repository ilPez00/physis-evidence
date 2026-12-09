# P20 replay receipt — the first eligible series, real fx data

Date: 2026-12-09 · world: air scratch store /tmp/p20-world (fresh) · subject: `ext:ecb-fx:fx:EUR:USD` · source: frankfurter.dev range 2026-11-10..2026-12-09, fetched once, 21 dated rows, 0 refused.

## Ground truth (written before the projector ran)

The hold-out IS the log's own held-out rows — the actuals below are the ingested observations for those source dates, not a forecast target invented for the run:

| date | actual rate |
|---|---|
| 2026-12-02 | 1.0856 |
| 2026-12-03 | 1.0827 |
| 2026-12-04 | 1.0801 |
| 2026-12-07 | 1.0865 |
| 2026-12-08 | 1.0846 |

## The run

```
replay: rate series on ext:ecb-fx:fx:EUR:USD (21 point(s), hold-out k=5, eps=0.004, window=5)
hold-out dates: 2026-12-02, 2026-12-03, 2026-12-04, 2026-12-07, 2026-12-08
  learned 2026-12-02  predicted 1.089250  actual 1.085600  |err| 0.003650 HIT  basis [5 seqs]
  steady 2026-12-02  predicted 1.090700  actual 1.085600  |err| 0.005100  basis [0 seqs]
  learned 2026-12-03  predicted 1.083140  actual 1.082700  |err| 0.000440 HIT  basis [5 seqs]
  steady 2026-12-03  predicted 1.085600  actual 1.082700  |err| 0.002900 HIT  basis [0 seqs]
  learned 2026-12-04  predicted 1.079880  actual 1.080100  |err| 0.000220 HIT  basis [5 seqs]
  steady 2026-12-04  predicted 1.082700  actual 1.080100  |err| 0.002600 HIT  basis [0 seqs]
  learned 2026-12-07  predicted 1.077720  actual 1.086500  |err| 0.008780  basis [5 seqs]
  steady 2026-12-07  predicted 1.080100  actual 1.086500  |err| 0.006400  basis [0 seqs]
  learned 2026-12-08  predicted 1.080950  actual 1.084600  |err| 0.003650 HIT  basis [5 seqs]
  steady 2026-12-08  predicted 1.086500  actual 1.084600  |err| 0.001900 HIT  basis [0 seqs]
gate holds: the learned projector hit 4 of 5 scored step(s) within eps=0.004 against steady-state's 3 of 5 — and every step is PREDICTED, unverified until a measured after-state lands
```

## Reading

- The learned projector (least-squares line over the last 5 conditioning rows) beat the steady-state referee 4/5 vs 3/5 within eps=0.004 on the December tail — the packet's gate 2 holds on the first eligible real series.
- Every step is labelled and cites its basis (the 5 conditioning seqs); the referee row cites none because it holds the last value.
- The negative control (an impossible jump in the conditioning basis → per-step abstention, never confident extrapolation) is a unit gate: `crates/physis-connectors/tests/replay_gates.rs`, green.
- The scorer conditions on source dates, not log order (unit gate 1: a reversed log produces the identical replay).
- Nothing here forecasts the future: the verdict line itself says PREDICTED, unverified until a measured after-state lands.
