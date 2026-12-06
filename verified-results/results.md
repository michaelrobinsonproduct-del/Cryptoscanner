# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T22:51:58.001701+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47712436039
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 232ee5bf9a6193b550e13ea38cb960fb91c23d72 (atomic ledger/results publication)
**Ledger generation:** 3307 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.285 | 111.409 | 98.108 | +8.32% | -0.34% | 2.84x | 3.8 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.048349 | 110.728 | 99.411 | +8.67% | -0.74% | 5.92x | 1.2 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 45656 | 108.846 | 96.213 | +6.11% | -0.47% | 2.54x | 3.1 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 153.9288 | 107.750 | 96.341 | +6.80% | -0.72% | 6.63x | 7.3 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 60.47 | 104.988 | 99.173 | +6.93% | -1.18% | 2.17x | 1.7 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 6 | ETH/USD | 1423.1 | 98.996 | 99.965 | +7.17% | -0.31% | 1.06x | 0.1 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.7636 | 89.141 | 78.745 | +3.60% | -0.60% | 2.34x | 2.9 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.06 | 86.772 | 92.272 | +5.67% | -1.06% | 0.98x | 4.8 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | UNI/USD | 3.9862 | 85.164 | 90.810 | +6.45% | -0.47% | 0.67x | 7.5 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 34.02 | 84.316 | 90.707 | +5.52% | -0.21% | 0.46x | 5.9 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | BNB/USD | 454.15 | 82.871 | 82.416 | +6.92% | -0.38% | 1.24x | 8.6 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 12 | QNT/USD | 118.06 | 76.961 | 91.710 | +5.64% | -1.53% | 0.29x | 0.8 | 2026-12-06T22:51:49.682998+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.965 | 1423.1 | -0.31% | 1.06x |
| 2 | XDG/USD | 99.411 | 0.048349 | -0.74% | 5.92x |
| 3 | SOL/USD | 99.173 | 60.47 | -1.18% | 2.17x |
| 4 | INJ/USD | 98.108 | 5.285 | -0.34% | 2.84x |
| 5 | TAO/USD | 96.341 | 153.9288 | -0.72% | 6.63x |
| 6 | XBT/USD | 96.213 | 45656 | -0.47% | 2.54x |
| 7 | HYPE/USD | 92.272 | 62.06 | -1.06% | 0.98x |
| 8 | QNT/USD | 91.710 | 118.06 | -1.53% | 0.29x |
| 9 | UNI/USD | 90.810 | 3.9862 | -0.47% | 0.67x |
| 10 | LTC/USD | 90.707 | 34.02 | -0.21% | 0.46x |
| 11 | BNB/USD | 82.416 | 454.15 | -0.38% | 1.24x |
| 12 | XRP/USD | 78.745 | 0.7636 | -0.60% | 2.34x |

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

- Persisted scans: 3307; predictions: 30645; observations: 2005721.
- Matured sampled outcomes across 1/6/24/48h: 86316; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 588 (sampled only; not a success-rate estimate).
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

**Writer:** 47712436039 · **Generation:** 3307 · **Legacy run:** 47712436039
**Main quote time:** 2026-12-06T22:51:58.001701+00:00 · **Legacy report time:** 2026-12-06T22:52:23.752733+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD | 5.285 | 111.41 | -0.34% | 2.84x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.048349 | 110.73 | -0.74% | 5.92x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 45656 | 108.85 | -0.47% | 2.54x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 153.9288 | 107.75 | -0.72% | 6.63x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 60.47 | 104.99 | -1.18% | 2.17x | STRONG 80/100 | HIGH 65/100 | Watch |
| 6 | ETH/USD | 1423.1 | 99.00 | -0.31% | 1.06x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.7636 | 89.14 | -0.60% | 2.34x | STRONG 75/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 62.06 | 86.77 | -1.06% | 0.98x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 9 | UNI/USD | 3.9862 | 85.16 | -0.47% | 0.67x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 34.02 | 84.32 | -0.21% | 0.46x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 11 | BNB/USD | 454.15 | 82.87 | -0.38% | 1.24x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 12 | QNT/USD | 118.06 | 76.96 | -1.53% | 0.29x | WEAK 43/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
