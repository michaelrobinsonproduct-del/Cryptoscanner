# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T11:48:00.652224+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50482822926
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7b3ad4b35886d2ba1496cddfc3a9453b6b8bf5ed (atomic ledger/results publication)
**Ledger generation:** 4677 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6185 | 101.289 | 86.451 | +4.72% | -0.03% | 4.41x | 3.2 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 180.9757 | 97.473 | 98.491 | +10.20% | -0.40% | 1.10x | 3.0 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 370.05 | 97.242 | 77.406 | +3.37% | +0.97% | 5.36x | 2.4 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.03927 | 95.635 | 92.898 | +9.45% | -0.05% | 1.30x | 5.1 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 4.181e-06 | 85.902 | 90.319 | +5.61% | +0.21% | 0.45x | 2.4 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 60.22 | 81.277 | 84.868 | +4.39% | +0.20% | 0.54x | 1.7 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79858 | 79.666 | 80.559 | +3.71% | -0.04% | 0.93x | 0.8 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2572 | 77.783 | 79.832 | +9.63% | -0.46% | 1.03x | 11.7 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | LTC/USD | 43.32 | 75.150 | 79.647 | +3.69% | -0.16% | 0.63x | 2.3 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XBT/USD | 47190.5 | 73.293 | 77.818 | +3.26% | -0.13% | 0.61x | 0.0 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1565.21 | 72.963 | 78.358 | +3.34% | -0.22% | 0.57x | 0.1 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0501984 | 72.553 | 80.947 | +4.82% | -0.25% | 0.29x | 2.2 | 2026-12-19T11:47:51.905602+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.491 | 180.9757 | -0.40% | 1.10x |
| 2 | NIGHT/USD | 92.898 | 0.03927 | -0.05% | 1.30x |
| 3 | PEPE/USD | 90.319 | 4.181e-06 | +0.21% | 0.45x |
| 4 | SUI/USD | 86.451 | 0.6185 | -0.03% | 4.41x |
| 5 | SOL/USD | 84.868 | 60.22 | +0.20% | 0.54x |
| 6 | XDG/USD | 80.947 | 0.0501984 | -0.25% | 0.29x |
| 7 | XRP/USD | 80.559 | 0.79858 | -0.04% | 0.93x |
| 8 | WLD/USD | 79.832 | 0.2572 | -0.46% | 1.03x |
| 9 | LTC/USD | 79.647 | 43.32 | -0.16% | 0.63x |
| 10 | ETH/USD | 78.358 | 1565.21 | -0.22% | 0.57x |
| 11 | XBT/USD | 77.818 | 47190.5 | -0.13% | 0.61x |
| 12 | XMR/USD | 77.406 | 370.05 | +0.97% | 5.36x |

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

- Persisted scans: 4677; predictions: 45988; observations: 2826290.
- Matured sampled outcomes across 1/6/24/48h: 135958; gap abstentions: 44143. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50482822926 · **Generation:** 4677 · **Legacy run:** 50482822926
**Main quote time:** 2026-12-19T11:48:00.652224+00:00 · **Legacy report time:** 2026-12-19T11:48:35.819552+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.6185 | 101.29 | -0.03% | 4.41x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 180.9757 | 97.47 | -0.40% | 1.10x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD ⭐ | 370.05 | 97.24 | +0.97% | 5.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.03927 | 95.63 | -0.05% | 1.30x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 4.181e-06 | 85.90 | +0.21% | 0.45x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 60.22 | 81.28 | +0.20% | 0.54x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.79858 | 79.67 | -0.04% | 0.93x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | WLD/USD | 0.2572 | 77.78 | -0.46% | 1.03x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 9 | LTC/USD | 43.32 | 75.15 | -0.16% | 0.63x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | XBT/USD | 47190.5 | 73.29 | -0.13% | 0.61x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1565.21 | 72.96 | -0.22% | 0.57x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | XDG/USD | 0.0501984 | 72.55 | -0.25% | 0.29x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 370.35 | 89.40 | +0.97% | 5.36x | 11028 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.04673 | 81.00 | +0.69% | 1.63x | 5211 | STRONG 80/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
