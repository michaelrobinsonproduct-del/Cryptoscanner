# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T16:17:09.934483+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47671812176
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f5cf645f896de4d893b4c51f8f0d71bdee013519 (atomic ledger/results publication)
**Ledger generation:** 3267 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0706 | 116.329 | 95.872 | +8.70% | +1.09% | 2.81x | 8.1 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LINK/USD | 7.6483 | 108.155 | 88.734 | +5.19% | +0.88% | 2.70x | 5.2 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1448.5 | 106.579 | 99.966 | +9.08% | +1.45% | 0.94x | 0.1 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 62.02 | 104.594 | 99.194 | +9.67% | +1.05% | 1.01x | 1.6 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78214 | 103.918 | 96.770 | +6.11% | +0.66% | 1.38x | 2.0 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 158.1434 | 102.764 | 94.854 | +9.72% | +1.54% | 1.02x | 10.3 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 80/100 | HIGH 68/100 | Watch | WATCH |
| 7 | NEAR/USD | 3.0052 | 102.187 | 95.503 | +6.68% | +1.37% | 0.98x | 9.0 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 46540 | 102.093 | 99.989 | +8.16% | +0.63% | 0.89x | 0.0 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.049123 | 97.463 | 99.512 | +10.41% | +0.67% | 0.46x | 1.0 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5976 | 96.308 | 97.489 | +6.52% | +0.60% | 0.58x | 5.0 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 62.11 | 95.903 | 93.675 | +5.76% | +0.97% | 0.74x | 3.2 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.129714 | 93.733 | 94.400 | +6.27% | +0.86% | 0.50x | 9.0 | 2026-12-06T16:17:03.292114+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46540 | +0.63% | 0.89x |
| 2 | ETH/USD | 99.966 | 1448.5 | +1.45% | 0.94x |
| 3 | XDG/USD | 99.512 | 0.049123 | +0.67% | 0.46x |
| 4 | SOL/USD | 99.194 | 62.02 | +1.05% | 1.01x |
| 5 | SUI/USD | 97.489 | 0.5976 | +0.60% | 0.58x |
| 6 | XRP/USD | 96.770 | 0.78214 | +0.66% | 1.38x |
| 7 | UNI/USD | 95.872 | 4.0706 | +1.09% | 2.81x |
| 8 | NEAR/USD | 95.503 | 3.0052 | +1.37% | 0.98x |
| 9 | TAO/USD | 94.854 | 158.1434 | +1.54% | 1.02x |
| 10 | ADA/USD | 94.400 | 0.129714 | +0.86% | 0.50x |
| 11 | HYPE/USD | 93.675 | 62.11 | +0.97% | 0.74x |
| 12 | LINK/USD | 88.734 | 7.6483 | +0.88% | 2.70x |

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

- Persisted scans: 3267; predictions: 30165; observations: 1981415.
- Matured sampled outcomes across 1/6/24/48h: 84708; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 555 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47671812176 · **Generation:** 3267 · **Legacy run:** 47671812176
**Main quote time:** 2026-12-06T16:17:09.934483+00:00 · **Legacy report time:** 2026-12-06T16:17:46.354755+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.0706 | 116.33 | +1.09% | 2.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.6483 | 108.16 | +0.88% | 2.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1448.5 | 106.58 | +1.45% | 0.94x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 62.02 | 104.59 | +1.05% | 1.01x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78214 | 103.92 | +0.66% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD ⭐ | 158.1434 | 102.76 | +1.54% | 1.02x | STRONG 90/100 | HIGH 68/100 | Watch |
| 7 | NEAR/USD | 3.0052 | 102.19 | +1.37% | 0.98x | STRONG 80/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD | 46540 | 102.09 | +0.63% | 0.89x | STRONG 80/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.049123 | 97.46 | +0.67% | 0.46x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.5976 | 96.31 | +0.60% | 0.58x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 62.11 | 95.90 | +0.97% | 0.74x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.129714 | 93.73 | +0.86% | 0.50x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 61.98 | 99.99 | +1.05% | 1.01x | 64060 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | LINK/USD ⭐ | 7.64814 | 99.00 | +0.88% | 2.70x | 15939 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.77867 | 96.07 | +0.66% | 1.38x | 55821 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 117.94 | 96.03 | +0.50% | 1.59x | 10418 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | BNB/USD | 458.43 | 92.15 | +0.94% | 1.11x | 9012 | STRONG 81/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD ⭐ | 157.5298 | 89.71 | +1.54% | 1.02x | 14656 | STRONG 90/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LINK/USD, SOL/USD, XRP/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
