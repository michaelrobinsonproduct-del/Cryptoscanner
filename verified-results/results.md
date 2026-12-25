# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T05:01:13.520525+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51727806443
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db71abbc4619d96194b1b3bec7a94a1aee3a2b7d (atomic ledger/results publication)
**Ledger generation:** 5345 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03816 | 101.412 | 83.522 | +5.09% | +1.44% | 2.07x | 2.6 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 387.65 | 71.719 | 57.361 | +0.91% | -0.10% | 2.49x | 8.0 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.525 | 70.901 | 69.701 | +5.70% | -0.08% | 1.16x | 5.7 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | CC/USD | 0.08445 | 67.601 | 49.669 | +2.36% | +0.92% | 2.33x | 4.7 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1342 | 62.607 | 65.739 | +2.60% | +0.90% | 0.24x | 14.9 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | UNI/USD | 4.5183 | 47.838 | 47.509 | +1.55% | -0.11% | 1.09x | 4.9 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.66377 | 41.614 | 42.439 | +0.84% | -0.06% | 0.95x | 11.3 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | JTO/USD | 0.17029 | 39.188 | 43.376 | +2.89% | -0.03% | 0.60x | 15.8 | 2026-12-25T05:01:07.104781+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.522 | 0.03816 | +1.44% | 2.07x |
| 2 | ANTS/USD | 69.701 | 0.525 | -0.08% | 1.16x |
| 3 | ENA/USD | 65.739 | 0.1342 | +0.90% | 0.24x |
| 4 | XMR/USD | 57.361 | 387.65 | -0.10% | 2.49x |
| 5 | CC/USD | 49.669 | 0.08445 | +0.92% | 2.33x |
| 6 | UNI/USD | 47.509 | 4.5183 | -0.11% | 1.09x |
| 7 | JTO/USD | 43.376 | 0.17029 | -0.03% | 0.60x |
| 8 | DGAI/USD | 42.439 | 0.66377 | -0.06% | 0.95x |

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

- Persisted scans: 5345; predictions: 51838; observations: 3227845.
- Matured sampled outcomes across 1/6/24/48h: 154107; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51727806443 · **Generation:** 5345 · **Legacy run:** 51727806443
**Main quote time:** 2026-12-25T05:01:13.520525+00:00 · **Legacy report time:** 2026-12-25T05:01:42.762269+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03816 | 101.41 | +1.44% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD | 387.65 | 71.72 | -0.10% | 2.49x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ANTS/USD | 0.525 | 70.90 | -0.08% | 1.16x | MODERATE 45/100 | VERY_HIGH 73/100 | Watch |
| 4 | CC/USD ⭐ | 0.08445 | 67.60 | +0.92% | 2.33x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 5 | ENA/USD | 0.1342 | 62.61 | +0.90% | 0.24x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 6 | UNI/USD | 4.5183 | 47.84 | -0.11% | 1.09x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | DGAI/USD | 0.66377 | 41.61 | -0.06% | 0.95x | WEAK 21/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | JTO/USD | 0.17029 | 39.19 | -0.03% | 0.60x | WEAK 20/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03819 | 99.87 | +1.44% | 2.07x | 20162 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08445 | 74.38 | +0.92% | 2.33x | 6473 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
