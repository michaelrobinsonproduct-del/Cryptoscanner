# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T22:58:35.971560+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50919331203
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fcd1c55924b86b6436c4c2f860d2e71271153c3b (atomic ledger/results publication)
**Ledger generation:** 4936 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDP/USD | 0.013185 | 75.654 | 56.087 | +8.83% | +0.91% | 2.64x | 40.3 | 2026-12-21T22:58:31.214699+00:00 | Not calibrated | STRONG 78/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | FUN/USD | 0.0086 | 64.665 | 70.165 | +7.23% | -0.46% | 0.68x | 11.6 | 2026-12-21T22:58:31.214699+00:00 | Not calibrated | WEAK 32/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.0787 | 54.666 | 57.151 | +3.40% | +0.06% | 0.72x | 1.3 | 2026-12-21T22:58:31.214699+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | CAP/USD | 0.093607 | 50.401 | 45.146 | +2.04% | +0.16% | 1.45x | 0.1 | 2026-12-21T22:58:31.214699+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |
| 5 | AUD/USD | 0.6493 | 37.567 | 43.811 | +0.45% | +0.00% | 0.37x | 2.0 | 2026-12-21T22:58:31.214699+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.165 | 0.0086 | -0.46% | 0.68x |
| 2 | CC/USD | 57.151 | 0.0787 | +0.06% | 0.72x |
| 3 | XDP/USD | 56.087 | 0.013185 | +0.91% | 2.64x |
| 4 | CAP/USD | 45.146 | 0.093607 | +0.16% | 1.45x |
| 5 | AUD/USD | 43.811 | 0.6493 | +0.00% | 0.37x |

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

- Persisted scans: 4936; predictions: 48113; observations: 2982460.
- Matured sampled outcomes across 1/6/24/48h: 141550; gap abstentions: 48380. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50919331203 · **Generation:** 4936 · **Legacy run:** 50919331203
**Main quote time:** 2026-12-21T22:58:35.971560+00:00 · **Legacy report time:** 2026-12-21T22:59:22.237666+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDP/USD ⭐ | 0.013185 | 75.65 | +0.91% | 2.64x | STRONG 88/100 | EXTREME 89/100 | Do nothing |
| 2 | FUN/USD | 0.0086 | 64.67 | -0.46% | 0.68x | WEAK 32/100 | EXTREME 94/100 | Do nothing |
| 3 | CC/USD | 0.0787 | 54.67 | +0.06% | 0.72x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 4 | CAP/USD ⭐ | 0.093607 | 50.40 | +0.16% | 1.45x | STRONG 70/100 | HIGH 67/100 | Watch |
| 5 | AUD/USD | 0.6493 | 37.57 | +0.00% | 0.37x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDP/USD ⭐ | 0.013185 | 65.66 | +0.91% | 2.64x | 914 | STRONG 83/100 | EXTREME 89/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.093636 | 63.36 | +0.16% | 1.45x | 2513 | STRONG 77/100 | HIGH 67/100 | Watch |
| 3 | PROS/USD | 0.6683 | 36.83 | +0.27% | 2.38x | 5045 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XDP/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
