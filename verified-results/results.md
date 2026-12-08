# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T20:14:39.951571+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48150482929
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bc7389839ef6485f71a09f9d8e67acf174101e7a (atomic ledger/results publication)
**Ledger generation:** 3448 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.69 | 90.012 | 93.975 | +7.87% | +0.66% | 0.27x | 12.0 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | AAVE/USD | 90.79 | 87.001 | 83.035 | +6.96% | +0.03% | 1.38x | 4.4 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 768.82 | 79.716 | 80.086 | +3.95% | +0.44% | 0.74x | 5.1 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.762e-06 | 79.086 | 79.516 | +4.79% | -0.19% | 1.05x | 2.7 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0490863 | 78.242 | 62.644 | +1.13% | +0.12% | 3.48x | 0.5 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 59.81 | 74.168 | 78.757 | +3.51% | +0.25% | 0.42x | 1.7 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 60.12 | 68.462 | 66.249 | +1.73% | +0.10% | 1.17x | 1.7 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SENT/USD | 0.024272 | 64.013 | 72.374 | +8.90% | -0.62% | 0.47x | 6.6 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.98 | 63.042 | 66.186 | +1.79% | +0.19% | 0.59x | 2.7 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 47700.1 | 61.826 | 59.421 | +0.63% | +0.40% | 1.04x | 0.0 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79596 | 58.895 | 63.087 | +1.16% | +0.37% | 0.40x | 0.1 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | STBL/USD | 0.015443 | 55.006 | 64.669 | +11.02% | -0.82% | 0.45x | 23.4 | 2026-12-08T20:14:33.918243+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.975 | 340.69 | +0.66% | 0.27x |
| 2 | AAVE/USD | 83.035 | 90.79 | +0.03% | 1.38x |
| 3 | ZEC/USD | 80.086 | 768.82 | +0.44% | 0.74x |
| 4 | PEPE/USD | 79.516 | 3.762e-06 | -0.19% | 1.05x |
| 5 | HYPE/USD | 78.757 | 59.81 | +0.25% | 0.42x |
| 6 | SENT/USD | 72.374 | 0.024272 | -0.62% | 0.47x |
| 7 | SOL/USD | 66.249 | 60.12 | +0.10% | 1.17x |
| 8 | NEAR/USD | 66.186 | 2.98 | +0.19% | 0.59x |
| 9 | STBL/USD | 64.669 | 0.015443 | -0.82% | 0.45x |
| 10 | XRP/USD | 63.087 | 0.79596 | +0.37% | 0.40x |
| 11 | XDG/USD | 62.644 | 0.0490863 | +0.12% | 3.48x |
| 12 | XBT/USD | 59.421 | 47700.1 | +0.40% | 1.04x |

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

- Persisted scans: 3448; predictions: 32296; observations: 2090819.
- Matured sampled outcomes across 1/6/24/48h: 91855; gap abstentions: 34854. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48150482929 · **Generation:** 3448 · **Legacy run:** 48150482929
**Main quote time:** 2026-12-08T20:14:39.951571+00:00 · **Legacy report time:** 2026-12-08T20:15:14.457417+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 340.69 | 90.01 | +0.66% | 0.27x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 2 | AAVE/USD ⭐ | 90.79 | 87.00 | +0.03% | 1.38x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD ⭐ | 768.82 | 79.72 | +0.44% | 0.74x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.762e-06 | 79.09 | -0.19% | 1.05x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 5 | XDG/USD | 0.0490863 | 78.24 | +0.12% | 3.48x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 59.81 | 74.17 | +0.25% | 0.42x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD ⭐ | 60.12 | 68.46 | +0.10% | 1.17x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | SENT/USD | 0.024272 | 64.01 | -0.62% | 0.47x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 9 | NEAR/USD | 2.98 | 63.04 | +0.19% | 0.59x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 47700.1 | 61.83 | +0.40% | 1.04x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.79596 | 58.89 | +0.37% | 0.40x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 12 | STBL/USD | 0.015443 | 55.01 | -0.82% | 0.45x | WEAK 23/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 767.59 | 93.88 | +0.66% | 1.00x | 20643 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | AAVE/USD ⭐ | 90.79 | 90.46 | +0.11% | 1.30x | 5111 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.761e-06 | 86.67 | +0.43% | 1.16x | 5705 | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 60.19 | 72.46 | +0.27% | 1.21x | 41049 | STRONG 81/100 | HIGH 62/100 | Watch |

**Same-run overlap:** AAVE/USD, ZEC/USD, PEPE/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
