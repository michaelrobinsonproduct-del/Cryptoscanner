# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T13:56:44.323850+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47657697478
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 77d424a96c6220702eb0047afb9c8c2cd49824f0 (atomic ledger/results publication)
**Ledger generation:** 3253 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.419 | 117.538 | 97.228 | +11.07% | +1.06% | 3.72x | 5.5 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5947 | 115.298 | 95.368 | +6.01% | +0.99% | 2.73x | 3.4 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XDG/USD | 0.0479494 | 102.630 | 99.666 | +7.77% | +0.44% | 1.08x | 0.7 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 46155.2 | 102.499 | 98.689 | +7.27% | +0.67% | 1.05x | 2.6 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 60.88 | 100.493 | 99.179 | +7.66% | +0.83% | 0.72x | 1.6 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 154.0648 | 99.899 | 95.331 | +6.89% | +0.57% | 1.17x | 9.3 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1420.29 | 99.445 | 99.965 | +6.96% | +0.61% | 0.64x | 0.1 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.07 | 95.845 | 93.199 | +5.69% | +0.50% | 1.01x | 3.2 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0074 | 94.289 | 97.255 | +7.01% | +1.13% | 0.14x | 5.5 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | STRK/USD | 0.06966 | 91.648 | 92.809 | +9.65% | +0.52% | 0.62x | 14.4 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SKR/USD | 0.008163 | 89.336 | 73.353 | +6.44% | +0.20% | 2.62x | 4.9 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 90/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77104 | 89.167 | 86.798 | +4.61% | +0.87% | 0.80x | 0.9 | 2026-12-06T13:56:38.293694+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.965 | 1420.29 | +0.61% | 0.64x |
| 2 | XDG/USD | 99.666 | 0.0479494 | +0.44% | 1.08x |
| 3 | SOL/USD | 99.179 | 60.88 | +0.83% | 0.72x |
| 4 | XBT/USD | 98.689 | 46155.2 | +0.67% | 1.05x |
| 5 | UNI/USD | 97.255 | 4.0074 | +1.13% | 0.14x |
| 6 | INJ/USD | 97.228 | 5.419 | +1.06% | 3.72x |
| 7 | SUI/USD | 95.368 | 0.5947 | +0.99% | 2.73x |
| 8 | TAO/USD | 95.331 | 154.0648 | +0.57% | 1.17x |
| 9 | HYPE/USD | 93.199 | 62.07 | +0.50% | 1.01x |
| 10 | STRK/USD | 92.809 | 0.06966 | +0.52% | 0.62x |
| 11 | XRP/USD | 86.798 | 0.77104 | +0.87% | 0.80x |
| 12 | SKR/USD | 73.353 | 0.008163 | +0.20% | 2.62x |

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

- Persisted scans: 3253; predictions: 29997; observations: 1972917.
- Matured sampled outcomes across 1/6/24/48h: 84147; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 532 (sampled only; not a success-rate estimate).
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

**Writer:** 47657697478 · **Generation:** 3253 · **Legacy run:** 47657697478
**Main quote time:** 2026-12-06T13:56:44.323850+00:00 · **Legacy report time:** 2026-12-06T13:57:10.553712+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.419 | 117.54 | +1.06% | 3.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5947 | 115.30 | +0.99% | 2.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0479494 | 102.63 | +0.44% | 1.08x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 46155.2 | 102.50 | +0.67% | 1.05x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 60.88 | 100.49 | +0.83% | 0.72x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD ⭐ | 154.0648 | 99.90 | +0.57% | 1.17x | STRONG 95/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1420.29 | 99.45 | +0.61% | 0.64x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD ⭐ | 62.07 | 95.85 | +0.50% | 1.01x | STRONG 93/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD | 4.0074 | 94.29 | +1.13% | 0.14x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 10 | STRK/USD | 0.06966 | 91.65 | +0.52% | 0.62x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 11 | SKR/USD | 0.008163 | 89.34 | +0.20% | 2.62x | STRONG 90/100 | HIGH 67/100 | Watch |
| 12 | XRP/USD | 0.77104 | 89.17 | +0.87% | 0.80x | STRONG 75/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.39 | 100.00 | +1.06% | 3.72x | 20378 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5947 | 100.00 | +0.99% | 2.73x | 18484 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46090.9 | 100.00 | +0.67% | 1.05x | 251147 | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0479494 | 100.00 | +0.44% | 1.08x | 20596 | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | HYPE/USD ⭐ | 62.07 | 95.11 | +0.50% | 1.01x | 37426 | STRONG 93/100 | HIGH 62/100 | Watch |
| 6 | TAO/USD ⭐ | 153.9291 | 89.85 | +0.57% | 1.17x | 15255 | STRONG 90/100 | HIGH 62/100 | Watch |
| 7 | BNB/USD | 450.46 | 87.60 | +0.26% | 1.05x | 10018 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** INJ/USD, SUI/USD, XDG/USD, XBT/USD, TAO/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
