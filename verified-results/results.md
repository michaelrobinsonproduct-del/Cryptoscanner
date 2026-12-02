# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T19:43:00.576161+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46952488083
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 13469c7498cde97483c559a876c0a78bdc65dc3e (atomic ledger/results publication)
**Ledger generation:** 2769 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6726 | 71.733 | 55.166 | +0.79% | +0.31% | 3.89x | 1.5 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00902 | 70.573 | 71.411 | +4.64% | +0.67% | 0.58x | 11.1 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SPACE/USD | 0.006562 | 66.375 | 72.278 | +7.26% | +0.05% | 0.39x | 9.2 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 4 | ETH/USD | 1677.49 | 65.043 | 61.643 | +0.95% | +0.08% | 1.30x | 0.1 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PAXG/USD | 3650.6 | 62.940 | 48.270 | +1.75% | -0.07% | 16.74x | 1.0 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.10269 | 60.640 | 69.475 | +11.05% | -0.11% | 0.17x | 26.3 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | SENT/USD | 0.026309 | 59.918 | 48.185 | +2.59% | -0.65% | 3.77x | 3.0 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | TAO/USD | 184.9009 | 59.277 | 60.789 | +1.80% | +0.32% | 0.69x | 4.5 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 2.9625 | 56.501 | 60.366 | +4.38% | -1.64% | 1.44x | 23.7 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 10 | SOL/USD | 72.66 | 55.490 | 56.729 | +0.35% | +0.12% | 0.81x | 1.4 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XAUT/USD | 3650.6 | 54.731 | 44.808 | +1.71% | -0.05% | 2.02x | 0.3 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PONS/USD | 0.1208 | 53.648 | 57.658 | +4.41% | +0.00% | 0.60x | 8.3 | 2026-12-02T19:42:51.695873+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 72.278 | 0.006562 | +0.05% | 0.39x |
| 2 | MON/USD | 71.411 | 0.00902 | +0.67% | 0.58x |
| 3 | USELESS/USD | 69.475 | 0.10269 | -0.11% | 0.17x |
| 4 | ETH/USD | 61.643 | 1677.49 | +0.08% | 1.30x |
| 5 | TAO/USD | 60.789 | 184.9009 | +0.32% | 0.69x |
| 6 | PIEVERSE/USD | 60.366 | 2.9625 | -1.64% | 1.44x |
| 7 | PONS/USD | 57.658 | 0.1208 | +0.00% | 0.60x |
| 8 | SOL/USD | 56.729 | 72.66 | +0.12% | 0.81x |
| 9 | SUI/USD | 55.166 | 0.6726 | +0.31% | 3.89x |
| 10 | PAXG/USD | 48.270 | 3650.6 | -0.07% | 16.74x |
| 11 | SENT/USD | 48.185 | 0.026309 | -0.65% | 3.77x |
| 12 | XAUT/USD | 44.808 | 3650.6 | -0.05% | 2.02x |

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

- Persisted scans: 2769; predictions: 25294; observations: 1679179.
- Matured sampled outcomes across 1/6/24/48h: 69826; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 338 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46952488083 · **Generation:** 2769 · **Legacy run:** 46952488083
**Main quote time:** 2026-12-02T19:43:00.576161+00:00 · **Legacy report time:** 2026-12-02T19:43:58.607796+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.6726 | 71.73 | +0.31% | 3.89x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00902 | 70.57 | +0.67% | 0.58x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 3 | SPACE/USD | 0.006562 | 66.37 | +0.05% | 0.39x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 4 | ETH/USD ⭐ | 1677.49 | 65.04 | +0.08% | 1.30x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | PAXG/USD | 3650.6 | 62.94 | -0.07% | 16.74x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 6 | USELESS/USD | 0.10269 | 60.64 | -0.11% | 0.17x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 7 | SENT/USD | 0.026309 | 59.92 | -0.65% | 3.77x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 8 | TAO/USD | 184.9009 | 59.28 | +0.32% | 0.69x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | PIEVERSE/USD | 2.9625 | 56.50 | -1.64% | 1.44x | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing |
| 10 | SOL/USD | 72.66 | 55.49 | +0.12% | 0.81x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | XAUT/USD | 3650.6 | 54.73 | -0.05% | 2.02x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 12 | PONS/USD | 0.1208 | 53.65 | +0.00% | 0.60x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1676.26 | 63.87 | +0.08% | 1.30x | 39846 | STRONG 77/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.07638 | 54.78 | +0.12% | 1.03x | 4991 | MODERATE 52/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
