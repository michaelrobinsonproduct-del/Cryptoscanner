# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T23:09:25.700752+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48183010922
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fc1102d8f4fa5cbe16bd760ff4db9dd0a621db6c (atomic ledger/results publication)
**Ledger generation:** 3465 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 346.58 | 108.196 | 96.967 | +9.73% | +0.29% | 1.98x | 6.1 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 766.84 | 94.687 | 78.142 | +3.68% | +0.31% | 3.36x | 5.2 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | AAVE/USD | 88.89 | 85.377 | 70.489 | +4.72% | -0.02% | 5.66x | 5.6 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 59.7 | 76.554 | 77.424 | +3.32% | +0.47% | 0.68x | 1.7 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.3038 | 72.089 | 73.605 | +10.27% | +0.50% | 0.60x | 9.9 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.71e-06 | 65.435 | 68.601 | +3.34% | +0.19% | 0.59x | 2.7 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 59.82 | 58.463 | 62.692 | +1.22% | +0.02% | 0.57x | 1.7 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9465 | 54.976 | 57.821 | +0.65% | +0.38% | 0.53x | 3.4 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79044 | 54.192 | 57.859 | +0.46% | +0.01% | 0.63x | 0.8 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.69 | 45.163 | 52.683 | +2.21% | +0.04% | 0.23x | 3.5 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | KAS/USD | 0.02697 | 45.096 | 44.033 | +1.74% | +0.37% | 0.92x | 7.4 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 12 | APE/USD | 0.03973 | 39.416 | 46.467 | +2.13% | +0.00% | 0.29x | 2.5 | 2026-12-08T23:09:17.937152+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.967 | 346.58 | +0.29% | 1.98x |
| 2 | ZEC/USD | 78.142 | 766.84 | +0.31% | 3.36x |
| 3 | HYPE/USD | 77.424 | 59.7 | +0.47% | 0.68x |
| 4 | ANTS/USD | 73.605 | 0.3038 | +0.50% | 0.60x |
| 5 | AAVE/USD | 70.489 | 88.89 | -0.02% | 5.66x |
| 6 | PEPE/USD | 68.601 | 3.71e-06 | +0.19% | 0.59x |
| 7 | SOL/USD | 62.692 | 59.82 | +0.02% | 0.57x |
| 8 | XRP/USD | 57.859 | 0.79044 | +0.01% | 0.63x |
| 9 | NEAR/USD | 57.821 | 2.9465 | +0.38% | 0.53x |
| 10 | AVAX/USD | 52.683 | 5.69 | +0.04% | 0.23x |
| 11 | APE/USD | 46.467 | 0.03973 | +0.00% | 0.29x |
| 12 | KAS/USD | 44.033 | 0.02697 | +0.37% | 0.92x |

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

- Persisted scans: 3465; predictions: 32495; observations: 2100882.
- Matured sampled outcomes across 1/6/24/48h: 92044; gap abstentions: 35070. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48183010922 · **Generation:** 3465 · **Legacy run:** 48183010922
**Main quote time:** 2026-12-08T23:09:25.700752+00:00 · **Legacy report time:** 2026-12-08T23:09:56.842920+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 346.58 | 108.20 | +0.29% | 1.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 766.84 | 94.69 | +0.31% | 3.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AAVE/USD | 88.89 | 85.38 | -0.02% | 5.66x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 59.7 | 76.55 | +0.47% | 0.68x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | ANTS/USD | 0.3038 | 72.09 | +0.50% | 0.60x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 6 | PEPE/USD | 3.71e-06 | 65.44 | +0.19% | 0.59x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 59.82 | 58.46 | +0.02% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.9465 | 54.98 | +0.38% | 0.53x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.79044 | 54.19 | +0.01% | 0.63x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | AVAX/USD | 5.69 | 45.16 | +0.04% | 0.23x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | KAS/USD | 0.02697 | 45.10 | +0.37% | 0.92x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 12 | APE/USD | 0.03973 | 39.42 | +0.00% | 0.29x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 766.84 | 90.07 | +0.31% | 3.36x | 21562 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 346.58 | 89.78 | +0.29% | 1.98x | 11810 | STRONG 95/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
