# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T08:26:22.699473+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48951609477
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 08937a5ad575770250e0113fef632977b69b9fb0 (atomic ledger/results publication)
**Ledger generation:** 3882 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 744.86 | 78.242 | 81.186 | +3.89% | +0.37% | 0.52x | 2.1 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ETH/USD | 1460.98 | 76.536 | 60.851 | +0.84% | +0.14% | 2.73x | 0.1 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1316 | 72.058 | 72.597 | +10.13% | -0.15% | 1.02x | 7.6 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | XBT/USD | 47517.2 | 71.894 | 63.707 | +1.25% | +0.03% | 1.81x | 0.0 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SUI/USD | 0.585 | 68.421 | 56.983 | +1.35% | +0.36% | 1.96x | 3.4 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 57.87 | 66.511 | 61.223 | +1.01% | +0.03% | 1.51x | 1.7 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78006 | 66.428 | 60.142 | +0.77% | +0.12% | 1.57x | 0.5 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SYRUP/USD | 0.07015 | 60.595 | 55.827 | +4.51% | +0.37% | 1.29x | 14.3 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | LINK/USD | 7.27371 | 57.465 | 56.698 | +0.63% | +0.20% | 0.98x | 2.2 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04702 | 56.039 | 40.188 | +0.84% | +0.17% | 4.71x | 4.3 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 11 | UNI/USD | 3.7904 | 55.830 | 39.879 | +0.50% | +0.19% | 53.14x | 3.4 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.852 | 54.842 | 59.853 | +3.03% | +0.22% | 0.39x | 3.4 | 2026-12-12T08:26:14.486820+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.186 | 744.86 | +0.37% | 0.52x |
| 2 | PONS/USD | 72.597 | 0.1316 | -0.15% | 1.02x |
| 3 | XBT/USD | 63.707 | 47517.2 | +0.03% | 1.81x |
| 4 | SOL/USD | 61.223 | 57.87 | +0.03% | 1.51x |
| 5 | ETH/USD | 60.851 | 1460.98 | +0.14% | 2.73x |
| 6 | XRP/USD | 60.142 | 0.78006 | +0.12% | 1.57x |
| 7 | AVAX/USD | 59.853 | 5.852 | +0.22% | 0.39x |
| 8 | SUI/USD | 56.983 | 0.585 | +0.36% | 1.96x |
| 9 | LINK/USD | 56.698 | 7.27371 | +0.20% | 0.98x |
| 10 | SYRUP/USD | 55.827 | 0.07015 | +0.37% | 1.29x |
| 11 | HBAR/USD | 40.188 | 0.04702 | +0.17% | 4.71x |
| 12 | UNI/USD | 39.879 | 3.7904 | +0.19% | 53.14x |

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

- Persisted scans: 3882; predictions: 36821; observations: 2349367.
- Matured sampled outcomes across 1/6/24/48h: 106456; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 793 (sampled only; not a success-rate estimate).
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

**Writer:** 48951609477 · **Generation:** 3882 · **Legacy run:** 48951609477
**Main quote time:** 2026-12-12T08:26:22.699473+00:00 · **Legacy report time:** 2026-12-12T08:27:02.728871+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 744.86 | 78.24 | +0.37% | 0.52x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 2 | ETH/USD ⭐ | 1460.98 | 76.54 | +0.14% | 2.73x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | PONS/USD | 0.1316 | 72.06 | -0.15% | 1.02x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 4 | XBT/USD | 47517.2 | 71.89 | +0.03% | 1.81x | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | SUI/USD ⭐ | 0.585 | 68.42 | +0.36% | 1.96x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 57.87 | 66.51 | +0.03% | 1.51x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.78006 | 66.43 | +0.12% | 1.57x | STRONG 78/100 | HIGH 55/100 | Watch |
| 8 | SYRUP/USD ⭐ | 0.07015 | 60.60 | +0.37% | 1.29x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 9 | LINK/USD | 7.27371 | 57.47 | +0.20% | 0.98x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | HBAR/USD | 0.04702 | 56.04 | +0.17% | 4.71x | STRONG 73/100 | HIGH 60/100 | Watch |
| 11 | UNI/USD | 3.7904 | 55.83 | +0.19% | 53.14x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | AVAX/USD | 5.852 | 54.84 | +0.22% | 0.39x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07015 | 71.82 | +0.37% | 1.29x | 2486 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 2 | ETH/USD ⭐ | 1461.33 | 69.59 | +0.14% | 2.73x | 35653 | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.585 | 66.27 | +0.36% | 1.96x | 4340 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.78007 | 63.65 | +0.12% | 1.57x | 24747 | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD | 0.047803 | 59.02 | +0.24% | 1.17x | 4904 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, SUI/USD, XRP/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
