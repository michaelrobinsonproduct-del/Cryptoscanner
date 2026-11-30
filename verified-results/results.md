# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T03:49:22.490838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46348946701
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** df42a9e0129db509ce60e34d0bcb5ee41e192e69 (atomic ledger/results publication)
**Ledger generation:** 2393 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 769.93 | 86.088 | 69.171 | +2.60% | +0.38% | 3.12x | 8.1 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.9871 | 73.479 | 59.973 | +1.12% | +0.33% | 2.19x | 5.7 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0577725 | 73.152 | 57.015 | +0.58% | +0.23% | 6.47x | 1.4 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 67.36 | 69.157 | 69.241 | +2.25% | +0.43% | 0.78x | 3.0 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LINK/USD | 9.18364 | 68.186 | 53.315 | +0.40% | -0.03% | 6.90x | 4.7 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.05442 | 64.505 | 62.130 | +4.94% | -0.22% | 1.35x | 7.4 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ADA/USD | 0.144589 | 62.180 | 48.677 | +0.32% | -0.30% | 2.83x | 4.2 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 71.97 | 59.078 | 60.684 | +0.91% | +0.25% | 0.71x | 1.4 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1672.68 | 58.250 | 62.645 | +1.10% | +0.17% | 0.47x | 0.1 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 60407.6 | 57.928 | 60.288 | +0.76% | +0.18% | 0.68x | 0.0 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 185.9825 | 55.666 | 54.740 | +0.40% | -0.17% | 1.18x | 6.1 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.94488 | 54.762 | 59.899 | +0.76% | +0.48% | 0.24x | 0.8 | 2026-11-30T03:49:16.047274+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 69.241 | 67.36 | +0.43% | 0.78x |
| 2 | ZEC/USD | 69.171 | 769.93 | +0.38% | 3.12x |
| 3 | ETH/USD | 62.645 | 1672.68 | +0.17% | 0.47x |
| 4 | ZAMA/USD | 62.130 | 0.05442 | -0.22% | 1.35x |
| 5 | SOL/USD | 60.684 | 71.97 | +0.25% | 0.71x |
| 6 | XBT/USD | 60.288 | 60407.6 | +0.18% | 0.68x |
| 7 | NEAR/USD | 59.973 | 2.9871 | +0.33% | 2.19x |
| 8 | XRP/USD | 59.899 | 0.94488 | +0.48% | 0.24x |
| 9 | XDG/USD | 57.015 | 0.0577725 | +0.23% | 6.47x |
| 10 | TAO/USD | 54.740 | 185.9825 | -0.17% | 1.18x |
| 11 | LINK/USD | 53.315 | 9.18364 | -0.03% | 6.90x |
| 12 | ADA/USD | 48.677 | 0.144589 | -0.30% | 2.83x |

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

- Persisted scans: 2393; predictions: 21065; observations: 1449751.
- Matured sampled outcomes across 1/6/24/48h: 54118; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46348946701 · **Generation:** 2393 · **Legacy run:** 46348946701
**Main quote time:** 2026-11-30T03:49:22.490838+00:00 · **Legacy report time:** 2026-11-30T03:50:26.561908+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 769.93 | 86.09 | +0.38% | 3.12x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9871 | 73.48 | +0.33% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0577725 | 73.15 | +0.23% | 6.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 67.36 | 69.16 | +0.43% | 0.78x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | LINK/USD ⭐ | 9.18364 | 68.19 | -0.03% | 6.90x | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | ZAMA/USD | 0.05442 | 64.51 | -0.22% | 1.35x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 7 | ADA/USD | 0.144589 | 62.18 | -0.30% | 2.83x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 71.97 | 59.08 | +0.25% | 0.71x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1672.68 | 58.25 | +0.17% | 0.47x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD ⭐ | 60407.6 | 57.93 | +0.18% | 0.68x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 185.9825 | 55.67 | -0.17% | 1.18x | WEAK 38/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.94488 | 54.76 | +0.48% | 0.24x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.18906 | 65.00 | +0.25% | 51.17x | 7199 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9883 | 64.72 | +0.29% | 6.66x | 13330 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0578114 | 64.42 | +0.36% | 9.23x | 7865 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 60388.9 | 62.19 | +0.23% | 1.20x | 149458 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, XDG/USD, LINK/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
