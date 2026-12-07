# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T14:13:48.909661+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47838539742
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bc7ca20e2f25248576794b60dca6dd5d868ec847 (atomic ledger/results publication)
**Ledger generation:** 3398 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 314.75 | 90.263 | 86.941 | +5.54% | +0.04% | 1.31x | 13.7 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ADA/USD | 0.129566 | 71.119 | 56.586 | +0.52% | -0.09% | 2.95x | 4.2 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BCH/USD | 185.34 | 69.719 | 55.478 | +2.74% | -0.15% | 8.08x | 8.1 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | A/USD | 0.05636 | 69.060 | 63.597 | +8.41% | +0.37% | 1.36x | 25.0 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | AKE/USD | 0.00053561 | 67.721 | 58.278 | +11.50% | +1.56% | 1.16x | 37.7 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.592e-06 | 63.662 | 68.776 | +2.37% | -0.42% | 0.70x | 5.6 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ETH/USD | 1457.32 | 62.903 | 67.613 | +1.86% | +0.08% | 0.49x | 0.8 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78276 | 62.815 | 67.148 | +1.76% | -0.31% | 0.72x | 0.4 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XLM/USD | 0.122379 | 61.280 | 63.989 | +2.27% | +0.08% | 0.69x | 4.1 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.265616 | 59.482 | 59.288 | +0.68% | -0.09% | 1.07x | 0.5 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | KAS/USD | 0.02649 | 58.669 | 45.173 | +1.53% | -0.30% | 12.19x | 11.3 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XBT/USD | 46650.5 | 53.186 | 58.984 | +0.57% | +0.06% | 0.39x | 0.0 | 2026-12-07T14:13:40.262679+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 86.941 | 314.75 | +0.04% | 1.31x |
| 2 | PEPE/USD | 68.776 | 3.592e-06 | -0.42% | 0.70x |
| 3 | ETH/USD | 67.613 | 1457.32 | +0.08% | 0.49x |
| 4 | XRP/USD | 67.148 | 0.78276 | -0.31% | 0.72x |
| 5 | XLM/USD | 63.989 | 0.122379 | +0.08% | 0.69x |
| 6 | A/USD | 63.597 | 0.05636 | +0.37% | 1.36x |
| 7 | TRX/USD | 59.288 | 0.265616 | -0.09% | 1.07x |
| 8 | XBT/USD | 58.984 | 46650.5 | +0.06% | 0.39x |
| 9 | AKE/USD | 58.278 | 0.00053561 | +1.56% | 1.16x |
| 10 | ADA/USD | 56.586 | 0.129566 | -0.09% | 2.95x |
| 11 | BCH/USD | 55.478 | 185.34 | -0.15% | 8.08x |
| 12 | KAS/USD | 45.173 | 0.02649 | -0.30% | 12.19x |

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

- Persisted scans: 3398; predictions: 31700; observations: 2061048.
- Matured sampled outcomes across 1/6/24/48h: 90219; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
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

**Writer:** 47838539742 · **Generation:** 3398 · **Legacy run:** 47838539742
**Main quote time:** 2026-12-07T14:13:48.909661+00:00 · **Legacy report time:** 2026-12-07T14:14:21.339903+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 314.75 | 90.26 | +0.04% | 1.31x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | ADA/USD | 0.129566 | 71.12 | -0.09% | 2.95x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | BCH/USD | 185.34 | 69.72 | -0.15% | 8.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | A/USD ⭐ | 0.05636 | 69.06 | +0.37% | 1.36x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 5 | AKE/USD ⭐ | 0.00053561 | 67.72 | +1.56% | 1.16x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 6 | PEPE/USD | 3.592e-06 | 63.66 | -0.42% | 0.70x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 7 | ETH/USD | 1457.32 | 62.90 | +0.08% | 0.49x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.78276 | 62.81 | -0.31% | 0.72x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XLM/USD | 0.122379 | 61.28 | +0.08% | 0.69x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.265616 | 59.48 | -0.09% | 1.07x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | KAS/USD | 0.02649 | 58.67 | -0.30% | 12.19x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 12 | XBT/USD | 46650.5 | 53.19 | +0.06% | 0.39x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00053652 | 76.62 | +1.56% | 1.16x | 5107 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 2 | XPL/USD | 0.02412 | 71.47 | +2.26% | 2.00x | 6152 | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 3 | A/USD ⭐ | 0.05636 | 59.78 | +0.37% | 1.36x | 1029 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** A/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
