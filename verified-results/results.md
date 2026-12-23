# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T15:14:56.395595+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51363814237
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2a849183cff65b8df05c23132c11d5c553b6fe52 (atomic ledger/results publication)
**Ledger generation:** 5167 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00861 | 83.424 | 80.709 | +7.76% | +1.54% | 0.50x | 11.6 | 2026-12-23T15:14:52.397695+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.1886 | 81.974 | 56.133 | +6.60% | +2.17% | 2.55x | 42.2 | 2026-12-23T15:14:52.397695+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | VVV/USD | 29.727 | 64.941 | 53.363 | +0.56% | -0.68% | 3.30x | 5.7 | 2026-12-23T15:14:52.397695+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | JTO/USD | 0.1555 | 58.144 | 63.587 | +5.54% | -1.31% | 1.11x | 14.2 | 2026-12-23T15:14:52.397695+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 5 | WLFI/USD | 0.00659 | 52.546 | 35.259 | +2.49% | +0.46% | 4.24x | 30.4 | 2026-12-23T15:14:52.397695+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02237 | 38.813 | 26.987 | +0.36% | +0.27% | 2.05x | 22.4 | 2026-12-23T15:14:52.397695+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.709 | 0.00861 | +1.54% | 0.50x |
| 2 | JTO/USD | 63.587 | 0.1555 | -1.31% | 1.11x |
| 3 | RIVER/USD | 56.133 | 1.1886 | +2.17% | 2.55x |
| 4 | VVV/USD | 53.363 | 29.727 | -0.68% | 3.30x |
| 5 | WLFI/USD | 35.259 | 0.00659 | +0.46% | 4.24x |
| 6 | KAS/USD | 26.987 | 0.02237 | +0.27% | 2.05x |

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

- Persisted scans: 5167; predictions: 49941; observations: 3120619.
- Matured sampled outcomes across 1/6/24/48h: 147118; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1063 (sampled only; not a success-rate estimate).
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

**Writer:** 51363814237 · **Generation:** 5167 · **Legacy run:** 51363814237
**Main quote time:** 2026-12-23T15:14:56.395595+00:00 · **Legacy report time:** 2026-12-23T15:15:54.765046+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00861 | 83.42 | +1.54% | 0.50x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 2 | RIVER/USD | 1.1886 | 81.97 | +2.17% | 2.55x | STRONG 81/100 | VERY_HIGH 82/100 | Watch |
| 3 | VVV/USD | 29.727 | 64.94 | -0.68% | 3.30x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | JTO/USD | 0.1555 | 58.14 | -1.31% | 1.11x | WEAK 34/100 | VERY_HIGH 83/100 | Do nothing |
| 5 | WLFI/USD | 0.00659 | 52.55 | +0.46% | 4.24x | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 6 | KAS/USD ⭐ | 0.02237 | 38.81 | +0.27% | 2.05x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02237 | 33.90 | +0.18% | 1.91x | 3102 | MODERATE 57/100 | HIGH 66/100 | Watch |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
