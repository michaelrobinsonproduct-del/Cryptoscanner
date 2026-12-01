# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T13:47:29.407383+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46659570468
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** bae8463ff32b04048a9035f0fe1ac623c2a18894 (atomic ledger/results publication)
**Ledger generation:** 2594 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 11s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.465 | 86.859 | 82.182 | +4.47% | +0.56% | 1.19x | 8.2 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8292 | 86.131 | 77.125 | +11.20% | +1.60% | 1.10x | 15.7 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 60658.4 | 81.345 | 68.165 | +1.88% | -0.36% | 4.04x | 0.0 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.05408 | 75.396 | 80.165 | +8.53% | -1.58% | 1.31x | 5.5 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | MODERATE 58/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 3.2322 | 72.866 | 73.497 | +3.02% | -0.44% | 1.16x | 5.3 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ETH/USD | 1702.67 | 72.088 | 71.462 | +2.36% | -0.39% | 1.26x | 0.1 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.109 | 71.885 | 80.461 | +5.01% | -0.37% | 0.33x | 9.2 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ADA/USD | 0.150555 | 69.796 | 64.785 | +2.30% | -0.15% | 1.58x | 5.3 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 73.26 | 67.462 | 61.753 | +1.06% | -0.18% | 1.66x | 1.4 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95019 | 61.391 | 60.853 | +0.88% | -0.13% | 1.12x | 0.6 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 11 | HYPE/USD | 69.48 | 60.181 | 69.110 | +2.22% | -0.42% | 0.32x | 2.9 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SYRUP/USD | 0.07588 | 59.231 | 64.688 | +8.34% | -0.48% | 0.70x | 25.1 | 2026-12-01T13:47:18.012258+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.182 | 25.465 | +0.56% | 1.19x |
| 2 | ENA/USD | 80.461 | 0.109 | -0.37% | 0.33x |
| 3 | SKY/USD | 80.165 | 0.05408 | -1.58% | 1.31x |
| 4 | TRUMP/USD | 77.125 | 0.8292 | +1.60% | 1.10x |
| 5 | NEAR/USD | 73.497 | 3.2322 | -0.44% | 1.16x |
| 6 | ETH/USD | 71.462 | 1702.67 | -0.39% | 1.26x |
| 7 | HYPE/USD | 69.110 | 69.48 | -0.42% | 0.32x |
| 8 | XBT/USD | 68.165 | 60658.4 | -0.36% | 4.04x |
| 9 | ADA/USD | 64.785 | 0.150555 | -0.15% | 1.58x |
| 10 | SYRUP/USD | 64.688 | 0.07588 | -0.48% | 0.70x |
| 11 | SOL/USD | 61.753 | 73.26 | -0.18% | 1.66x |
| 12 | XRP/USD | 60.853 | 0.95019 | -0.13% | 1.12x |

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

- Persisted scans: 2594; predictions: 23324; observations: 1572284.
- Matured sampled outcomes across 1/6/24/48h: 61806; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46659570468 · **Generation:** 2594 · **Legacy run:** 46659570468
**Main quote time:** 2026-12-01T13:47:29.407383+00:00 · **Legacy report time:** 2026-12-01T13:48:24.442477+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.465 | 86.86 | +0.56% | 1.19x | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8292 | 86.13 | +1.60% | 1.10x | STRONG 83/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 60658.4 | 81.34 | -0.36% | 4.04x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.05408 | 75.40 | -1.58% | 1.31x | MODERATE 58/100 | HIGH 65/100 | Do nothing |
| 5 | NEAR/USD | 3.2322 | 72.87 | -0.44% | 1.16x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD | 1702.67 | 72.09 | -0.39% | 1.26x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD | 0.109 | 71.89 | -0.37% | 0.33x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | ADA/USD | 0.150555 | 69.80 | -0.15% | 1.58x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 73.26 | 67.46 | -0.18% | 1.66x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.95019 | 61.39 | -0.13% | 1.12x | WEAK 41/100 | HIGH 68/100 | Watch |
| 11 | HYPE/USD | 69.48 | 60.18 | -0.42% | 0.32x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | SYRUP/USD | 0.07588 | 59.23 | -0.48% | 0.70x | WEAK 25/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.465 | 87.43 | +0.56% | 1.19x | 11134 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.83 | 81.21 | +1.60% | 1.10x | 7866 | STRONG 81/100 | HIGH 68/100 | Watch |
| 3 | SENT/USD | 0.025764 | 72.15 | +0.16% | 1.74x | 4211 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
