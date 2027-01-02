# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T07:37:03.005118+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53266365838
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c82c0f9c3b5706b8844c921620001e7d71ccca41 (atomic ledger/results publication)
**Ledger generation:** 6228 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07659 | 89.606 | 84.197 | +4.92% | +0.39% | 1.34x | 10.5 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 145.2537 | 69.358 | 55.929 | +0.50% | -0.31% | 2.58x | 5.2 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00928 | 63.495 | 61.557 | +5.33% | +0.87% | 0.76x | 21.6 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.76102 | 47.909 | 48.046 | +1.42% | -0.16% | 1.07x | 13.8 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04099 | 44.742 | 35.781 | +0.56% | -0.41% | 2.10x | 9.8 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | US/USD | 0.002672 | 31.617 | 34.947 | +2.53% | +0.38% | 0.48x | 30.1 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | WEAK 36/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SKY/USD | 0.04328 | 29.686 | 36.635 | +0.98% | -0.18% | 0.40x | 4.6 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.088867 | 27.921 | 35.449 | +0.42% | +0.07% | 0.21x | 4.3 | 2027-01-02T07:37:00.009872+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 84.197 | 0.07659 | +0.39% | 1.34x |
| 2 | MON/USD | 61.557 | 0.00928 | +0.87% | 0.76x |
| 3 | TAO/USD | 55.929 | 145.2537 | -0.31% | 2.58x |
| 4 | DGAI/USD | 48.046 | 0.76102 | -0.16% | 1.07x |
| 5 | SKY/USD | 36.635 | 0.04328 | -0.18% | 0.40x |
| 6 | NIGHT/USD | 35.781 | 0.04099 | -0.41% | 2.10x |
| 7 | CAP/USD | 35.449 | 0.088867 | +0.07% | 0.21x |
| 8 | US/USD | 34.947 | 0.002672 | +0.38% | 0.48x |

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

- Persisted scans: 6228; predictions: 60359; observations: 3761607.
- Matured sampled outcomes across 1/6/24/48h: 188915; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53266365838 · **Generation:** 6228 · **Legacy run:** 53266365838
**Main quote time:** 2027-01-02T07:37:03.005118+00:00 · **Legacy report time:** 2027-01-02T07:37:43.266570+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07659 | 89.61 | +0.39% | 1.34x | STRONG 95/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 145.2537 | 69.36 | -0.31% | 2.58x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | MON/USD | 0.00928 | 63.50 | +0.87% | 0.76x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |
| 4 | DGAI/USD | 0.76102 | 47.91 | -0.16% | 1.07x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | NIGHT/USD | 0.04099 | 44.74 | -0.41% | 2.10x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | US/USD | 0.002672 | 31.62 | +0.38% | 0.48x | WEAK 36/100 | EXTREME 87/100 | Do nothing |
| 7 | SKY/USD | 0.04328 | 29.69 | -0.18% | 0.40x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | CAP/USD | 0.088867 | 27.92 | +0.07% | 0.21x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.07659 | 87.56 | +0.39% | 1.34x | 9952 | STRONG 94/100 | HIGH 61/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
