# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T15:10:59.058024+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51804162011
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c53a45d2529a33d2a6d59e5bb4804a53a5450e4e (atomic ledger/results publication)
**Ledger generation:** 5388 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.71069 | 85.551 | 83.294 | +7.97% | +0.47% | 0.99x | 10.6 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | MODERATE 68/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03787 | 66.540 | 67.621 | +4.30% | -0.79% | 1.28x | 2.6 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1569.98 | 53.438 | 58.624 | +0.61% | -0.75% | 0.86x | 1.3 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.100156 | 53.246 | 56.432 | +4.49% | +0.90% | 0.23x | 21.3 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.08401 | 42.399 | 50.453 | +1.83% | -0.92% | 0.65x | 2.4 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CRV/USD | 0.13767 | 34.532 | 40.884 | +2.36% | -0.98% | 0.85x | 17.5 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5644 | 29.156 | 42.594 | +0.97% | -1.16% | 0.23x | 1.8 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | TIA/USD | 0.245 | 14.757 | 26.630 | +0.82% | -0.73% | 0.18x | 20.4 | 2026-12-25T15:10:50.605885+00:00 | Not calibrated | WEAK 2/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 83.294 | 0.71069 | +0.47% | 0.99x |
| 2 | NIGHT/USD | 67.621 | 0.03787 | -0.79% | 1.28x |
| 3 | ETH/USD | 58.624 | 1569.98 | -0.75% | 0.86x |
| 4 | CAP/USD | 56.432 | 0.100156 | +0.90% | 0.23x |
| 5 | CC/USD | 50.453 | 0.08401 | -0.92% | 0.65x |
| 6 | DOT/USD | 42.594 | 0.5644 | -1.16% | 0.23x |
| 7 | CRV/USD | 40.884 | 0.13767 | -0.98% | 0.85x |
| 8 | TIA/USD | 26.630 | 0.245 | -0.73% | 0.18x |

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

- Persisted scans: 5388; predictions: 52350; observations: 3253774.
- Matured sampled outcomes across 1/6/24/48h: 155897; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51804162011 · **Generation:** 5388 · **Legacy run:** 51804162011
**Main quote time:** 2026-12-25T15:10:59.058024+00:00 · **Legacy report time:** 2026-12-25T15:11:26.166925+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.71069 | 85.55 | +0.47% | 0.99x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD | 0.03787 | 66.54 | -0.79% | 1.28x | WEAK 43/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1569.98 | 53.44 | -0.75% | 0.86x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 4 | CAP/USD | 0.100156 | 53.25 | +0.90% | 0.23x | MODERATE 47/100 | EXTREME 87/100 | Do nothing |
| 5 | CC/USD | 0.08401 | 42.40 | -0.92% | 0.65x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CRV/USD | 0.13767 | 34.53 | -0.98% | 0.85x | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | DOT/USD | 0.5644 | 29.16 | -1.16% | 0.23x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | TIA/USD | 0.245 | 14.76 | -0.73% | 0.18x | WEAK 2/100 | EXTREME 100/100 | Do nothing |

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
