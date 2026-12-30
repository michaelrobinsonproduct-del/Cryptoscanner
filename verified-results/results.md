# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T00:38:50.432477+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52646947790
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2944fd42d82fb107922cd0f7518e47a0603b2f76 (atomic ledger/results publication)
**Ledger generation:** 5872 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.3515 | 97.444 | 72.856 | +3.16% | +1.92% | 24.58x | 8.5 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09154 | 83.784 | 63.914 | +2.19% | +0.97% | 3.49x | 2.2 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1540.48 | 72.723 | 56.922 | +0.28% | +0.16% | 8.61x | 0.1 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 398.51 | 63.476 | 47.556 | +0.60% | +0.18% | 2.99x | 2.3 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 868.12 | 60.206 | 54.140 | +0.38% | +0.08% | 1.57x | 7.0 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 180.0342 | 59.524 | 61.645 | +1.64% | +1.13% | 0.22x | 9.6 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003334 | 57.597 | 49.674 | +1.74% | +1.47% | 1.06x | 9.0 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AAVE/USD | 90.91 | 53.809 | 37.762 | +0.36% | +0.21% | 4.88x | 6.6 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | UNI/USD | 4.5592 | 53.144 | 53.637 | +1.02% | +0.54% | 0.68x | 4.6 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | VVV/USD | 36.003 | 52.278 | 57.125 | +0.98% | +0.56% | 0.23x | 9.5 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5503 | 52.078 | 51.479 | +0.35% | +0.18% | 0.97x | 1.8 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04117 | 45.253 | 47.259 | +0.88% | +0.42% | 0.59x | 9.7 | 2026-12-30T00:38:42.662341+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 72.856 | 2.3515 | +1.92% | 24.58x |
| 2 | CC/USD | 63.914 | 0.09154 | +0.97% | 3.49x |
| 3 | TAO/USD | 61.645 | 180.0342 | +1.13% | 0.22x |
| 4 | VVV/USD | 57.125 | 36.003 | +0.56% | 0.23x |
| 5 | ETH/USD | 56.922 | 1540.48 | +0.16% | 8.61x |
| 6 | ZEC/USD | 54.140 | 868.12 | +0.08% | 1.57x |
| 7 | UNI/USD | 53.637 | 4.5592 | +0.54% | 0.68x |
| 8 | SUI/USD | 51.479 | 0.5503 | +0.18% | 0.97x |
| 9 | PENGU/USD | 49.674 | 0.003334 | +1.47% | 1.06x |
| 10 | XMR/USD | 47.556 | 398.51 | +0.18% | 2.99x |
| 11 | NIGHT/USD | 47.259 | 0.04117 | +0.42% | 0.59x |
| 12 | AAVE/USD | 37.762 | 90.91 | +0.21% | 4.88x |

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

- Persisted scans: 5872; predictions: 56498; observations: 3546149.
- Matured sampled outcomes across 1/6/24/48h: 172187; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52646947790 · **Generation:** 5872 · **Legacy run:** 52646947790
**Main quote time:** 2026-12-30T00:38:50.432477+00:00 · **Legacy report time:** 2026-12-30T00:39:30.433420+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3515 | 97.44 | +1.92% | 24.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09154 | 83.78 | +0.97% | 3.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1540.48 | 72.72 | +0.16% | 8.61x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 398.51 | 63.48 | +0.18% | 2.99x | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 868.12 | 60.21 | +0.08% | 1.57x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD | 180.0342 | 59.52 | +1.13% | 0.22x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | PENGU/USD ⭐ | 0.003334 | 57.60 | +1.47% | 1.06x | STRONG 74/100 | HIGH 62/100 | Watch |
| 8 | AAVE/USD | 90.91 | 53.81 | +0.21% | 4.88x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 4.5592 | 53.14 | +0.54% | 0.68x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | VVV/USD | 36.003 | 52.28 | +0.56% | 0.23x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5503 | 52.08 | +0.18% | 0.97x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 12 | NIGHT/USD | 0.04117 | 45.25 | +0.42% | 0.59x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3531 | 90.89 | +1.92% | 24.58x | 14852 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.09149 | 83.13 | +0.97% | 3.49x | 15566 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1540.54 | 60.24 | +0.16% | 8.61x | 37782 | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 398.6 | 57.67 | +0.18% | 2.99x | 6701 | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD ⭐ | 868.68 | 54.77 | +0.08% | 1.57x | 48380 | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | PENGU/USD ⭐ | 0.003334 | 54.71 | +1.47% | 1.06x | 8012 | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0462813 | 47.58 | +0.17% | 1.22x | 5140 | MODERATE 49/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, CC/USD, ETH/USD, XMR/USD, ZEC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
