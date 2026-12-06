# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T16:06:28.678925+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47670783890
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** de6f08bb01ecd8afac8aa1fd035e43ccb7b965db (atomic ledger/results publication)
**Ledger generation:** 3266 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 118.76 | 110.631 | 96.654 | +6.26% | -0.04% | 2.42x | 1.7 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0456 | 104.444 | 97.272 | +8.03% | -0.06% | 1.75x | 5.2 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 157.0261 | 98.709 | 95.731 | +8.95% | +0.11% | 1.24x | 8.5 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 61.85 | 97.141 | 99.192 | +9.37% | +0.06% | 0.76x | 1.6 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9813 | 96.481 | 93.505 | +5.84% | -0.17% | 1.38x | 4.7 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 46464.4 | 94.951 | 99.978 | +7.99% | -0.27% | 0.63x | 0.0 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5976 | 94.069 | 97.493 | +6.52% | -0.65% | 0.98x | 5.0 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.779 | 92.842 | 93.912 | +5.69% | -0.36% | 1.08x | 1.8 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 9 | HYPE/USD | 61.95 | 92.654 | 90.957 | +5.48% | +0.60% | 0.87x | 4.8 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1441.58 | 90.987 | 97.744 | +8.56% | +0.13% | 0.26x | 4.5 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.129587 | 87.267 | 94.362 | +6.17% | -0.66% | 0.62x | 7.6 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0492292 | 86.444 | 96.149 | +10.65% | -0.69% | 0.38x | 7.7 | 2026-12-06T16:06:20.151878+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.978 | 46464.4 | -0.27% | 0.63x |
| 2 | SOL/USD | 99.192 | 61.85 | +0.06% | 0.76x |
| 3 | ETH/USD | 97.744 | 1441.58 | +0.13% | 0.26x |
| 4 | SUI/USD | 97.493 | 0.5976 | -0.65% | 0.98x |
| 5 | UNI/USD | 97.272 | 4.0456 | -0.06% | 1.75x |
| 6 | QNT/USD | 96.654 | 118.76 | -0.04% | 2.42x |
| 7 | XDG/USD | 96.149 | 0.0492292 | -0.69% | 0.38x |
| 8 | TAO/USD | 95.731 | 157.0261 | +0.11% | 1.24x |
| 9 | ADA/USD | 94.362 | 0.129587 | -0.66% | 0.62x |
| 10 | XRP/USD | 93.912 | 0.779 | -0.36% | 1.08x |
| 11 | NEAR/USD | 93.505 | 2.9813 | -0.17% | 1.38x |
| 12 | HYPE/USD | 90.957 | 61.95 | +0.60% | 0.87x |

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

- Persisted scans: 3266; predictions: 30153; observations: 1980808.
- Matured sampled outcomes across 1/6/24/48h: 84667; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 553 (sampled only; not a success-rate estimate).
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

**Writer:** 47670783890 · **Generation:** 3266 · **Legacy run:** 47670783890
**Main quote time:** 2026-12-06T16:06:28.678925+00:00 · **Legacy report time:** 2026-12-06T16:06:53.574458+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 118.76 | 110.63 | -0.04% | 2.42x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 4.0456 | 104.44 | -0.06% | 1.75x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD ⭐ | 157.0261 | 98.71 | +0.11% | 1.24x | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 61.85 | 97.14 | +0.06% | 0.76x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 2.9813 | 96.48 | -0.17% | 1.38x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 46464.4 | 94.95 | -0.27% | 0.63x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | SUI/USD | 0.5976 | 94.07 | -0.65% | 0.98x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.779 | 92.84 | -0.36% | 1.08x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 9 | HYPE/USD | 61.95 | 92.65 | +0.60% | 0.87x | STRONG 76/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1441.58 | 90.99 | +0.13% | 0.26x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.129587 | 87.27 | -0.66% | 0.62x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 12 | XDG/USD | 0.0492292 | 86.44 | -0.69% | 0.38x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 33.94 | 92.11 | +0.18% | 1.84x | 19858 | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 157.1873 | 86.84 | +0.11% | 1.24x | 14669 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
