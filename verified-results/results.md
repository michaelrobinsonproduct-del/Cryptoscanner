# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T09:00:36.322343+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51758678985
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 87533a10a32f8b02ba4bf4a52bb70ac2dd8c342e (atomic ledger/results publication)
**Ledger generation:** 5362 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5951 | 85.768 | 68.320 | +2.02% | +0.49% | 2.83x | 1.7 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1591.74 | 85.443 | 69.023 | +2.01% | +0.28% | 4.36x | 0.1 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NIGHT/USD | 0.03899 | 83.927 | 87.862 | +7.38% | +0.59% | 0.31x | 10.3 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2906 | 78.665 | 67.567 | +2.04% | +0.61% | 1.80x | 3.5 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.133015 | 76.179 | 59.444 | +1.54% | +0.35% | 2.93x | 2.0 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 50006.3 | 70.336 | 66.708 | +1.67% | +0.42% | 1.15x | 0.0 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 61.96 | 69.172 | 63.002 | +1.26% | +0.18% | 1.53x | 1.6 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 7.9855 | 68.118 | 59.139 | +0.80% | +0.39% | 1.70x | 2.2 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0506955 | 63.179 | 62.191 | +1.04% | +0.24% | 0.98x | 0.1 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81974 | 63.000 | 62.727 | +1.15% | +0.12% | 0.96x | 0.6 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XLM/USD | 0.120366 | 62.839 | 51.981 | +0.42% | +0.05% | 2.06x | 2.9 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 12 | BAT/USD | 0.06813 | 62.315 | 70.558 | +8.78% | +0.13% | 0.11x | 14.7 | 2026-12-25T09:00:30.663037+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 87.862 | 0.03899 | +0.59% | 0.31x |
| 2 | BAT/USD | 70.558 | 0.06813 | +0.13% | 0.11x |
| 3 | ETH/USD | 69.023 | 1591.74 | +0.28% | 4.36x |
| 4 | SUI/USD | 68.320 | 0.5951 | +0.49% | 2.83x |
| 5 | NEAR/USD | 67.567 | 2.2906 | +0.61% | 1.80x |
| 6 | XBT/USD | 66.708 | 50006.3 | +0.42% | 1.15x |
| 7 | SOL/USD | 63.002 | 61.96 | +0.18% | 1.53x |
| 8 | XRP/USD | 62.727 | 0.81974 | +0.12% | 0.96x |
| 9 | XDG/USD | 62.191 | 0.0506955 | +0.24% | 0.98x |
| 10 | ADA/USD | 59.444 | 0.133015 | +0.35% | 2.93x |
| 11 | LINK/USD | 59.139 | 7.9855 | +0.39% | 1.70x |
| 12 | XLM/USD | 51.981 | 0.120366 | +0.05% | 2.06x |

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

- Persisted scans: 5362; predictions: 52042; observations: 3238096.
- Matured sampled outcomes across 1/6/24/48h: 154808; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51758678985 · **Generation:** 5362 · **Legacy run:** 51758678985
**Main quote time:** 2026-12-25T09:00:36.322343+00:00 · **Legacy report time:** 2026-12-25T09:01:01.909246+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5951 | 85.77 | +0.49% | 2.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1591.74 | 85.44 | +0.28% | 4.36x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03899 | 83.93 | +0.59% | 0.31x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2906 | 78.66 | +0.61% | 1.80x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD | 0.133015 | 76.18 | +0.35% | 2.93x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 50006.3 | 70.34 | +0.42% | 1.15x | STRONG 80/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD ⭐ | 61.96 | 69.17 | +0.18% | 1.53x | STRONG 80/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.9855 | 68.12 | +0.39% | 1.70x | STRONG 79/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0506955 | 63.18 | +0.24% | 0.98x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.81974 | 63.00 | +0.12% | 0.96x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 11 | XLM/USD | 0.120366 | 62.84 | +0.05% | 2.06x | STRONG 76/100 | HIGH 55/100 | Watch |
| 12 | BAT/USD | 0.06813 | 62.31 | +0.13% | 0.11x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1592.95 | 85.75 | +0.28% | 4.36x | 54345 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.595 | 81.48 | +0.49% | 2.83x | 8073 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 50018.2 | 74.21 | +0.42% | 1.15x | 174588 | STRONG 82/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2901 | 71.71 | +0.61% | 1.80x | 10573 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 61.99 | 67.11 | +0.18% | 1.53x | 33277 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, ETH/USD, NEAR/USD, XBT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
