# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T03:44:39.003815+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52442657833
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f68b38d5c2c3544f31285a102292b0dd826fd3b6 (atomic ledger/results publication)
**Ledger generation:** 5749 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.10478 | 102.944 | 62.944 | +10.67% | +5.59% | 3.94x | 33.5 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ZEC/USD | 827.77 | 76.094 | 62.268 | +1.31% | -0.23% | 3.01x | 3.9 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.11196 | 74.995 | 74.112 | +5.02% | +0.32% | 0.93x | 9.8 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 49157.7 | 67.607 | 57.696 | +0.39% | +0.18% | 1.90x | 0.0 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2617 | 67.237 | 67.304 | +2.52% | -0.37% | 1.18x | 10.6 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | UNI/USD | 4.8401 | 66.624 | 68.524 | +4.38% | +0.83% | 0.39x | 8.1 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 40.07 | 64.885 | 58.147 | +0.63% | +0.13% | 1.61x | 2.5 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 60.38 | 64.600 | 57.901 | +0.53% | +0.13% | 1.60x | 1.7 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0478029 | 62.028 | 58.434 | +0.73% | +0.04% | 1.34x | 1.3 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 10 | BNB/USD | 463.94 | 60.697 | 45.675 | +0.26% | +0.00% | 3.11x | 2.6 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ETH/USD | 1584.58 | 60.620 | 59.261 | +0.73% | +0.16% | 1.06x | 1.7 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.27 | 60.178 | 57.935 | +0.52% | -0.09% | 1.27x | 1.4 | 2026-12-29T03:44:30.822127+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 74.112 | 0.11196 | +0.32% | 0.93x |
| 2 | UNI/USD | 68.524 | 4.8401 | +0.83% | 0.39x |
| 3 | NEAR/USD | 67.304 | 2.2617 | -0.37% | 1.18x |
| 4 | TRUST/USD | 62.944 | 0.10478 | +5.59% | 3.94x |
| 5 | ZEC/USD | 62.268 | 827.77 | -0.23% | 3.01x |
| 6 | ETH/USD | 59.261 | 1584.58 | +0.16% | 1.06x |
| 7 | XDG/USD | 58.434 | 0.0478029 | +0.04% | 1.34x |
| 8 | LTC/USD | 58.147 | 40.07 | +0.13% | 1.61x |
| 9 | HYPE/USD | 57.935 | 69.27 | -0.09% | 1.27x |
| 10 | SOL/USD | 57.901 | 60.38 | +0.13% | 1.60x |
| 11 | XBT/USD | 57.696 | 49157.7 | +0.18% | 1.90x |
| 12 | BNB/USD | 45.675 | 463.94 | +0.00% | 3.11x |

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

- Persisted scans: 5749; predictions: 55097; observations: 3471765.
- Matured sampled outcomes across 1/6/24/48h: 167963; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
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

**Writer:** 52442657833 · **Generation:** 5749 · **Legacy run:** 52442657833
**Main quote time:** 2026-12-29T03:44:39.003815+00:00 · **Legacy report time:** 2026-12-29T03:45:19.048219+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.10478 | 102.94 | +5.59% | 3.94x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 2 | ZEC/USD ⭐ | 827.77 | 76.09 | -0.23% | 3.01x | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.11196 | 75.00 | +0.32% | 0.93x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 49157.7 | 67.61 | +0.18% | 1.90x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.2617 | 67.24 | -0.37% | 1.18x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 6 | UNI/USD | 4.8401 | 66.62 | +0.83% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 40.07 | 64.88 | +0.13% | 1.61x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 60.38 | 64.60 | +0.13% | 1.60x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0478029 | 62.03 | +0.04% | 1.34x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 10 | BNB/USD | 463.94 | 60.70 | +0.00% | 3.11x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | ETH/USD ⭐ | 1584.58 | 60.62 | +0.16% | 1.06x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | HYPE/USD | 69.27 | 60.18 | -0.09% | 1.27x | WEAK 40/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11196 | 85.15 | +0.24% | 1.00x | 6859 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.10501 | 81.22 | +0.13% | 5.31x | 5649 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | CRV/USD | 0.13583 | 79.76 | +1.31% | 5.87x | 3046 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | NEAR/USD ⭐ | 2.2622 | 78.32 | +1.12% | 2.44x | 12602 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | AAVE/USD | 99.11 | 77.55 | +1.22% | 8.61x | 5310 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | ZEC/USD ⭐ | 827.87 | 70.08 | +0.52% | 2.79x | 22559 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1582.85 | 68.40 | +0.36% | 3.70x | 43882 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | KMNO/USD | 0.01928 | 67.07 | +0.10% | 1.05x | 1621 | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** TRUST/USD, ZEC/USD, ALGO/USD, NEAR/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
