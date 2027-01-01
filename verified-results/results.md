# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T21:17:35.845530+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53200059071
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5d7e3f768a8b93d3c442ec33aece16c942a911d3 (atomic ledger/results publication)
**Ledger generation:** 6186 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.513 | 97.657 | 94.672 | +7.99% | +0.16% | 1.22x | 10.7 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6132 | 90.184 | 81.743 | +4.64% | -1.31% | 3.46x | 11.5 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | HYPE/USD | 72.04 | 78.750 | 74.217 | +2.94% | -0.70% | 1.80x | 2.8 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | QNT/USD | 127.41 | 73.878 | 90.422 | +11.50% | -2.02% | 0.35x | 11.0 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04197 | 69.826 | 58.724 | +3.45% | -0.78% | 15.50x | 2.4 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 6 | XRP/USD | 0.74111 | 62.242 | 56.340 | +0.32% | -0.62% | 1.90x | 1.8 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1272 | 59.743 | 65.917 | +4.09% | -1.31% | 1.04x | 15.7 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.003683 | 56.023 | 44.257 | +0.30% | -0.65% | 6.34x | 8.2 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | TIA/USD | 0.2487 | 55.037 | 46.170 | +2.56% | -1.23% | 3.72x | 8.0 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 10 | LTC/USD | 40.07 | 53.199 | 43.627 | +0.25% | -1.09% | 4.71x | 2.5 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.542 | 46.570 | 36.386 | +0.67% | -0.96% | 3.88x | 5.4 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 12 | SHIB/USD | 2.974e-06 | 43.566 | 32.724 | +0.54% | -0.83% | 8.57x | 6.7 | 2027-01-01T21:17:28.686264+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.672 | 37.513 | +0.16% | 1.22x |
| 2 | QNT/USD | 90.422 | 127.41 | -2.02% | 0.35x |
| 3 | NEAR/USD | 81.743 | 2.6132 | -1.31% | 3.46x |
| 4 | HYPE/USD | 74.217 | 72.04 | -0.70% | 1.80x |
| 5 | ENA/USD | 65.917 | 0.1272 | -1.31% | 1.04x |
| 6 | NIGHT/USD | 58.724 | 0.04197 | -0.78% | 15.50x |
| 7 | XRP/USD | 56.340 | 0.74111 | -0.62% | 1.90x |
| 8 | TIA/USD | 46.170 | 0.2487 | -1.23% | 3.72x |
| 9 | PUMP/USD | 44.257 | 0.003683 | -0.65% | 6.34x |
| 10 | LTC/USD | 43.627 | 40.07 | -1.09% | 4.71x |
| 11 | AVAX/USD | 36.386 | 5.542 | -0.96% | 3.88x |
| 12 | SHIB/USD | 32.724 | 2.974e-06 | -0.83% | 8.57x |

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

- Persisted scans: 6186; predictions: 60123; observations: 3736155.
- Matured sampled outcomes across 1/6/24/48h: 187195; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1408 (sampled only; not a success-rate estimate).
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

**Writer:** 53200059071 · **Generation:** 6186 · **Legacy run:** 53200059071
**Main quote time:** 2027-01-01T21:17:35.845530+00:00 · **Legacy report time:** 2027-01-01T21:18:26.445875+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.513 | 97.66 | +0.16% | 1.22x | STRONG 79/100 | HIGH 68/100 | Watch |
| 2 | NEAR/USD | 2.6132 | 90.18 | -1.31% | 3.46x | STRONG 70/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | HYPE/USD | 72.04 | 78.75 | -0.70% | 1.80x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | QNT/USD | 127.41 | 73.88 | -2.02% | 0.35x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 5 | NIGHT/USD | 0.04197 | 69.83 | -0.78% | 15.50x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 6 | XRP/USD | 0.74111 | 62.24 | -0.62% | 1.90x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD | 0.1272 | 59.74 | -1.31% | 1.04x | WEAK 35/100 | VERY_HIGH 78/100 | Do nothing |
| 8 | PUMP/USD | 0.003683 | 56.02 | -0.65% | 6.34x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | TIA/USD | 0.2487 | 55.04 | -1.23% | 3.72x | MODERATE 58/100 | VERY_HIGH 70/100 | Do nothing |
| 10 | LTC/USD | 40.07 | 53.20 | -1.09% | 4.71x | MODERATE 57/100 | HIGH 65/100 | Watch |
| 11 | AVAX/USD | 5.542 | 46.57 | -0.96% | 3.88x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 12 | SHIB/USD | 2.974e-06 | 43.57 | -0.83% | 8.57x | MODERATE 52/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.328 | 93.86 | +0.16% | 1.22x | 12368 | STRONG 82/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
