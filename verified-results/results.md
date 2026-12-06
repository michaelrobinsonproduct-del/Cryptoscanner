# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T00:56:05.441171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47589820449
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 767540847a56f2339bac75921744d31ca5448a45 (atomic ledger/results publication)
**Ledger generation:** 3183 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 145.5692 | 71.223 | 59.761 | +1.00% | -0.11% | 2.20x | 4.5 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.7645 | 70.347 | 55.891 | +0.53% | -0.11% | 8.83x | 5.6 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BNB/USD | 427.76 | 69.280 | 56.887 | +0.71% | +0.06% | 2.21x | 2.3 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 112.18 | 65.537 | 51.649 | +0.38% | -0.22% | 11.20x | 8.9 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AAVE/USD | 77.11 | 65.293 | 51.973 | +1.10% | -0.34% | 2.84x | 6.5 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0447425 | 63.573 | 58.636 | +0.57% | -0.08% | 1.53x | 0.6 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 57.45 | 62.467 | 65.270 | +1.59% | +0.07% | 0.68x | 1.7 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BCH/USD | 158.89 | 61.514 | 45.252 | +0.65% | +0.25% | 3.32x | 7.6 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 32.4 | 60.902 | 56.930 | +0.50% | -0.43% | 1.61x | 3.1 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HYPE/USD | 59.3 | 60.488 | 60.951 | +0.97% | -0.08% | 1.00x | 1.7 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1334.81 | 57.076 | 58.610 | +0.52% | -0.23% | 0.96x | 0.1 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XBT/USD | 43196.1 | 54.095 | 57.726 | +0.39% | -0.08% | 0.68x | 0.0 | 2026-12-06T00:55:57.252680+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 65.270 | 57.45 | +0.07% | 0.68x |
| 2 | HYPE/USD | 60.951 | 59.3 | -0.08% | 1.00x |
| 3 | TAO/USD | 59.761 | 145.5692 | -0.11% | 2.20x |
| 4 | XDG/USD | 58.636 | 0.0447425 | -0.08% | 1.53x |
| 5 | ETH/USD | 58.610 | 1334.81 | -0.23% | 0.96x |
| 6 | XBT/USD | 57.726 | 43196.1 | -0.08% | 0.68x |
| 7 | LTC/USD | 56.930 | 32.4 | -0.43% | 1.61x |
| 8 | BNB/USD | 56.887 | 427.76 | +0.06% | 2.21x |
| 9 | UNI/USD | 55.891 | 3.7645 | -0.11% | 8.83x |
| 10 | AAVE/USD | 51.973 | 77.11 | -0.34% | 2.84x |
| 11 | QNT/USD | 51.649 | 112.18 | -0.22% | 11.20x |
| 12 | BCH/USD | 45.252 | 158.89 | +0.25% | 3.32x |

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

- Persisted scans: 3183; predictions: 29157; observations: 1930427.
- Matured sampled outcomes across 1/6/24/48h: 81317; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 442 (sampled only; not a success-rate estimate).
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

**Writer:** 47589820449 · **Generation:** 3183 · **Legacy run:** 47589820449
**Main quote time:** 2026-12-06T00:56:05.441171+00:00 · **Legacy report time:** 2026-12-06T00:56:35.108591+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 145.5692 | 71.22 | -0.11% | 2.20x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.7645 | 70.35 | -0.11% | 8.83x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | BNB/USD ⭐ | 427.76 | 69.28 | +0.06% | 2.21x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 112.18 | 65.54 | -0.22% | 11.20x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | AAVE/USD | 77.11 | 65.29 | -0.34% | 2.84x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0447425 | 63.57 | -0.08% | 1.53x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 57.45 | 62.47 | +0.07% | 0.68x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | BCH/USD | 158.89 | 61.51 | +0.25% | 3.32x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 32.4 | 60.90 | -0.43% | 1.61x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 10 | HYPE/USD | 59.3 | 60.49 | -0.08% | 1.00x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1334.81 | 57.08 | -0.23% | 0.96x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | XBT/USD | 43196.1 | 54.09 | -0.08% | 0.68x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD ⭐ | 427.9 | 61.03 | +0.06% | 2.21x | 17084 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD | 0.73808 | 54.09 | +0.06% | 1.41x | 88205 | MODERATE 62/100 | HIGH 55/100 | Watch |

**Same-run overlap:** BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
