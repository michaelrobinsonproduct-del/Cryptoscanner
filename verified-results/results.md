# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T04:10:33.512328+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51721589716
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d0f2710685c1e5b2f4fdff152a601fab65e4441 (atomic ledger/results publication)
**Ledger generation:** 5341 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03753 | 87.618 | 70.746 | +3.36% | +0.37% | 5.79x | 2.7 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1335 | 70.829 | 65.704 | +2.06% | -0.37% | 1.70x | 7.5 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BAT/USD | 0.06674 | 69.652 | 66.162 | +6.56% | +0.48% | 1.11x | 22.4 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | ZEC/USD | 817.23 | 63.090 | 60.460 | +1.12% | -0.11% | 1.32x | 4.8 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | BMT/USD | 0.01673 | 62.675 | 53.859 | +5.29% | +1.33% | 1.22x | 29.9 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | XMR/USD | 387.76 | 60.108 | 58.981 | +0.94% | -0.42% | 1.32x | 5.2 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2612 | 58.965 | 57.933 | +0.74% | +0.00% | 1.10x | 4.4 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 61.42 | 55.545 | 56.003 | +0.38% | -0.03% | 0.97x | 3.3 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1565.34 | 53.902 | 57.180 | +0.32% | +0.03% | 0.66x | 0.1 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.131426 | 51.740 | 47.995 | +0.33% | -0.07% | 1.41x | 3.4 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CC/USD | 0.08351 | 36.760 | 43.547 | +1.22% | -0.36% | 0.50x | 1.2 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | BNB/USD | 464.96 | 29.559 | 37.008 | +0.34% | -0.04% | 0.27x | 2.6 | 2026-12-25T04:10:27.389734+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 70.746 | 0.03753 | +0.37% | 5.79x |
| 2 | BAT/USD | 66.162 | 0.06674 | +0.48% | 1.11x |
| 3 | ENA/USD | 65.704 | 0.1335 | -0.37% | 1.70x |
| 4 | ZEC/USD | 60.460 | 817.23 | -0.11% | 1.32x |
| 5 | XMR/USD | 58.981 | 387.76 | -0.42% | 1.32x |
| 6 | NEAR/USD | 57.933 | 2.2612 | +0.00% | 1.10x |
| 7 | ETH/USD | 57.180 | 1565.34 | +0.03% | 0.66x |
| 8 | SOL/USD | 56.003 | 61.42 | -0.03% | 0.97x |
| 9 | BMT/USD | 53.859 | 0.01673 | +1.33% | 1.22x |
| 10 | ADA/USD | 47.995 | 0.131426 | -0.07% | 1.41x |
| 11 | CC/USD | 43.547 | 0.08351 | -0.36% | 0.50x |
| 12 | BNB/USD | 37.008 | 464.96 | -0.04% | 0.27x |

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

- Persisted scans: 5341; predictions: 51797; observations: 3225433.
- Matured sampled outcomes across 1/6/24/48h: 153962; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51721589716 · **Generation:** 5341 · **Legacy run:** 51721589716
**Main quote time:** 2026-12-25T04:10:33.512328+00:00 · **Legacy report time:** 2026-12-25T04:10:58.273800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03753 | 87.62 | +0.37% | 5.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD | 0.1335 | 70.83 | -0.37% | 1.70x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 3 | BAT/USD ⭐ | 0.06674 | 69.65 | +0.48% | 1.11x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 4 | ZEC/USD | 817.23 | 63.09 | -0.11% | 1.32x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | BMT/USD ⭐ | 0.01673 | 62.68 | +1.33% | 1.22x | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |
| 6 | XMR/USD | 387.76 | 60.11 | -0.42% | 1.32x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.2612 | 58.96 | +0.00% | 1.10x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 61.42 | 55.54 | -0.03% | 0.97x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | ETH/USD | 1565.34 | 53.90 | +0.03% | 0.66x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.131426 | 51.74 | -0.07% | 1.41x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | CC/USD | 0.08351 | 36.76 | -0.36% | 0.50x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | BNB/USD | 464.96 | 29.56 | -0.04% | 0.27x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03757 | 93.58 | +0.37% | 5.79x | 19706 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BMT/USD ⭐ | 0.01673 | 75.93 | +1.33% | 1.22x | 3548 | MODERATE 68/100 | EXTREME 89/100 | Do nothing |
| 3 | BAT/USD ⭐ | 0.06695 | 73.30 | +0.48% | 1.11x | 3101 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** NIGHT/USD, BAT/USD, BMT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
