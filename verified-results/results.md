# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T09:04:07.737169+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48266162250
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d9b9d9a32f0c9460356bd05316996f91aea71066 (atomic ledger/results publication)
**Ledger generation:** 3524 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.80016 | 81.050 | 65.217 | +1.48% | +0.17% | 6.96x | 0.2 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XBT/USD | 48440.1 | 80.190 | 71.956 | +2.42% | +0.41% | 1.62x | 0.0 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1443.08 | 77.731 | 62.169 | +1.03% | +0.11% | 10.76x | 0.1 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 60.88 | 74.615 | 71.766 | +2.63% | +0.58% | 1.00x | 3.3 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADA/USD | 0.128827 | 69.574 | 53.488 | +1.02% | +0.22% | 2.70x | 5.2 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 6 | APE/USD | 0.04288 | 67.334 | 69.393 | +6.48% | -0.42% | 1.00x | 16.3 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | SOL/USD | 60.49 | 64.847 | 63.675 | +1.36% | +0.15% | 1.04x | 1.7 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.08824 | 60.178 | 71.785 | +11.39% | -1.02% | 0.35x | 19.3 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.121779 | 59.662 | 46.497 | +0.42% | +0.34% | 2.14x | 2.5 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0487 | 58.089 | 50.688 | +0.36% | +0.07% | 1.70x | 0.4 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 449.24 | 53.143 | 39.910 | +0.74% | +0.00% | 2.32x | 3.8 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.694 | 52.178 | 36.564 | +0.32% | +0.12% | 3.43x | 5.3 | 2026-12-09T09:03:58.773976+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 71.956 | 48440.1 | +0.41% | 1.62x |
| 2 | USELESS/USD | 71.785 | 0.08824 | -1.02% | 0.35x |
| 3 | HYPE/USD | 71.766 | 60.88 | +0.58% | 1.00x |
| 4 | APE/USD | 69.393 | 0.04288 | -0.42% | 1.00x |
| 5 | XRP/USD | 65.217 | 0.80016 | +0.17% | 6.96x |
| 6 | SOL/USD | 63.675 | 60.49 | +0.15% | 1.04x |
| 7 | ETH/USD | 62.169 | 1443.08 | +0.11% | 10.76x |
| 8 | ADA/USD | 53.488 | 0.128827 | +0.22% | 2.70x |
| 9 | XDG/USD | 50.688 | 0.0487 | +0.07% | 1.70x |
| 10 | XLM/USD | 46.497 | 0.121779 | +0.34% | 2.14x |
| 11 | BNB/USD | 39.910 | 449.24 | +0.00% | 2.32x |
| 12 | AVAX/USD | 36.564 | 5.694 | +0.12% | 3.43x |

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

- Persisted scans: 3524; predictions: 33016; observations: 2135985.
- Matured sampled outcomes across 1/6/24/48h: 93163; gap abstentions: 35749. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48266162250 · **Generation:** 3524 · **Legacy run:** 48266162250
**Main quote time:** 2026-12-09T09:04:07.737169+00:00 · **Legacy report time:** 2026-12-09T09:04:40.038974+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.80016 | 81.05 | +0.17% | 6.96x | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 48440.1 | 80.19 | +0.41% | 1.62x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1443.08 | 77.73 | +0.11% | 10.76x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 60.88 | 74.61 | +0.58% | 1.00x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD | 0.128827 | 69.57 | +0.22% | 2.70x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | APE/USD | 0.04288 | 67.33 | -0.42% | 1.00x | WEAK 39/100 | VERY_HIGH 79/100 | Watch |
| 7 | SOL/USD ⭐ | 60.49 | 64.85 | +0.15% | 1.04x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 8 | USELESS/USD | 0.08824 | 60.18 | -1.02% | 0.35x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 9 | XLM/USD | 0.121779 | 59.66 | +0.34% | 2.14x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0487 | 58.09 | +0.07% | 1.70x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 449.24 | 53.14 | +0.00% | 2.32x | STRONG 72/100 | HIGH 60/100 | Watch |
| 12 | AVAX/USD | 5.694 | 52.18 | +0.12% | 3.43x | STRONG 71/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48436.9 | 84.67 | +0.41% | 1.62x | 135396 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.7995 | 76.72 | +0.17% | 6.96x | 27404 | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1442.6 | 72.14 | +0.11% | 10.76x | 45453 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 60.53 | 66.41 | +0.15% | 1.04x | 39998 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, XBT/USD, ETH/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
