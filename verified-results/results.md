# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T17:38:42.866860+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50656930183
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9575d255d84e2ca3cede330eee9bf3cbbbd569e0 (atomic ledger/results publication)
**Ledger generation:** 4802 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11287 | 114.277 | 84.880 | +8.03% | +2.88% | 2.78x | 8.0 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 30.572 | 87.002 | 95.415 | +6.99% | -0.92% | 0.62x | 9.2 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6586 | 75.095 | 69.819 | +9.69% | +0.12% | 1.47x | 15.2 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04082 | 73.472 | 73.632 | +4.64% | -0.05% | 1.01x | 2.4 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.8934 | 66.647 | 73.612 | +8.29% | +0.34% | 0.13x | 10.5 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | LTC/USD | 44.1 | 56.095 | 57.206 | +0.64% | +0.23% | 0.78x | 4.5 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LINK/USD | 7.96 | 52.544 | 52.906 | +0.73% | +0.52% | 0.70x | 0.0 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ARB/USD | 0.1124 | 48.373 | 42.148 | +1.90% | +0.27% | 1.49x | 17.9 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1582 | 42.677 | 45.838 | +2.86% | -0.25% | 0.81x | 12.7 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | PEARL/USD | 1.493 | 42.122 | 40.597 | +2.09% | +0.00% | 1.15x | 17.4 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.74845 | 32.761 | 41.900 | +1.91% | +0.08% | 0.05x | 6.8 | 2026-12-20T17:38:35.419047+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.415 | 30.572 | -0.92% | 0.62x |
| 2 | ALGO/USD | 84.880 | 0.11287 | +2.88% | 2.78x |
| 3 | NIGHT/USD | 73.632 | 0.04082 | -0.05% | 1.01x |
| 4 | PIEVERSE/USD | 73.612 | 3.8934 | +0.34% | 0.13x |
| 5 | PROS/USD | 69.819 | 0.6586 | +0.12% | 1.47x |
| 6 | LTC/USD | 57.206 | 44.1 | +0.23% | 0.78x |
| 7 | LINK/USD | 52.906 | 7.96 | +0.52% | 0.70x |
| 8 | PONS/USD | 45.838 | 0.1582 | -0.25% | 0.81x |
| 9 | ARB/USD | 42.148 | 0.1124 | +0.27% | 1.49x |
| 10 | MORPHO/USD | 41.900 | 1.74845 | +0.08% | 0.05x |
| 11 | PEARL/USD | 40.597 | 1.493 | +0.00% | 1.15x |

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

- Persisted scans: 4802; predictions: 47231; observations: 2901552.
- Matured sampled outcomes across 1/6/24/48h: 139518; gap abstentions: 45918. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50656930183 · **Generation:** 4802 · **Legacy run:** 50656930183
**Main quote time:** 2026-12-20T17:38:42.866860+00:00 · **Legacy report time:** 2026-12-20T17:39:15.341822+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11287 | 114.28 | +2.88% | 2.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 30.572 | 87.00 | -0.92% | 0.62x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 3 | PROS/USD ⭐ | 0.6586 | 75.10 | +0.12% | 1.47x | STRONG 78/100 | HIGH 66/100 | Watch |
| 4 | NIGHT/USD | 0.04082 | 73.47 | -0.05% | 1.01x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | PIEVERSE/USD | 3.8934 | 66.65 | +0.34% | 0.13x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 6 | LTC/USD | 44.1 | 56.10 | +0.23% | 0.78x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD | 7.96 | 52.54 | +0.52% | 0.70x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | ARB/USD ⭐ | 0.1124 | 48.37 | +0.27% | 1.49x | STRONG 74/100 | HIGH 61/100 | Watch |
| 9 | PONS/USD | 0.1582 | 42.68 | -0.25% | 0.81x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | PEARL/USD | 1.493 | 42.12 | +0.00% | 1.15x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 11 | MORPHO/USD | 1.74845 | 32.76 | +0.08% | 0.05x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1131 | 93.44 | +2.88% | 2.78x | 7549 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PROS/USD ⭐ | 0.6586 | 73.68 | +0.12% | 1.47x | 5679 | STRONG 77/100 | HIGH 66/100 | Watch |
| 3 | ARB/USD ⭐ | 0.1124 | 51.91 | +0.27% | 1.49x | 2599 | STRONG 76/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD, PROS/USD, ARB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
