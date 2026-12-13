# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T22:41:14.868168+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49173268972
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ff99e550ed36d7e762305433940a53a572e9ef0f (atomic ledger/results publication)
**Ledger generation:** 4047 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 724.05 | 81.922 | 63.481 | +1.41% | +0.69% | 6.42x | 2.8 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1471.4 | 78.642 | 61.637 | +0.95% | +0.40% | 2.81x | 0.1 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XPL/USD | 0.02725 | 76.307 | 68.820 | +6.70% | -1.50% | 3.18x | 18.3 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SOL/USD | 57.51 | 73.549 | 59.280 | +0.74% | +0.42% | 2.22x | 1.7 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 61.54 | 73.511 | 80.752 | +3.79% | +0.29% | 0.13x | 1.6 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5058 | 72.741 | 62.828 | +1.32% | +0.52% | 1.73x | 2.8 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 47779.1 | 63.124 | 57.584 | +0.37% | +0.31% | 1.40x | 0.0 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78538 | 58.512 | 61.940 | +1.06% | +0.35% | 0.48x | 0.9 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0477715 | 57.748 | 40.549 | +0.45% | +0.44% | 5.30x | 3.6 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 148.2526 | 55.056 | 38.403 | +0.33% | +0.33% | 2.52x | 7.6 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TRX/USD | 0.276305 | 46.154 | 43.258 | +1.31% | +0.10% | 1.24x | 1.7 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04712 | 40.117 | 34.404 | +0.55% | +0.17% | 1.49x | 4.2 | 2026-12-13T22:41:08.561727+00:00 | Not calibrated | MODERATE 55/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 80.752 | 61.54 | +0.29% | 0.13x |
| 2 | XPL/USD | 68.820 | 0.02725 | -1.50% | 3.18x |
| 3 | ZEC/USD | 63.481 | 724.05 | +0.69% | 6.42x |
| 4 | NEAR/USD | 62.828 | 2.5058 | +0.52% | 1.73x |
| 5 | XRP/USD | 61.940 | 0.78538 | +0.35% | 0.48x |
| 6 | ETH/USD | 61.637 | 1471.4 | +0.40% | 2.81x |
| 7 | SOL/USD | 59.280 | 57.51 | +0.42% | 2.22x |
| 8 | XBT/USD | 57.584 | 47779.1 | +0.31% | 1.40x |
| 9 | TRX/USD | 43.258 | 0.276305 | +0.10% | 1.24x |
| 10 | XDG/USD | 40.549 | 0.0477715 | +0.44% | 5.30x |
| 11 | TAO/USD | 38.403 | 148.2526 | +0.33% | 2.52x |
| 12 | HBAR/USD | 34.404 | 0.04712 | +0.17% | 1.49x |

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

- Persisted scans: 4047; predictions: 38792; observations: 2448650.
- Matured sampled outcomes across 1/6/24/48h: 114379; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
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

**Writer:** 49173268972 · **Generation:** 4047 · **Legacy run:** 49173268972
**Main quote time:** 2026-12-13T22:41:14.868168+00:00 · **Legacy report time:** 2026-12-13T22:42:11.108456+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 724.05 | 81.92 | +0.69% | 6.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1471.4 | 78.64 | +0.40% | 2.81x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | XPL/USD | 0.02725 | 76.31 | -1.50% | 3.18x | MODERATE 63/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SOL/USD | 57.51 | 73.55 | +0.42% | 2.22x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD | 61.54 | 73.51 | +0.29% | 0.13x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 2.5058 | 72.74 | +0.52% | 1.73x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD | 47779.1 | 63.12 | +0.31% | 1.40x | STRONG 77/100 | HIGH 55/100 | Watch |
| 8 | XRP/USD | 0.78538 | 58.51 | +0.35% | 0.48x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0477715 | 57.75 | +0.44% | 5.30x | STRONG 84/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 148.2526 | 55.06 | +0.33% | 2.52x | STRONG 83/100 | HIGH 55/100 | Watch |
| 11 | TRX/USD | 0.276305 | 46.15 | +0.10% | 1.24x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 12 | HBAR/USD | 0.04712 | 40.12 | +0.17% | 1.49x | MODERATE 55/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD | 0.5562 | 73.61 | +0.49% | 1.21x | 9110 | STRONG 72/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD ⭐ | 723.97 | 73.59 | +0.69% | 6.42x | 10949 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD | 0.85189 | 72.35 | +0.39% | 1.76x | 34642 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
