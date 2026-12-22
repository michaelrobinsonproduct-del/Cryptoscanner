# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T21:44:58.513112+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51176748352
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 87a7a2050c3aa36ce0bf9fad04ec674cc3a70b95 (atomic ledger/results publication)
**Ledger generation:** 5071 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47665.4 | 97.492 | 95.082 | +5.93% | +0.16% | 1.16x | 2.8 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SOL/USD | 60.58 | 93.707 | 85.691 | +4.50% | +0.28% | 1.66x | 1.7 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0507797 | 91.765 | 99.990 | +6.47% | -0.18% | 0.27x | 0.0 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2551 | 88.590 | 78.438 | +3.60% | +1.07% | 1.48x | 3.5 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10549 | 88.421 | 96.204 | +9.44% | +0.03% | 0.21x | 7.6 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | STRK/USD | 0.05309 | 87.147 | 79.815 | +9.04% | -1.53% | 3.75x | 15.1 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | LTC/USD | 43.22 | 86.981 | 79.817 | +3.74% | -0.21% | 1.82x | 2.3 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 68.27 | 83.735 | 86.833 | +4.76% | -0.25% | 0.81x | 2.9 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1539.13 | 83.357 | 80.107 | +3.59% | +0.57% | 1.04x | 0.1 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ONDO/USD | 0.15549 | 82.081 | 86.867 | +5.29% | -0.41% | 0.72x | 10.3 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | QNT/USD | 122.84 | 72.927 | 76.144 | +6.20% | +1.03% | 0.16x | 7.3 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | LUNA/USD | 3.833e-05 | 72.919 | 75.210 | +6.68% | +0.76% | 0.39x | 2.6 | 2026-12-22T21:44:50.824880+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.990 | 0.0507797 | -0.18% | 0.27x |
| 2 | ALGO/USD | 96.204 | 0.10549 | +0.03% | 0.21x |
| 3 | XBT/USD | 95.082 | 47665.4 | +0.16% | 1.16x |
| 4 | ONDO/USD | 86.867 | 0.15549 | -0.41% | 0.72x |
| 5 | HYPE/USD | 86.833 | 68.27 | -0.25% | 0.81x |
| 6 | SOL/USD | 85.691 | 60.58 | +0.28% | 1.66x |
| 7 | ETH/USD | 80.107 | 1539.13 | +0.57% | 1.04x |
| 8 | LTC/USD | 79.817 | 43.22 | -0.21% | 1.82x |
| 9 | STRK/USD | 79.815 | 0.05309 | -1.53% | 3.75x |
| 10 | NEAR/USD | 78.438 | 2.2551 | +1.07% | 1.48x |
| 11 | QNT/USD | 76.144 | 122.84 | +1.03% | 0.16x |
| 12 | LUNA/USD | 75.210 | 3.833e-05 | +0.76% | 0.39x |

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

- Persisted scans: 5071; predictions: 49477; observations: 3063006.
- Matured sampled outcomes across 1/6/24/48h: 144516; gap abstentions: 49283. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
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

**Writer:** 51176748352 · **Generation:** 5071 · **Legacy run:** 51176748352
**Main quote time:** 2026-12-22T21:44:58.513112+00:00 · **Legacy report time:** 2026-12-22T21:45:52.725238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47665.4 | 97.49 | +0.16% | 1.16x | STRONG 74/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD | 60.58 | 93.71 | +0.28% | 1.66x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0507797 | 91.77 | -0.18% | 0.27x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.2551 | 88.59 | +1.07% | 1.48x | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | ALGO/USD | 0.10549 | 88.42 | +0.03% | 0.21x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | STRK/USD ⭐ | 0.05309 | 87.15 | -1.53% | 3.75x | STRONG 79/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | LTC/USD | 43.22 | 86.98 | -0.21% | 1.82x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 68.27 | 83.73 | -0.25% | 0.81x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1539.13 | 83.36 | +0.57% | 1.04x | STRONG 77/100 | HIGH 62/100 | Watch |
| 10 | ONDO/USD ⭐ | 0.15549 | 82.08 | -0.41% | 0.72x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 11 | QNT/USD | 122.84 | 72.93 | +1.03% | 0.16x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 12 | LUNA/USD | 3.833e-05 | 72.92 | +0.76% | 0.39x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.2562 | 92.97 | +1.72% | 1.88x | 16969 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | INJ/USD | 5.07 | 87.37 | +0.36% | 2.81x | 3688 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ONDO/USD ⭐ | 0.1554 | 87.20 | +0.61% | 1.09x | 22282 | STRONG 84/100 | HIGH 68/100 | Watch |
| 4 | STRK/USD ⭐ | 0.05326 | 83.52 | +1.33% | 1.52x | 6754 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 5 | BNB/USD | 458.49 | 78.99 | +0.09% | 1.51x | 3571 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, STRK/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
