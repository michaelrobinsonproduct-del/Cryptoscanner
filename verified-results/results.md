# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T02:20:18.295177+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47466325791
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 88ecc1ce583ed1bf8b0717923f6d42d05e51a25b (atomic ledger/results publication)
**Ledger generation:** 3070 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03526 | 105.546 | 90.043 | +9.88% | +3.10% | 1.00x | 19.9 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.6996 | 79.742 | 42.328 | +1.51% | +4.76% | 2.36x | 17.2 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | VELO/USD | 0.002009 | 77.632 | 66.158 | +7.43% | +3.18% | 0.56x | 20.0 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 64/100 | EXTREME 98/100 | Do nothing | WATCH |
| 4 | LTC/USD | 34.09 | 69.270 | 61.430 | +1.34% | +2.80% | 0.39x | 5.9 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | BNB/USD | 431.14 | 65.232 | 56.168 | +0.33% | +2.27% | 0.77x | 2.3 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | CT/USD | 0.128 | 64.422 | 37.711 | +3.14% | +2.81% | 2.27x | 31.3 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ASTER/USD | 0.35167 | 52.480 | 42.453 | +3.30% | +1.85% | 1.08x | 37.2 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | PYTH/USD | 0.0379 | 50.720 | 25.202 | +0.45% | +3.41% | 1.85x | 21.0 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | SKY/USD | 0.04105 | 41.134 | 44.073 | +2.62% | +1.14% | 0.14x | 17.1 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | TON/USD | 0.692 | 40.143 | 30.414 | +0.73% | +1.62% | 1.17x | 29.0 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | BILL/USD | 0.003218 | 39.624 | 31.653 | +1.20% | +1.39% | 1.10x | 18.7 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.81965 | 35.836 | 39.578 | +2.01% | -0.43% | 0.84x | 37.1 | 2026-12-05T02:20:11.727246+00:00 | Not calibrated | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 90.043 | 0.03526 | +3.10% | 1.00x |
| 2 | VELO/USD | 66.158 | 0.002009 | +3.18% | 0.56x |
| 3 | LTC/USD | 61.430 | 34.09 | +2.80% | 0.39x |
| 4 | BNB/USD | 56.168 | 431.14 | +2.27% | 0.77x |
| 5 | SKY/USD | 44.073 | 0.04105 | +1.14% | 0.14x |
| 6 | ASTER/USD | 42.453 | 0.35167 | +1.85% | 1.08x |
| 7 | TRUMP/USD | 42.328 | 0.6996 | +4.76% | 2.36x |
| 8 | DGAI/USD | 39.578 | 0.81965 | -0.43% | 0.84x |
| 9 | CT/USD | 37.711 | 0.128 | +2.81% | 2.27x |
| 10 | BILL/USD | 31.653 | 0.003218 | +1.39% | 1.10x |
| 11 | TON/USD | 30.414 | 0.692 | +1.62% | 1.17x |
| 12 | PYTH/USD | 25.202 | 0.0379 | +3.41% | 1.85x |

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

- Persisted scans: 3070; predictions: 27855; observations: 1861886.
- Matured sampled outcomes across 1/6/24/48h: 77126; gap abstentions: 30785. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47466325791 · **Generation:** 3070 · **Legacy run:** 47466325791
**Main quote time:** 2026-12-05T02:20:18.295177+00:00 · **Legacy report time:** 2026-12-05T02:20:44.409927+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03526 | 105.55 | +3.10% | 1.00x | STRONG 90/100 | VERY_HIGH 78/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.6996 | 79.74 | +4.76% | 2.36x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 3 | VELO/USD | 0.002009 | 77.63 | +3.18% | 0.56x | MODERATE 64/100 | EXTREME 98/100 | Do nothing |
| 4 | LTC/USD | 34.09 | 69.27 | +2.80% | 0.39x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | BNB/USD | 431.14 | 65.23 | +2.27% | 0.77x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | CT/USD ⭐ | 0.128 | 64.42 | +2.81% | 2.27x | STRONG 87/100 | VERY_HIGH 79/100 | Watch |
| 7 | ASTER/USD ⭐ | 0.35167 | 52.48 | +1.85% | 1.08x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 8 | PYTH/USD | 0.0379 | 50.72 | +3.41% | 1.85x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 9 | SKY/USD | 0.04105 | 41.13 | +1.14% | 0.14x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 10 | TON/USD | 0.692 | 40.14 | +1.62% | 1.17x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 11 | BILL/USD ⭐ | 0.003218 | 39.62 | +1.39% | 1.10x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 12 | DGAI/USD | 0.81965 | 35.84 | -0.43% | 0.84x | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03497 | 93.01 | +3.10% | 1.00x | 17099 | STRONG 87/100 | VERY_HIGH 78/100 | Watch |
| 2 | EUL/USD | 0.762 | 75.55 | +4.13% | 1.02x | 2161 | MODERATE 63/100 | EXTREME 89/100 | Do nothing |
| 3 | CT/USD ⭐ | 0.128 | 73.58 | +2.81% | 2.27x | 2797 | STRONG 92/100 | VERY_HIGH 79/100 | Watch |
| 4 | ASTER/USD ⭐ | 0.35037 | 67.62 | +1.85% | 1.08x | 8010 | STRONG 74/100 | HIGH 68/100 | Watch |
| 5 | TRUMP/USD ⭐ | 0.7023 | 64.48 | +4.76% | 2.36x | 8197 | STRONG 87/100 | VERY_HIGH 77/100 | Watch |
| 6 | AUD/USD | 0.65756 | 56.07 | +0.09% | 3.48x | 9446 | STRONG 73/100 | HIGH 55/100 | Watch |
| 7 | XAUT/USD | 3753.7 | 50.75 | +0.13% | 1.92x | 5928 | MODERATE 60/100 | HIGH 55/100 | Watch |
| 8 | BILL/USD ⭐ | 0.003218 | 42.50 | +1.39% | 1.10x | 3851 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** STRK/USD, TRUMP/USD, CT/USD, ASTER/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
