# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T18:14:08.741176+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47887300317
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a829ec314f715cbc8b6d8b714cd894d64542c319 (atomic ledger/results publication)
**Ledger generation:** 3422 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 318.43 | 114.025 | 94.026 | +6.77% | +1.00% | 2.75x | 11.9 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.939 | 112.460 | 89.712 | +6.28% | +1.55% | 3.02x | 10.0 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 3.652e-06 | 99.523 | 80.787 | +4.08% | +0.75% | 3.58x | 5.5 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 47728.8 | 83.334 | 75.257 | +2.90% | +0.58% | 1.52x | 0.0 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.79683 | 78.325 | 79.517 | +3.59% | +0.60% | 0.58x | 1.3 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BCH/USD | 185.98 | 74.483 | 60.898 | +3.10% | +0.96% | 1.88x | 6.4 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1462.18 | 73.772 | 70.129 | +2.20% | +0.53% | 1.10x | 0.5 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XLM/USD | 0.123269 | 73.049 | 69.675 | +3.02% | +0.97% | 0.85x | 5.2 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 3.8212 | 72.149 | 65.162 | +10.04% | +1.68% | 0.86x | 35.9 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | LTC/USD | 35.07 | 67.842 | 60.018 | +1.12% | +0.54% | 1.51x | 5.7 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.673 | 58.159 | 40.045 | +0.27% | +0.62% | 2.97x | 5.3 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5889 | 55.005 | 56.046 | +0.39% | +0.76% | 0.52x | 3.4 | 2026-12-07T18:13:58.469242+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.026 | 318.43 | +1.00% | 2.75x |
| 2 | VVV/USD | 89.712 | 24.939 | +1.55% | 3.02x |
| 3 | PEPE/USD | 80.787 | 3.652e-06 | +0.75% | 3.58x |
| 4 | XRP/USD | 79.517 | 0.79683 | +0.60% | 0.58x |
| 5 | XBT/USD | 75.257 | 47728.8 | +0.58% | 1.52x |
| 6 | ETH/USD | 70.129 | 1462.18 | +0.53% | 1.10x |
| 7 | XLM/USD | 69.675 | 0.123269 | +0.97% | 0.85x |
| 8 | PIEVERSE/USD | 65.162 | 3.8212 | +1.68% | 0.86x |
| 9 | BCH/USD | 60.898 | 185.98 | +0.96% | 1.88x |
| 10 | LTC/USD | 60.018 | 35.07 | +0.54% | 1.51x |
| 11 | SUI/USD | 56.046 | 0.5889 | +0.76% | 0.52x |
| 12 | AVAX/USD | 40.045 | 5.673 | +0.62% | 2.97x |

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

- Persisted scans: 3422; predictions: 31988; observations: 2075440.
- Matured sampled outcomes across 1/6/24/48h: 91279; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 628 (sampled only; not a success-rate estimate).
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

**Writer:** 47887300317 · **Generation:** 3422 · **Legacy run:** 47887300317
**Main quote time:** 2026-12-07T18:14:08.741176+00:00 · **Legacy report time:** 2026-12-07T18:14:49.126679+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 318.43 | 114.02 | +1.00% | 2.75x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.939 | 112.46 | +1.55% | 3.02x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.652e-06 | 99.52 | +0.75% | 3.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 47728.8 | 83.33 | +0.58% | 1.52x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD | 0.79683 | 78.32 | +0.60% | 0.58x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 6 | BCH/USD ⭐ | 185.98 | 74.48 | +0.96% | 1.88x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1462.18 | 73.77 | +0.53% | 1.10x | STRONG 82/100 | HIGH 62/100 | Watch |
| 8 | XLM/USD | 0.123269 | 73.05 | +0.97% | 0.85x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 9 | PIEVERSE/USD | 3.8212 | 72.15 | +1.68% | 0.86x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 10 | LTC/USD | 35.07 | 67.84 | +0.54% | 1.51x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | AVAX/USD | 5.673 | 58.16 | +0.62% | 2.97x | STRONG 84/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5889 | 55.01 | +0.76% | 0.52x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.65e-06 | 100.00 | +0.75% | 3.58x | 9104 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.943 | 96.50 | +1.55% | 3.02x | 9118 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 318.04 | 95.00 | +1.00% | 2.75x | 13166 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | FIGHT/USD | 0.02245 | 90.19 | +4.28% | 3.10x | 5253 | STRONG 85/100 | EXTREME 87/100 | Do nothing |
| 5 | XBT/USD ⭐ | 47766.8 | 86.01 | +0.58% | 1.52x | 178800 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1462.8 | 80.78 | +0.53% | 1.10x | 54132 | STRONG 85/100 | HIGH 62/100 | Watch |
| 7 | MON/USD | 0.00776 | 80.01 | +1.46% | 1.63x | 4559 | STRONG 80/100 | HIGH 66/100 | Consider small entry |
| 8 | BCH/USD ⭐ | 185.98 | 75.17 | +0.96% | 1.88x | 3928 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, VVV/USD, PEPE/USD, XBT/USD, BCH/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
