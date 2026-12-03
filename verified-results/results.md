# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T04:53:36.426989+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47038073012
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 40e7924d01b687a3f264bd18f0f521fa97854188 (atomic ledger/results publication)
**Ledger generation:** 2820 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10348 | 73.825 | 69.473 | +6.82% | -1.01% | 1.94x | 27.1 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | SPK/USD | 0.014169 | 71.687 | 60.032 | +5.79% | +0.43% | 1.95x | 22.7 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PRO/USD | 0.2104 | 71.511 | 54.430 | +4.26% | +2.90% | 1.26x | 14.2 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.2198 | 61.162 | 71.050 | +2.49% | -0.97% | 0.50x | 2.8 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04849 | 60.445 | 54.139 | +1.70% | -0.27% | 1.76x | 4.1 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XMR/USD | 389.68 | 59.337 | 50.726 | +0.28% | -1.28% | 5.69x | 10.8 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.026838 | 57.901 | 45.093 | +2.49% | +0.53% | 2.01x | 8.2 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ADA/USD | 0.144119 | 55.812 | 45.556 | +0.35% | -0.60% | 2.33x | 7.2 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.398e-06 | 54.086 | 45.682 | +1.37% | -0.32% | 2.00x | 8.8 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7893 | 49.325 | 48.187 | +1.77% | -0.17% | 1.20x | 6.4 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | UNI/USD | 4.7535 | 36.556 | 37.915 | +0.44% | -0.79% | 1.26x | 4.6 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | WEAK 28/100 | HIGH 61/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.3301 | 32.976 | 39.914 | +1.66% | -0.72% | 0.67x | 6.1 | 2026-12-03T04:53:27.987615+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 71.050 | 3.2198 | -0.97% | 0.50x |
| 2 | USELESS/USD | 69.473 | 0.10348 | -1.01% | 1.94x |
| 3 | SPK/USD | 60.032 | 0.014169 | +0.43% | 1.95x |
| 4 | PRO/USD | 54.430 | 0.2104 | +2.90% | 1.26x |
| 5 | NIGHT/USD | 54.139 | 0.04849 | -0.27% | 1.76x |
| 6 | XMR/USD | 50.726 | 389.68 | -1.28% | 5.69x |
| 7 | TRUMP/USD | 48.187 | 0.7893 | -0.17% | 1.20x |
| 8 | PEPE/USD | 45.682 | 3.398e-06 | -0.32% | 2.00x |
| 9 | ADA/USD | 45.556 | 0.144119 | -0.60% | 2.33x |
| 10 | SENT/USD | 45.093 | 0.026838 | +0.53% | 2.01x |
| 11 | TIA/USD | 39.914 | 0.3301 | -0.72% | 0.67x |
| 12 | UNI/USD | 37.915 | 4.7535 | -0.79% | 1.26x |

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

- Persisted scans: 2820; predictions: 25881; observations: 1710289.
- Matured sampled outcomes across 1/6/24/48h: 72119; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 381 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47038073012 · **Generation:** 2820 · **Legacy run:** 47038073012
**Main quote time:** 2026-12-03T04:53:36.426989+00:00 · **Legacy report time:** 2026-12-03T04:54:23.241911+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.10348 | 73.83 | -1.01% | 1.94x | MODERATE 47/100 | VERY_HIGH 77/100 | Watch |
| 2 | SPK/USD ⭐ | 0.014169 | 71.69 | +0.43% | 1.95x | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 3 | PRO/USD ⭐ | 0.2104 | 71.51 | +2.90% | 1.26x | STRONG 76/100 | HIGH 66/100 | Watch |
| 4 | NEAR/USD | 3.2198 | 61.16 | -0.97% | 0.50x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.04849 | 60.44 | -0.27% | 1.76x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | XMR/USD | 389.68 | 59.34 | -1.28% | 5.69x | MODERATE 55/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | SENT/USD ⭐ | 0.026838 | 57.90 | +0.53% | 2.01x | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 8 | ADA/USD | 0.144119 | 55.81 | -0.60% | 2.33x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | PEPE/USD | 3.398e-06 | 54.09 | -0.32% | 2.00x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | TRUMP/USD | 0.7893 | 49.32 | -0.17% | 1.20x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | UNI/USD | 4.7535 | 36.56 | -0.79% | 1.26x | WEAK 28/100 | HIGH 61/100 | Do nothing |
| 12 | TIA/USD | 0.3301 | 32.98 | -0.72% | 0.67x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PRO/USD ⭐ | 0.2104 | 80.04 | +2.90% | 1.26x | 37810 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 2 | SPK/USD ⭐ | 0.014205 | 68.38 | +0.43% | 1.95x | 1777 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |
| 3 | SENT/USD ⭐ | 0.026838 | 58.59 | +0.53% | 2.01x | 7462 | STRONG 94/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** SPK/USD, PRO/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
