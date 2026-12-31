# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T21:21:59.286223+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53039392083
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 669b87e2a63200625d883aae484bdde3da1cfe5d (atomic ledger/results publication)
**Ledger generation:** 6087 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1050.78 | 112.873 | 94.474 | +7.95% | +0.68% | 2.83x | 11.1 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 71.17 | 102.390 | 99.298 | +7.56% | -0.18% | 1.40x | 1.4 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003662 | 76.796 | 82.501 | +5.17% | +0.28% | 0.29x | 10.9 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CC/USD | 0.1013 | 75.591 | 80.096 | +4.08% | -0.10% | 0.60x | 6.9 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | STRK/USD | 0.07628 | 73.103 | 75.343 | +3.66% | +0.89% | 0.33x | 10.5 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.73993 | 63.502 | 56.155 | +3.24% | +1.50% | 0.99x | 23.0 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9539 | 62.072 | 52.746 | +4.16% | +0.36% | 1.75x | 17.8 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PAXG/USD | 3552.02 | 49.948 | 49.235 | +1.28% | +0.08% | 1.03x | 1.6 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 398.06 | 48.104 | 47.209 | +0.40% | +0.36% | 0.91x | 9.0 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.426 | 46.455 | 42.513 | +0.83% | +0.29% | 1.25x | 12.4 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 11 | QNT/USD | 114.15 | 45.351 | 45.175 | +0.70% | +0.26% | 0.89x | 7.0 | 2026-12-31T21:21:51.940514+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.298 | 71.17 | -0.18% | 1.40x |
| 2 | ZEC/USD | 94.474 | 1050.78 | +0.68% | 2.83x |
| 3 | PUMP/USD | 82.501 | 0.003662 | +0.28% | 0.29x |
| 4 | CC/USD | 80.096 | 0.1013 | -0.10% | 0.60x |
| 5 | STRK/USD | 75.343 | 0.07628 | +0.89% | 0.33x |
| 6 | DGAI/USD | 56.155 | 0.73993 | +1.50% | 0.99x |
| 7 | ATOM/USD | 52.746 | 0.9539 | +0.36% | 1.75x |
| 8 | PAXG/USD | 49.235 | 3552.02 | +0.08% | 1.03x |
| 9 | XMR/USD | 47.209 | 398.06 | +0.36% | 0.91x |
| 10 | QNT/USD | 45.175 | 114.15 | +0.26% | 0.89x |
| 11 | LIGHTER/USD | 42.513 | 2.426 | +0.29% | 1.25x |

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

- Persisted scans: 6087; predictions: 59014; observations: 3676181.
- Matured sampled outcomes across 1/6/24/48h: 182319; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1314 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53039392083 · **Generation:** 6087 · **Legacy run:** 53039392083
**Main quote time:** 2026-12-31T21:21:59.286223+00:00 · **Legacy report time:** 2026-12-31T21:22:47.614619+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1050.78 | 112.87 | +0.68% | 2.83x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 71.17 | 102.39 | -0.18% | 1.40x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.003662 | 76.80 | +0.28% | 0.29x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 4 | CC/USD | 0.1013 | 75.59 | -0.10% | 0.60x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 5 | STRK/USD | 0.07628 | 73.10 | +0.89% | 0.33x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 6 | DGAI/USD | 0.73993 | 63.50 | +1.50% | 0.99x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 7 | ATOM/USD ⭐ | 0.9539 | 62.07 | +0.36% | 1.75x | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 8 | PAXG/USD ⭐ | 3552.02 | 49.95 | +0.08% | 1.03x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 398.06 | 48.10 | +0.36% | 0.91x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 10 | LIGHTER/USD | 2.426 | 46.45 | +0.29% | 1.25x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 11 | QNT/USD | 114.15 | 45.35 | +0.26% | 0.89x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1048.84 | 94.35 | +0.68% | 2.83x | 52882 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ATOM/USD ⭐ | 0.9532 | 75.61 | +0.36% | 1.75x | 2901 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 3 | PAXG/USD ⭐ | 3552.02 | 56.19 | +0.08% | 1.03x | 2989 | MODERATE 63/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ATOM/USD, PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
