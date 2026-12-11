# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T10:35:34.281088+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48764127438
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 738b09d3d244ad4eb66ff902bff95bb1f02efb67 (atomic ledger/results publication)
**Ledger generation:** 3784 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1143 | 88.008 | 68.150 | +8.24% | +0.97% | 2.68x | 17.5 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | XLM/USD | 0.12028 | 82.007 | 70.838 | +2.55% | -0.77% | 15.71x | 3.8 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 36.56 | 77.398 | 63.929 | +1.47% | +0.16% | 2.26x | 2.7 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09874 | 71.332 | 66.253 | +2.26% | +0.99% | 1.01x | 9.1 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 5 | GBP/USD | 1.2965 | 67.007 | 58.182 | +0.47% | +0.02% | 1.87x | 0.2 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | AKE/USD | 0.0005722 | 60.414 | 56.355 | +7.45% | -0.33% | 1.57x | 40.7 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.024751 | 57.958 | 69.431 | +6.64% | -0.74% | 0.22x | 13.3 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1455.58 | 57.627 | 58.513 | +0.51% | -0.15% | 0.98x | 0.1 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | AUD/USD | 0.65337 | 54.846 | 40.391 | +0.67% | +0.06% | 2.41x | 2.4 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TRX/USD | 0.269543 | 53.513 | 42.959 | +0.47% | -0.05% | 2.08x | 1.1 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CAP/USD | 0.103088 | 53.280 | 56.339 | +2.77% | -0.71% | 1.05x | 5.1 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5738 | 50.721 | 58.457 | +0.63% | -0.09% | 0.27x | 1.7 | 2026-12-11T10:35:25.991251+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 70.838 | 0.12028 | -0.77% | 15.71x |
| 2 | SENT/USD | 69.431 | 0.024751 | -0.74% | 0.22x |
| 3 | PONS/USD | 68.150 | 0.1143 | +0.97% | 2.68x |
| 4 | ALGO/USD | 66.253 | 0.09874 | +0.99% | 1.01x |
| 5 | LTC/USD | 63.929 | 36.56 | +0.16% | 2.26x |
| 6 | ETH/USD | 58.513 | 1455.58 | -0.15% | 0.98x |
| 7 | SUI/USD | 58.457 | 0.5738 | -0.09% | 0.27x |
| 8 | GBP/USD | 58.182 | 1.2965 | +0.02% | 1.87x |
| 9 | AKE/USD | 56.355 | 0.0005722 | -0.33% | 1.57x |
| 10 | CAP/USD | 56.339 | 0.103088 | -0.71% | 1.05x |
| 11 | TRX/USD | 42.959 | 0.269543 | -0.05% | 2.08x |
| 12 | AUD/USD | 40.391 | 0.65337 | +0.06% | 2.41x |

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

- Persisted scans: 3784; predictions: 35659; observations: 2290607.
- Matured sampled outcomes across 1/6/24/48h: 101775; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 697 (sampled only; not a success-rate estimate).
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

**Writer:** 48764127438 · **Generation:** 3784 · **Legacy run:** 48764127438
**Main quote time:** 2026-12-11T10:35:34.281088+00:00 · **Legacy report time:** 2026-12-11T10:36:12.791771+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1143 | 88.01 | +0.97% | 2.68x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | XLM/USD | 0.12028 | 82.01 | -0.77% | 15.71x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD ⭐ | 36.56 | 77.40 | +0.16% | 2.26x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.09874 | 71.33 | +0.99% | 1.01x | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | GBP/USD | 1.2965 | 67.01 | +0.02% | 1.87x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 6 | AKE/USD | 0.0005722 | 60.41 | -0.33% | 1.57x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 7 | SENT/USD | 0.024751 | 57.96 | -0.74% | 0.22x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 8 | ETH/USD | 1455.58 | 57.63 | -0.15% | 0.98x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 9 | AUD/USD | 0.65337 | 54.85 | +0.06% | 2.41x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | TRX/USD | 0.269543 | 53.51 | -0.05% | 2.08x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 11 | CAP/USD | 0.103088 | 53.28 | -0.71% | 1.05x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.5738 | 50.72 | -0.09% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1147 | 80.75 | +0.97% | 2.68x | 4830 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.09916 | 72.34 | +0.99% | 1.01x | 16327 | STRONG 76/100 | HIGH 68/100 | Watch |
| 3 | LTC/USD ⭐ | 36.55 | 69.40 | +0.16% | 2.26x | 14954 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PONS/USD, LTC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
