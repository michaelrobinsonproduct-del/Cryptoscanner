# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T20:57:01.791559+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47700536367
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 478991d7b663b3deac0af9c0e436ca4f73b9b725 (atomic ledger/results publication)
**Ledger generation:** 3295 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1450.39 | 112.444 | 99.897 | +9.23% | -0.03% | 2.27x | 0.2 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 34.63 | 112.255 | 97.111 | +7.41% | +0.03% | 4.28x | 5.8 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 62.21 | 112.039 | 99.196 | +10.01% | -0.08% | 2.32x | 1.6 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ADA/USD | 0.12925 | 109.908 | 93.814 | +5.89% | +0.22% | 2.73x | 4.9 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 62.62 | 104.568 | 99.201 | +6.62% | +0.13% | 1.47x | 1.6 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.594 | 103.816 | 94.493 | +5.88% | +0.00% | 1.93x | 3.4 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 46679.3 | 98.954 | 99.989 | +8.49% | -0.07% | 0.93x | 0.0 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0493124 | 98.842 | 99.848 | +10.84% | +0.47% | 0.67x | 0.3 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77852 | 96.610 | 94.098 | +5.62% | +0.04% | 1.23x | 0.5 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TAO/USD | 157.9368 | 94.834 | 97.181 | +9.58% | -0.10% | 0.82x | 5.6 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 11 | QNT/USD | 121.39 | 94.170 | 95.419 | +8.62% | -0.53% | 1.14x | 5.8 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 12 | INJ/USD | 5.331 | 89.552 | 97.186 | +9.26% | -0.61% | 0.54x | 5.6 | 2026-12-06T20:56:55.087380+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46679.3 | -0.07% | 0.93x |
| 2 | ETH/USD | 99.897 | 1450.39 | -0.03% | 2.27x |
| 3 | XDG/USD | 99.848 | 0.0493124 | +0.47% | 0.67x |
| 4 | HYPE/USD | 99.201 | 62.62 | +0.13% | 1.47x |
| 5 | SOL/USD | 99.196 | 62.21 | -0.08% | 2.32x |
| 6 | INJ/USD | 97.186 | 5.331 | -0.61% | 0.54x |
| 7 | TAO/USD | 97.181 | 157.9368 | -0.10% | 0.82x |
| 8 | LTC/USD | 97.111 | 34.63 | +0.03% | 4.28x |
| 9 | QNT/USD | 95.419 | 121.39 | -0.53% | 1.14x |
| 10 | SUI/USD | 94.493 | 0.594 | +0.00% | 1.93x |
| 11 | XRP/USD | 94.098 | 0.77852 | +0.04% | 1.23x |
| 12 | ADA/USD | 93.814 | 0.12925 | +0.22% | 2.73x |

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

- Persisted scans: 3295; predictions: 30501; observations: 1998426.
- Matured sampled outcomes across 1/6/24/48h: 85855; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 584 (sampled only; not a success-rate estimate).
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

**Writer:** 47700536367 · **Generation:** 3295 · **Legacy run:** 47700536367
**Main quote time:** 2026-12-06T20:57:01.791559+00:00 · **Legacy report time:** 2026-12-06T20:57:32.085084+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1450.39 | 112.44 | -0.03% | 2.27x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 34.63 | 112.26 | +0.03% | 4.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 62.21 | 112.04 | -0.08% | 2.32x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | ADA/USD ⭐ | 0.12925 | 109.91 | +0.22% | 2.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 62.62 | 104.57 | +0.13% | 1.47x | STRONG 95/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.594 | 103.82 | +0.00% | 1.93x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 46679.3 | 98.95 | -0.07% | 0.93x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0493124 | 98.84 | +0.47% | 0.67x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.77852 | 96.61 | +0.04% | 1.23x | STRONG 73/100 | HIGH 62/100 | Watch |
| 10 | TAO/USD | 157.9368 | 94.83 | -0.10% | 0.82x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 11 | QNT/USD | 121.39 | 94.17 | -0.53% | 1.14x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 12 | INJ/USD | 5.331 | 89.55 | -0.61% | 0.54x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.129341 | 100.00 | +0.22% | 2.73x | 13046 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.04532 | 98.44 | +0.18% | 6.78x | 26220 | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD ⭐ | 62.67 | 95.89 | +0.13% | 1.47x | 25595 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
