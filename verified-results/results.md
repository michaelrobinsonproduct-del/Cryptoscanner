# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T08:26:08.279976+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47627723381
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a5eb61e2b758ce2b01cb01cf04eb1ba79d4df93e (atomic ledger/results publication)
**Ledger generation:** 3219 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1394.49 | 97.939 | 90.073 | +5.02% | -0.30% | 1.94x | 0.1 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | INJ/USD | 5.076 | 91.372 | 81.293 | +4.04% | +1.50% | 1.26x | 3.9 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 58.99 | 89.569 | 84.356 | +4.31% | -0.12% | 1.58x | 1.7 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | UNI/USD | 3.8538 | 85.332 | 73.556 | +2.91% | +0.16% | 2.10x | 3.6 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 268.56 | 84.404 | 93.657 | +8.50% | -0.88% | 0.51x | 12.7 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | BNB/USD | 437.3 | 83.463 | 70.251 | +2.95% | -0.36% | 2.77x | 1.6 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | BCH/USD | 165.83 | 79.793 | 76.914 | +5.05% | +0.72% | 0.93x | 9.0 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HYPE/USD | 60.42 | 79.183 | 73.487 | +2.88% | +0.05% | 1.54x | 3.3 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.568 | 76.013 | 62.854 | +1.25% | -0.37% | 2.83x | 1.8 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.435 | 74.771 | 60.506 | +1.65% | -0.15% | 2.72x | 3.7 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0457961 | 72.837 | 74.783 | +2.93% | -0.70% | 1.15x | 1.5 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 12 | TAO/USD | 148.2679 | 70.628 | 72.303 | +2.87% | -0.58% | 1.12x | 5.6 | 2026-12-06T08:26:00.626797+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.657 | 268.56 | -0.88% | 0.51x |
| 2 | ETH/USD | 90.073 | 1394.49 | -0.30% | 1.94x |
| 3 | SOL/USD | 84.356 | 58.99 | -0.12% | 1.58x |
| 4 | INJ/USD | 81.293 | 5.076 | +1.50% | 1.26x |
| 5 | BCH/USD | 76.914 | 165.83 | +0.72% | 0.93x |
| 6 | XDG/USD | 74.783 | 0.0457961 | -0.70% | 1.15x |
| 7 | UNI/USD | 73.556 | 3.8538 | +0.16% | 2.10x |
| 8 | HYPE/USD | 73.487 | 60.42 | +0.05% | 1.54x |
| 9 | TAO/USD | 72.303 | 148.2679 | -0.58% | 1.12x |
| 10 | BNB/USD | 70.251 | 437.3 | -0.36% | 2.77x |
| 11 | SUI/USD | 62.854 | 0.568 | -0.37% | 2.83x |
| 12 | AVAX/USD | 60.506 | 5.435 | -0.15% | 2.72x |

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

- Persisted scans: 3219; predictions: 29589; observations: 1952279.
- Matured sampled outcomes across 1/6/24/48h: 82900; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 503 (sampled only; not a success-rate estimate).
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

**Writer:** 47627723381 · **Generation:** 3219 · **Legacy run:** 47627723381
**Main quote time:** 2026-12-06T08:26:08.279976+00:00 · **Legacy report time:** 2026-12-06T08:26:32.606650+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1394.49 | 97.94 | -0.30% | 1.94x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | INJ/USD ⭐ | 5.076 | 91.37 | +1.50% | 1.26x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 58.99 | 89.57 | -0.12% | 1.58x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | UNI/USD ⭐ | 3.8538 | 85.33 | +0.16% | 2.10x | STRONG 98/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 268.56 | 84.40 | -0.88% | 0.51x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 6 | BNB/USD | 437.3 | 83.46 | -0.36% | 2.77x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | BCH/USD | 165.83 | 79.79 | +0.72% | 0.93x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | HYPE/USD | 60.42 | 79.18 | +0.05% | 1.54x | STRONG 75/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD | 0.568 | 76.01 | -0.37% | 2.83x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 5.435 | 74.77 | -0.15% | 2.72x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 11 | XDG/USD | 0.0457961 | 72.84 | -0.70% | 1.15x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 12 | TAO/USD | 148.2679 | 70.63 | -0.58% | 1.12x | MODERATE 45/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.08 | 97.66 | +1.50% | 1.26x | 22525 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD ⭐ | 3.8551 | 82.87 | +0.16% | 2.10x | 20863 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | UAI/USD | 0.03184 | 77.64 | +0.70% | 1.89x | 8740 | STRONG 79/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** INJ/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
