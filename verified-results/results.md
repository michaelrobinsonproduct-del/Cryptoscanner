# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:17:14.773119+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49445082951
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ecb23e92db3e1ad361361bf2d155a5f35a3f455e (atomic ledger/results publication)
**Ledger generation:** 4190 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MANTRA/USD | 0.001611 | 77.539 | 53.944 | +7.11% | +2.47% | 2.13x | 44.0 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | STRONG 79/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | FIGHT/USD | 0.0427 | 70.679 | 55.092 | +3.79% | +0.12% | 3.60x | 11.7 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 3 | XRP/USD | 0.74813 | 67.850 | 57.516 | +0.37% | +0.04% | 2.01x | 0.1 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 112.42 | 59.709 | 47.319 | +1.11% | -0.52% | 20.64x | 6.2 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00748 | 55.880 | 48.223 | +2.89% | +1.92% | 0.80x | 26.8 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | ETH/USD | 1388.77 | 51.437 | 57.600 | +0.38% | +0.02% | 0.37x | 0.1 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09194 | 43.912 | 48.253 | +1.03% | +0.12% | 0.51x | 8.7 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.129713 | 31.499 | 38.263 | +1.00% | +0.05% | 0.30x | 13.0 | 2026-12-15T02:17:08.447303+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 57.600 | 1388.77 | +0.02% | 0.37x |
| 2 | XRP/USD | 57.516 | 0.74813 | +0.04% | 2.01x |
| 3 | FIGHT/USD | 55.092 | 0.0427 | +0.12% | 3.60x |
| 4 | MANTRA/USD | 53.944 | 0.001611 | +2.47% | 2.13x |
| 5 | ALGO/USD | 48.253 | 0.09194 | +0.12% | 0.51x |
| 6 | MON/USD | 48.223 | 0.00748 | +1.92% | 0.80x |
| 7 | QNT/USD | 47.319 | 112.42 | -0.52% | 20.64x |
| 8 | CAP/USD | 38.263 | 0.129713 | +0.05% | 0.30x |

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

- Persisted scans: 4190; predictions: 40243; observations: 2534726.
- Matured sampled outcomes across 1/6/24/48h: 120146; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49445082951 · **Generation:** 4190 · **Legacy run:** 49445082951
**Main quote time:** 2026-12-15T02:17:14.773119+00:00 · **Legacy report time:** 2026-12-15T02:17:38.427418+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MANTRA/USD ⭐ | 0.001611 | 77.54 | +2.47% | 2.13x | STRONG 89/100 | EXTREME 89/100 | Do nothing |
| 2 | FIGHT/USD ⭐ | 0.0427 | 70.68 | +0.12% | 3.60x | STRONG 85/100 | HIGH 66/100 | Watch |
| 3 | XRP/USD | 0.74813 | 67.85 | +0.04% | 2.01x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 112.42 | 59.71 | -0.52% | 20.64x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 5 | MON/USD | 0.00748 | 55.88 | +1.92% | 0.80x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 6 | ETH/USD | 1388.77 | 51.44 | +0.02% | 0.37x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | ALGO/USD | 0.09194 | 43.91 | +0.12% | 0.51x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD | 0.129713 | 31.50 | +0.05% | 0.30x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.0427 | 78.49 | +0.12% | 3.60x | 2675 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | MANTRA/USD ⭐ | 0.001598 | 72.72 | +2.47% | 2.13x | 1470 | STRONG 86/100 | EXTREME 89/100 | Do nothing |
| 3 | XAUT/USD | 3653.7 | 34.51 | +0.12% | 1.93x | 1458 | MODERATE 52/100 | HIGH 60/100 | Watch |

**Same-run overlap:** MANTRA/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
