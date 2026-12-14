# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T07:51:02.268798+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49237800393
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3676801d927e6722b0d56d60d85ea2ebb5fd174c (atomic ledger/results publication)
**Ledger generation:** 4084 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0075 | 80.469 | 69.437 | +10.95% | -0.79% | 3.19x | 26.7 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CRO/USD | 0.03592 | 80.464 | 66.183 | +8.95% | +1.44% | 1.71x | 22.2 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09483 | 63.477 | 50.002 | +2.02% | -0.30% | 5.27x | 9.5 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MORPHO/USD | 1.3582 | 59.670 | 51.776 | +3.64% | +0.17% | 1.71x | 9.0 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SOL/USD | 57.71 | 58.321 | 57.546 | +0.49% | -0.28% | 1.22x | 1.7 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04799 | 56.794 | 42.106 | +1.65% | -0.06% | 2.57x | 4.2 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.07966 | 55.565 | 62.280 | +5.61% | -0.74% | 0.70x | 16.3 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1480.58 | 54.873 | 60.417 | +0.78% | -0.15% | 0.52x | 0.1 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03814 | 52.532 | 40.905 | +0.26% | +0.03% | 2.15x | 2.6 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5639 | 49.422 | 40.368 | +1.37% | -0.19% | 2.00x | 3.6 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 11 | LINK/USD | 7.29352 | 47.005 | 45.095 | +1.19% | -0.07% | 1.22x | 2.7 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XPL/USD | 0.02707 | 42.680 | 49.956 | +2.97% | +0.00% | 0.27x | 7.4 | 2026-12-14T07:50:54.459059+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.437 | 0.0075 | -0.79% | 3.19x |
| 2 | CRO/USD | 66.183 | 0.03592 | +1.44% | 1.71x |
| 3 | TRUST/USD | 62.280 | 0.07966 | -0.74% | 0.70x |
| 4 | ETH/USD | 60.417 | 1480.58 | -0.15% | 0.52x |
| 5 | SOL/USD | 57.546 | 57.71 | -0.28% | 1.22x |
| 6 | MORPHO/USD | 51.776 | 1.3582 | +0.17% | 1.71x |
| 7 | ALGO/USD | 50.002 | 0.09483 | -0.30% | 5.27x |
| 8 | XPL/USD | 49.956 | 0.02707 | +0.00% | 0.27x |
| 9 | LINK/USD | 45.095 | 7.29352 | -0.07% | 1.22x |
| 10 | HBAR/USD | 42.106 | 0.04799 | -0.06% | 2.57x |
| 11 | NIGHT/USD | 40.905 | 0.03814 | +0.03% | 2.15x |
| 12 | DOT/USD | 40.368 | 0.5639 | -0.19% | 2.00x |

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

- Persisted scans: 4084; predictions: 39206; observations: 2470924.
- Matured sampled outcomes across 1/6/24/48h: 116160; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49237800393 · **Generation:** 4084 · **Legacy run:** 49237800393
**Main quote time:** 2026-12-14T07:51:02.268798+00:00 · **Legacy report time:** 2026-12-14T07:51:43.911288+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0075 | 80.47 | -0.79% | 3.19x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 2 | CRO/USD | 0.03592 | 80.46 | +1.44% | 1.71x | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD | 0.09483 | 63.48 | -0.30% | 5.27x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | MORPHO/USD ⭐ | 1.3582 | 59.67 | +0.17% | 1.71x | STRONG 75/100 | HIGH 67/100 | Watch |
| 5 | SOL/USD | 57.71 | 58.32 | -0.28% | 1.22x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | HBAR/USD | 0.04799 | 56.79 | -0.06% | 2.57x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 7 | TRUST/USD | 0.07966 | 55.56 | -0.74% | 0.70x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 8 | ETH/USD | 1480.58 | 54.87 | -0.15% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | NIGHT/USD | 0.03814 | 52.53 | +0.03% | 2.15x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | DOT/USD | 0.5639 | 49.42 | -0.19% | 2.00x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 11 | LINK/USD | 7.29352 | 47.01 | -0.07% | 1.22x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | XPL/USD | 0.02707 | 42.68 | +0.00% | 0.27x | WEAK 41/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MORPHO/USD ⭐ | 1.3582 | 63.50 | +0.17% | 1.71x | 1649 | STRONG 77/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MORPHO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
