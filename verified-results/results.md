# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T01:27:30.378957+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50564249496
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b79978e6bcb3669e1080161e2aacba1f2c115cf (atomic ledger/results publication)
**Ledger generation:** 4735 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.772 | 75.394 | 74.835 | +4.19% | +0.44% | 0.84x | 1.7 | 2026-12-20T01:27:22.266845+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1592 | 57.885 | 37.193 | +3.51% | +1.14% | 5.82x | 37.7 | 2026-12-20T01:27:22.266845+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2335 | 55.383 | 49.243 | +3.00% | -0.44% | 1.83x | 10.5 | 2026-12-20T01:27:22.266845+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.11392 | 42.495 | 26.837 | +0.49% | +0.13% | 6.90x | 23.7 | 2026-12-20T01:27:22.266845+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002916 | 36.197 | 36.489 | +0.55% | -0.38% | 1.16x | 10.3 | 2026-12-20T01:27:22.266845+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.678 | 26.507 | 33.618 | +0.89% | +0.04% | 0.27x | 7.8 | 2026-12-20T01:27:22.266845+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 74.835 | 29.772 | +0.44% | 0.84x |
| 2 | RIVER/USD | 49.243 | 1.2335 | -0.44% | 1.83x |
| 3 | PONS/USD | 37.193 | 0.1592 | +1.14% | 5.82x |
| 4 | PUMP/USD | 36.489 | 0.002916 | -0.38% | 1.16x |
| 5 | DCR/USD | 33.618 | 7.678 | +0.04% | 0.27x |
| 6 | USELESS/USD | 26.837 | 0.11392 | +0.13% | 6.90x |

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

- Persisted scans: 4735; predictions: 46659; observations: 2861181.
- Matured sampled outcomes across 1/6/24/48h: 137542; gap abstentions: 45170. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 18; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50564249496 · **Generation:** 4735 · **Legacy run:** 50564249496
**Main quote time:** 2026-12-20T01:27:30.378957+00:00 · **Legacy report time:** 2026-12-20T01:28:01.699415+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.772 | 75.39 | +0.44% | 0.84x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | PONS/USD | 0.1592 | 57.89 | +1.14% | 5.82x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 3 | RIVER/USD | 1.2335 | 55.38 | -0.44% | 1.83x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |
| 4 | USELESS/USD ⭐ | 0.11392 | 42.49 | +0.13% | 6.90x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 5 | PUMP/USD | 0.002916 | 36.20 | -0.38% | 1.16x | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | DCR/USD | 7.678 | 26.51 | +0.04% | 0.27x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.11388 | 39.04 | +0.13% | 6.90x | 4389 | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
