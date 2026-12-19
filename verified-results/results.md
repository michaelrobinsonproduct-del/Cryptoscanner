# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T17:35:17.421578+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50517003856
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 44f3cd2afccf84e324cbedafc2770feea63c0b05 (atomic ledger/results publication)
**Ledger generation:** 4702 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.0321 | 85.216 | 96.116 | +8.41% | -1.41% | 0.61x | 7.8 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | LTC/USD | 42.85 | 83.748 | 71.760 | +2.56% | -0.60% | 3.80x | 2.3 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03836 | 82.592 | 90.208 | +6.91% | -0.80% | 0.64x | 2.6 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SOL/USD | 59.18 | 80.975 | 72.235 | +2.58% | -1.25% | 2.86x | 1.7 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | PUMP/USD | 0.002859 | 80.341 | 69.848 | +4.23% | -0.69% | 2.40x | 10.5 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.08e-06 | 80.149 | 73.945 | +3.06% | -1.76% | 9.43x | 4.9 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | WLD/USD | 0.26 | 79.004 | 82.864 | +10.83% | -0.61% | 0.92x | 7.7 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XMR/USD | 375.25 | 78.673 | 85.993 | +4.83% | -0.67% | 0.60x | 5.6 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0493858 | 78.603 | 69.188 | +3.13% | -1.12% | 10.75x | 1.6 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 69/100 | HIGH 65/100 | Watch | WATCH |
| 10 | PROS/USD | 0.5938 | 72.282 | 74.021 | +11.20% | +0.20% | 0.72x | 5.1 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | ETH/USD | 1532.66 | 69.194 | 61.554 | +1.19% | -1.47% | 7.16x | 3.6 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5923 | 64.633 | 54.483 | +0.29% | -0.97% | 26.08x | 5.1 | 2026-12-19T17:35:11.615854+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.116 | 178.0321 | -1.41% | 0.61x |
| 2 | NIGHT/USD | 90.208 | 0.03836 | -0.80% | 0.64x |
| 3 | XMR/USD | 85.993 | 375.25 | -0.67% | 0.60x |
| 4 | WLD/USD | 82.864 | 0.26 | -0.61% | 0.92x |
| 5 | PROS/USD | 74.021 | 0.5938 | +0.20% | 0.72x |
| 6 | PEPE/USD | 73.945 | 4.08e-06 | -1.76% | 9.43x |
| 7 | SOL/USD | 72.235 | 59.18 | -1.25% | 2.86x |
| 8 | LTC/USD | 71.760 | 42.85 | -0.60% | 3.80x |
| 9 | PUMP/USD | 69.848 | 0.002859 | -0.69% | 2.40x |
| 10 | XDG/USD | 69.188 | 0.0493858 | -1.12% | 10.75x |
| 11 | ETH/USD | 61.554 | 1532.66 | -1.47% | 7.16x |
| 12 | SUI/USD | 54.483 | 0.5923 | -0.97% | 26.08x |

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

- Persisted scans: 4702; predictions: 46288; observations: 2841315.
- Matured sampled outcomes across 1/6/24/48h: 136534; gap abstentions: 44654. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50517003856 · **Generation:** 4702 · **Legacy run:** 50517003856
**Main quote time:** 2026-12-19T17:35:17.421578+00:00 · **Legacy report time:** 2026-12-19T17:35:55.708258+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.0321 | 85.22 | -1.41% | 0.61x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | LTC/USD | 42.85 | 83.75 | -0.60% | 3.80x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03836 | 82.59 | -0.80% | 0.64x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 4 | SOL/USD | 59.18 | 80.98 | -1.25% | 2.86x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 5 | PUMP/USD | 0.002859 | 80.34 | -0.69% | 2.40x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 6 | PEPE/USD | 4.08e-06 | 80.15 | -1.76% | 9.43x | STRONG 70/100 | HIGH 65/100 | Do nothing |
| 7 | WLD/USD | 0.26 | 79.00 | -0.61% | 0.92x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | XMR/USD | 375.25 | 78.67 | -0.67% | 0.60x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0493858 | 78.60 | -1.12% | 10.75x | MODERATE 69/100 | HIGH 65/100 | Watch |
| 10 | PROS/USD | 0.5938 | 72.28 | +0.20% | 0.72x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 11 | ETH/USD | 1532.66 | 69.19 | -1.47% | 7.16x | MODERATE 65/100 | HIGH 65/100 | Do nothing |
| 12 | SUI/USD | 0.5923 | 64.63 | -0.97% | 26.08x | MODERATE 62/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VELO/USD | 0.001877 | 80.41 | +0.64% | 2.77x | 5056 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
