# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T16:03:32.899945+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46921340534
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4bbbe233c3f47c140804e23805c9b1280cf843e1 (atomic ledger/results publication)
**Ledger generation:** 2748 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.027406 | 77.693 | 76.147 | +6.87% | +1.63% | 0.34x | 0.7 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | BILL/USD | 0.004492 | 72.135 | 64.987 | +5.35% | +0.83% | 1.30x | 6.7 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | STRONG 81/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ETH/USD | 1666.09 | 63.009 | 56.840 | +0.27% | +0.58% | 1.33x | 0.1 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 25.098 | 62.949 | 41.553 | +0.70% | +1.28% | 7.68x | 5.6 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | QNT/USD | 148.22 | 53.624 | 58.713 | +3.36% | +0.09% | 0.45x | 8.1 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LINK/USD | 8.95237 | 51.429 | 53.175 | +0.53% | +0.51% | 0.57x | 3.7 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TAO/USD | 182.6293 | 51.335 | 51.111 | +0.55% | +0.90% | 0.57x | 5.7 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6696 | 49.083 | 51.834 | +0.34% | +0.75% | 0.35x | 1.5 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CC/USD | 0.07741 | 48.538 | 54.060 | +3.20% | -0.10% | 0.50x | 7.8 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.292032 | 47.611 | 48.089 | +1.30% | -0.08% | 0.99x | 0.5 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.004462 | 37.013 | 36.486 | +0.88% | +0.68% | 0.71x | 2.2 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | SKY/USD | 0.05101 | 34.672 | 30.086 | +0.45% | +0.55% | 1.18x | 9.8 | 2026-12-02T16:03:26.530610+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SENT/USD | 76.147 | 0.027406 | +1.63% | 0.34x |
| 2 | BILL/USD | 64.987 | 0.004492 | +0.83% | 1.30x |
| 3 | QNT/USD | 58.713 | 148.22 | +0.09% | 0.45x |
| 4 | ETH/USD | 56.840 | 1666.09 | +0.58% | 1.33x |
| 5 | CC/USD | 54.060 | 0.07741 | -0.10% | 0.50x |
| 6 | LINK/USD | 53.175 | 8.95237 | +0.51% | 0.57x |
| 7 | SUI/USD | 51.834 | 0.6696 | +0.75% | 0.35x |
| 8 | TAO/USD | 51.111 | 182.6293 | +0.90% | 0.57x |
| 9 | TRX/USD | 48.089 | 0.292032 | -0.08% | 0.99x |
| 10 | VVV/USD | 41.553 | 25.098 | +1.28% | 7.68x |
| 11 | PENGU/USD | 36.486 | 0.004462 | +0.68% | 0.71x |
| 12 | SKY/USD | 30.086 | 0.05101 | +0.55% | 1.18x |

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

- Persisted scans: 2748; predictions: 25042; observations: 1666364.
- Matured sampled outcomes across 1/6/24/48h: 68830; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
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

**Writer:** 46921340534 · **Generation:** 2748 · **Legacy run:** 46921340534
**Main quote time:** 2026-12-02T16:03:32.899945+00:00 · **Legacy report time:** 2026-12-02T16:04:46.089766+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.027406 | 77.69 | +1.63% | 0.34x | MODERATE 69/100 | VERY_HIGH 82/100 | Watch |
| 2 | BILL/USD ⭐ | 0.004492 | 72.13 | +0.83% | 1.30x | STRONG 91/100 | HIGH 67/100 | Watch |
| 3 | ETH/USD ⭐ | 1666.09 | 63.01 | +0.58% | 1.33x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 25.098 | 62.95 | +1.28% | 7.68x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | QNT/USD | 148.22 | 53.62 | +0.09% | 0.45x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | LINK/USD | 8.95237 | 51.43 | +0.51% | 0.57x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 7 | TAO/USD | 182.6293 | 51.34 | +0.90% | 0.57x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.6696 | 49.08 | +0.75% | 0.35x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | CC/USD | 0.07741 | 48.54 | -0.10% | 0.50x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | TRX/USD | 0.292032 | 47.61 | -0.08% | 0.99x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 11 | PENGU/USD | 0.004462 | 37.01 | +0.68% | 0.71x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 12 | SKY/USD | 0.05101 | 34.67 | +0.55% | 1.18x | MODERATE 52/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004492 | 71.43 | +0.83% | 1.30x | 2108 | STRONG 91/100 | HIGH 67/100 | Watch |
| 2 | ETH/USD ⭐ | 1664.42 | 56.93 | +0.58% | 1.33x | 41868 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BILL/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
