# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T21:23:33.059126+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50540549307
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d51e49d291e9f6930af03e1b128c3928c98ef4dc (atomic ledger/results publication)
**Ledger generation:** 4718 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.3945 | 114.953 | 96.291 | +8.63% | +0.73% | 2.88x | 7.4 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1328 | 114.901 | 93.398 | +10.39% | +1.30% | 3.96x | 7.5 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03898 | 109.503 | 89.647 | +8.64% | +1.22% | 2.38x | 2.6 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 60.15 | 100.268 | 84.018 | +4.26% | +0.25% | 6.44x | 1.7 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PEPE/USD | 4.134e-06 | 96.202 | 84.637 | +4.42% | +0.15% | 2.08x | 2.4 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 47218.8 | 95.642 | 78.252 | +3.32% | +0.48% | 6.42x | 0.0 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1558.55 | 92.891 | 75.280 | +2.90% | +0.52% | 3.97x | 0.1 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0497827 | 92.451 | 75.928 | +3.95% | +0.30% | 3.83x | 0.8 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ICP/USD | 1.573 | 86.843 | 76.217 | +6.28% | +0.90% | 1.61x | 6.4 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 10 | LTC/USD | 43.93 | 85.881 | 88.747 | +5.15% | +0.39% | 0.52x | 4.6 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 377.28 | 83.798 | 87.853 | +5.39% | +0.07% | 0.56x | 9.8 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.002905 | 83.263 | 81.826 | +5.91% | +0.10% | 1.09x | 3.4 | 2026-12-19T21:23:25.197871+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.291 | 178.3945 | +0.73% | 2.88x |
| 2 | ENA/USD | 93.398 | 0.1328 | +1.30% | 3.96x |
| 3 | NIGHT/USD | 89.647 | 0.03898 | +1.22% | 2.38x |
| 4 | LTC/USD | 88.747 | 43.93 | +0.39% | 0.52x |
| 5 | XMR/USD | 87.853 | 377.28 | +0.07% | 0.56x |
| 6 | PEPE/USD | 84.637 | 4.134e-06 | +0.15% | 2.08x |
| 7 | SOL/USD | 84.018 | 60.15 | +0.25% | 6.44x |
| 8 | PUMP/USD | 81.826 | 0.002905 | +0.10% | 1.09x |
| 9 | XBT/USD | 78.252 | 47218.8 | +0.48% | 6.42x |
| 10 | ICP/USD | 76.217 | 1.573 | +0.90% | 1.61x |
| 11 | XDG/USD | 75.928 | 0.0497827 | +0.30% | 3.83x |
| 12 | ETH/USD | 75.280 | 1558.55 | +0.52% | 3.97x |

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

- Persisted scans: 4718; predictions: 46480; observations: 2850947.
- Matured sampled outcomes across 1/6/24/48h: 136930; gap abstentions: 44966. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50540549307 · **Generation:** 4718 · **Legacy run:** 50540549307
**Main quote time:** 2026-12-19T21:23:33.059126+00:00 · **Legacy report time:** 2026-12-19T21:24:04.159374+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 178.3945 | 114.95 | +0.73% | 2.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1328 | 114.90 | +1.30% | 3.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03898 | 109.50 | +1.22% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 60.15 | 100.27 | +0.25% | 6.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 4.134e-06 | 96.20 | +0.15% | 2.08x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 47218.8 | 95.64 | +0.48% | 6.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1558.55 | 92.89 | +0.52% | 3.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD ⭐ | 0.0497827 | 92.45 | +0.30% | 3.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ICP/USD | 1.573 | 86.84 | +0.90% | 1.61x | STRONG 88/100 | HIGH 60/100 | Consider small entry |
| 10 | LTC/USD | 43.93 | 85.88 | +0.39% | 0.52x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 377.28 | 83.80 | +0.07% | 0.56x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | PUMP/USD ⭐ | 0.002905 | 83.26 | +0.10% | 1.09x | STRONG 77/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.19 | 100.00 | +0.25% | 6.44x | 35980 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 178.6182 | 100.00 | +0.73% | 2.88x | 14402 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47226.5 | 100.00 | +0.48% | 6.42x | 143984 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0497827 | 100.00 | +0.30% | 3.83x | 8842 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 4.134e-06 | 99.88 | +0.15% | 2.08x | 11830 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.03897 | 98.59 | +1.22% | 2.38x | 19646 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1558.3 | 96.06 | +0.52% | 3.97x | 48369 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ENA/USD ⭐ | 0.1329 | 95.23 | +1.30% | 3.96x | 7269 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 9 | UNI/USD | 4.5083 | 88.69 | +0.07% | 5.35x | 7456 | STRONG 89/100 | HIGH 55/100 | Watch |
| 10 | PUMP/USD ⭐ | 0.002905 | 86.13 | +0.10% | 1.09x | 5620 | STRONG 78/100 | HIGH 62/100 | Watch |
| 11 | PROS/USD | 0.6007 | 84.63 | +0.59% | 1.09x | 3602 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** TAO/USD, ENA/USD, NIGHT/USD, SOL/USD, PEPE/USD, XBT/USD, ETH/USD, XDG/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
