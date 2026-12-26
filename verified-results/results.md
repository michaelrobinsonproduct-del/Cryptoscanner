# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T05:41:16.338733+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51903661542
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7559dca2b6fedf9f0e39a65acc7ec01f762265f7 (atomic ledger/results publication)
**Ledger generation:** 5445 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.2687 | 66.245 | 48.700 | +0.53% | +0.51% | 3.88x | 4.4 | 2026-12-26T05:41:12.698262+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.08961 | 50.581 | 43.873 | +1.01% | +0.58% | 1.38x | 7.8 | 2026-12-26T05:41:12.698262+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 3 | CAP/USD | 0.107366 | 39.505 | 47.989 | +2.47% | +0.27% | 0.02x | 16.5 | 2026-12-26T05:41:12.698262+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DCR/USD | 7.65 | 38.470 | 22.484 | +0.59% | +0.20% | 3.31x | 25.0 | 2026-12-26T05:41:12.698262+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 48.700 | 2.2687 | +0.51% | 3.88x |
| 2 | CAP/USD | 47.989 | 0.107366 | +0.27% | 0.02x |
| 3 | CC/USD | 43.873 | 0.08961 | +0.58% | 1.38x |
| 4 | DCR/USD | 22.484 | 7.65 | +0.20% | 3.31x |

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

- Persisted scans: 5445; predictions: 52897; observations: 3288145.
- Matured sampled outcomes across 1/6/24/48h: 158580; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51903661542 · **Generation:** 5445 · **Legacy run:** 51903661542
**Main quote time:** 2026-12-26T05:41:16.338733+00:00 · **Legacy report time:** 2026-12-26T05:41:44.605449+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2687 | 66.24 | +0.51% | 3.88x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08961 | 50.58 | +0.58% | 1.38x | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | CAP/USD | 0.107366 | 39.50 | +0.27% | 0.02x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | DCR/USD ⭐ | 7.65 | 38.47 | +0.20% | 3.31x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2697 | 52.25 | +0.51% | 3.88x | 8600 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.08958 | 45.04 | +0.58% | 1.38x | 10649 | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | DCR/USD ⭐ | 7.65 | 34.42 | +0.20% | 3.31x | 2187 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NEAR/USD, CC/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
