# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T19:37:01.693207+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47692292692
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f336f0f14c141ada427797e2dd08e65b1b8fb91c (atomic ledger/results publication)
**Ledger generation:** 3287 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9895 | 103.975 | 95.717 | +6.13% | +0.90% | 1.38x | 4.3 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0219 | 103.949 | 92.292 | +7.40% | +0.22% | 2.06x | 7.0 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | INJ/USD | 5.387 | 103.942 | 97.218 | +10.41% | +0.69% | 1.33x | 5.6 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 61.69 | 97.653 | 99.189 | +9.09% | +0.57% | 0.56x | 1.6 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 46027.2 | 97.002 | 98.979 | +6.97% | +0.21% | 0.70x | 2.0 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0492292 | 96.990 | 97.025 | +10.65% | +0.53% | 0.73x | 5.9 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 62.3 | 96.325 | 95.945 | +6.08% | -0.11% | 1.09x | 3.2 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1434.82 | 95.447 | 98.641 | +8.05% | -0.00% | 0.68x | 2.7 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ADA/USD | 0.128462 | 94.461 | 88.968 | +5.25% | +0.53% | 1.28x | 5.5 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TAO/USD | 155.2045 | 92.275 | 96.288 | +7.69% | +0.14% | 0.53x | 7.4 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5888 | 89.303 | 88.839 | +4.96% | +0.39% | 0.85x | 1.7 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 12 | LTC/USD | 33.92 | 89.107 | 88.527 | +5.21% | +0.24% | 0.94x | 5.9 | 2026-12-06T19:36:53.355687+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 99.189 | 61.69 | +0.57% | 0.56x |
| 2 | XBT/USD | 98.979 | 46027.2 | +0.21% | 0.70x |
| 3 | ETH/USD | 98.641 | 1434.82 | -0.00% | 0.68x |
| 4 | INJ/USD | 97.218 | 5.387 | +0.69% | 1.33x |
| 5 | XDG/USD | 97.025 | 0.0492292 | +0.53% | 0.73x |
| 6 | TAO/USD | 96.288 | 155.2045 | +0.14% | 0.53x |
| 7 | HYPE/USD | 95.945 | 62.3 | -0.11% | 1.09x |
| 8 | NEAR/USD | 95.717 | 2.9895 | +0.90% | 1.38x |
| 9 | UNI/USD | 92.292 | 4.0219 | +0.22% | 2.06x |
| 10 | ADA/USD | 88.968 | 0.128462 | +0.53% | 1.28x |
| 11 | SUI/USD | 88.839 | 0.5888 | +0.39% | 0.85x |
| 12 | LTC/USD | 88.527 | 33.92 | +0.24% | 0.94x |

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

- Persisted scans: 3287; predictions: 30405; observations: 1993563.
- Matured sampled outcomes across 1/6/24/48h: 85535; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 581 (sampled only; not a success-rate estimate).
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

**Writer:** 47692292692 · **Generation:** 3287 · **Legacy run:** 47692292692
**Main quote time:** 2026-12-06T19:37:01.693207+00:00 · **Legacy report time:** 2026-12-06T19:37:33.513357+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9895 | 103.97 | +0.90% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD ⭐ | 4.0219 | 103.95 | +0.22% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | INJ/USD ⭐ | 5.387 | 103.94 | +0.69% | 1.33x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 61.69 | 97.65 | +0.57% | 0.56x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 46027.2 | 97.00 | +0.21% | 0.70x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDG/USD | 0.0492292 | 96.99 | +0.53% | 0.73x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 62.3 | 96.32 | -0.11% | 1.09x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1434.82 | 95.45 | -0.00% | 0.68x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 9 | ADA/USD ⭐ | 0.128462 | 94.46 | +0.53% | 1.28x | STRONG 92/100 | HIGH 55/100 | Watch |
| 10 | TAO/USD | 155.2045 | 92.28 | +0.14% | 0.53x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5888 | 89.30 | +0.39% | 0.85x | STRONG 75/100 | HIGH 62/100 | Watch |
| 12 | LTC/USD | 33.92 | 89.11 | +0.24% | 0.94x | STRONG 75/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.387 | 99.67 | +0.69% | 1.33x | 18073 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9912 | 96.84 | +0.90% | 1.38x | 24595 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD ⭐ | 0.12849 | 92.14 | +0.53% | 1.28x | 13161 | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 4.0226 | 89.41 | +0.22% | 2.06x | 11543 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, UNI/USD, INJ/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
