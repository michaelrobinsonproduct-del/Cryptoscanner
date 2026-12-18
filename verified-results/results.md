# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T07:29:49.369948+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50247171160
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cfae39c6dbc75015b6426e52bc197bd0fc6808a0 (atomic ledger/results publication)
**Ledger generation:** 4568 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00862 | 100.510 | 90.135 | +8.16% | -0.92% | 4.28x | 11.6 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.267 | 74.083 | 64.693 | +1.67% | -0.15% | 2.01x | 4.0 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0459278 | 71.467 | 56.635 | +0.66% | -0.03% | 4.00x | 1.6 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.127393 | 65.806 | 50.578 | +0.34% | +0.05% | 3.87x | 4.9 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.59632 | 65.569 | 67.675 | +1.97% | -0.13% | 0.86x | 2.3 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10297 | 62.999 | 56.863 | +0.89% | -0.16% | 1.69x | 8.8 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.76e-06 | 62.581 | 47.736 | +0.27% | -0.03% | 2.50x | 2.7 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 63.89 | 61.620 | 68.888 | +2.21% | +0.25% | 0.15x | 3.1 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5775 | 59.825 | 45.258 | +1.39% | -0.09% | 14.60x | 3.5 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | GENIUS/USD | 0.2969 | 56.620 | 53.507 | +4.21% | +0.44% | 1.09x | 13.5 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 11 | UNI/USD | 3.9909 | 55.101 | 40.201 | +0.43% | -0.02% | 6.08x | 3.8 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | CC/USD | 0.0741 | 44.412 | 46.233 | +1.24% | -0.08% | 0.86x | 4.1 | 2026-12-18T07:29:40.159318+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.135 | 0.00862 | -0.92% | 4.28x |
| 2 | HYPE/USD | 68.888 | 63.89 | +0.25% | 0.15x |
| 3 | LINK/USD | 67.675 | 7.59632 | -0.13% | 0.86x |
| 4 | NEAR/USD | 64.693 | 2.267 | -0.15% | 2.01x |
| 5 | ALGO/USD | 56.863 | 0.10297 | -0.16% | 1.69x |
| 6 | XDG/USD | 56.635 | 0.0459278 | -0.03% | 4.00x |
| 7 | GENIUS/USD | 53.507 | 0.2969 | +0.44% | 1.09x |
| 8 | ADA/USD | 50.578 | 0.127393 | +0.05% | 3.87x |
| 9 | PEPE/USD | 47.736 | 3.76e-06 | -0.03% | 2.50x |
| 10 | CC/USD | 46.233 | 0.0741 | -0.08% | 0.86x |
| 11 | DOT/USD | 45.258 | 0.5775 | -0.09% | 14.60x |
| 12 | UNI/USD | 40.201 | 3.9909 | -0.02% | 6.08x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 4568; predictions: 44685; observations: 2760731.
- Matured sampled outcomes across 1/6/24/48h: 133448; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50247171160 · **Generation:** 4568 · **Legacy run:** 50247171160
**Main quote time:** 2026-12-18T07:29:49.369948+00:00 · **Legacy report time:** 2026-12-18T07:30:22.123668+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00862 | 100.51 | -0.92% | 4.28x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD | 2.267 | 74.08 | -0.15% | 2.01x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0459278 | 71.47 | -0.03% | 4.00x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD | 0.127393 | 65.81 | +0.05% | 3.87x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.59632 | 65.57 | -0.13% | 0.86x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | ALGO/USD | 0.10297 | 63.00 | -0.16% | 1.69x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.76e-06 | 62.58 | -0.03% | 2.50x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 63.89 | 61.62 | +0.25% | 0.15x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | DOT/USD | 0.5775 | 59.83 | -0.09% | 14.60x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | GENIUS/USD | 0.2969 | 56.62 | +0.44% | 1.09x | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |
| 11 | UNI/USD | 3.9909 | 55.10 | -0.02% | 6.08x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | CC/USD | 0.0741 | 44.41 | -0.08% | 0.86x | WEAK 27/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
