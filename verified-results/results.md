# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T07:23:35.106605+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47056999723
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** e3cb5e3a22717b055ae54753d14400c21d7fff91 (atomic ledger/results publication)
**Ledger generation:** 2829 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.08322 | 89.639 | 67.522 | +4.78% | +1.42% | 18.56x | 9.6 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PAXG/USD | 3652.37 | 56.982 | 43.833 | +0.63% | -0.37% | 5.75x | 0.0 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FIGHT/USD | 0.02735 | 49.293 | 37.390 | +1.37% | +0.94% | 1.72x | 44.1 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | STRK/USD | 0.02526 | 48.427 | 36.661 | +1.36% | +0.00% | 2.18x | 11.8 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 5 | SPACE/USD | 0.006729 | 48.322 | 35.477 | +0.84% | -0.43% | 2.93x | 4.5 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4799 | 34.008 | 36.988 | +1.12% | -0.07% | 0.74x | 14.9 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | WEAK 17/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | CT/USD | 0.1384 | 33.625 | 44.155 | +2.90% | -0.57% | 0.23x | 14.4 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | WEAK 17/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | TRUMP/USD | 0.7798 | 33.375 | 39.876 | +0.54% | -0.97% | 0.83x | 5.1 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | WEAK 22/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3653.1 | 27.326 | 36.430 | +0.58% | -0.31% | 0.24x | 0.3 | 2026-12-03T07:23:32.448663+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 67.522 | 0.08322 | +1.42% | 18.56x |
| 2 | CT/USD | 44.155 | 0.1384 | -0.57% | 0.23x |
| 3 | PAXG/USD | 43.833 | 3652.37 | -0.37% | 5.75x |
| 4 | TRUMP/USD | 39.876 | 0.7798 | -0.97% | 0.83x |
| 5 | FIGHT/USD | 37.390 | 0.02735 | +0.94% | 1.72x |
| 6 | PEARL/USD | 36.988 | 1.4799 | -0.07% | 0.74x |
| 7 | STRK/USD | 36.661 | 0.02526 | +0.00% | 2.18x |
| 8 | XAUT/USD | 36.430 | 3653.1 | -0.31% | 0.24x |
| 9 | SPACE/USD | 35.477 | 0.006729 | -0.43% | 2.93x |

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

- Persisted scans: 2829; predictions: 25947; observations: 1715779.
- Matured sampled outcomes across 1/6/24/48h: 72613; gap abstentions: 26108. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47056999723 · **Generation:** 2829 · **Legacy run:** 47056999723
**Main quote time:** 2026-12-03T07:23:35.106605+00:00 · **Legacy report time:** 2026-12-03T07:24:23.915113+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08322 | 89.64 | +1.42% | 18.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PAXG/USD | 3652.37 | 56.98 | -0.37% | 5.75x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 3 | FIGHT/USD | 0.02735 | 49.29 | +0.94% | 1.72x | MODERATE 55/100 | VERY_HIGH 77/100 | Watch |
| 4 | STRK/USD | 0.02526 | 48.43 | +0.00% | 2.18x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 5 | SPACE/USD | 0.006729 | 48.32 | -0.43% | 2.93x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 6 | PEARL/USD | 1.4799 | 34.01 | -0.07% | 0.74x | WEAK 17/100 | EXTREME 87/100 | Do nothing |
| 7 | CT/USD | 0.1384 | 33.62 | -0.57% | 0.23x | WEAK 17/100 | EXTREME 94/100 | Do nothing |
| 8 | TRUMP/USD | 0.7798 | 33.38 | -0.97% | 0.83x | WEAK 22/100 | HIGH 68/100 | Do nothing |
| 9 | XAUT/USD | 3653.1 | 27.33 | -0.31% | 0.24x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.08272 | 87.54 | +1.42% | 18.56x | 5376 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
