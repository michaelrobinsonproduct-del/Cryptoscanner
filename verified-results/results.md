# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T12:16:32.179323+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47648133466
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ae21cddbae94527198b414a396a8d085842f55be (atomic ledger/results publication)
**Ledger generation:** 3242 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.78 | 105.625 | 89.734 | +5.19% | +0.18% | 7.77x | 3.2 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SOL/USD | 60.19 | 105.189 | 99.169 | +6.44% | +0.45% | 1.38x | 1.7 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1405.39 | 95.669 | 95.819 | +5.84% | +0.16% | 0.90x | 0.1 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0469858 | 93.586 | 93.904 | +5.61% | +0.45% | 0.74x | 0.7 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | INJ/USD | 5.267 | 93.322 | 96.204 | +7.95% | +0.11% | 0.65x | 7.6 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BCH/USD | 171.29 | 91.807 | 89.318 | +8.51% | -0.85% | 1.67x | 5.8 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AAVE/USD | 83.72 | 91.510 | 84.794 | +9.77% | +1.55% | 0.90x | 10.8 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.247e-06 | 91.271 | 92.283 | +8.02% | +0.15% | 0.82x | 6.2 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 45076.6 | 90.649 | 88.320 | +4.76% | +0.38% | 1.04x | 0.0 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 10 | UNI/USD | 3.9233 | 86.399 | 85.945 | +4.77% | +0.67% | 0.71x | 4.8 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5825 | 85.310 | 80.111 | +3.83% | +0.67% | 1.18x | 3.4 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TAO/USD | 151.9822 | 84.568 | 88.399 | +5.45% | +0.33% | 0.45x | 9.5 | 2026-12-06T12:16:26.246525+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 99.169 | 60.19 | +0.45% | 1.38x |
| 2 | INJ/USD | 96.204 | 5.267 | +0.11% | 0.65x |
| 3 | ETH/USD | 95.819 | 1405.39 | +0.16% | 0.90x |
| 4 | XDG/USD | 93.904 | 0.0469858 | +0.45% | 0.74x |
| 5 | PEPE/USD | 92.283 | 3.247e-06 | +0.15% | 0.82x |
| 6 | HYPE/USD | 89.734 | 61.78 | +0.18% | 7.77x |
| 7 | BCH/USD | 89.318 | 171.29 | -0.85% | 1.67x |
| 8 | TAO/USD | 88.399 | 151.9822 | +0.33% | 0.45x |
| 9 | XBT/USD | 88.320 | 45076.6 | +0.38% | 1.04x |
| 10 | UNI/USD | 85.945 | 3.9233 | +0.67% | 0.71x |
| 11 | AAVE/USD | 84.794 | 83.72 | +1.55% | 0.90x |
| 12 | SUI/USD | 80.111 | 0.5825 | +0.67% | 1.18x |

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

- Persisted scans: 3242; predictions: 29865; observations: 1966240.
- Matured sampled outcomes across 1/6/24/48h: 83775; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 523 (sampled only; not a success-rate estimate).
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

**Writer:** 47648133466 · **Generation:** 3242 · **Legacy run:** 47648133466
**Main quote time:** 2026-12-06T12:16:32.179323+00:00 · **Legacy report time:** 2026-12-06T12:17:00.538432+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.78 | 105.62 | +0.18% | 7.77x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 60.19 | 105.19 | +0.45% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1405.39 | 95.67 | +0.16% | 0.90x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0469858 | 93.59 | +0.45% | 0.74x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 5 | INJ/USD | 5.267 | 93.32 | +0.11% | 0.65x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 6 | BCH/USD | 171.29 | 91.81 | -0.85% | 1.67x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | AAVE/USD | 83.72 | 91.51 | +1.55% | 0.90x | STRONG 71/100 | HIGH 68/100 | Watch |
| 8 | PEPE/USD | 3.247e-06 | 91.27 | +0.15% | 0.82x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD ⭐ | 45076.6 | 90.65 | +0.38% | 1.04x | STRONG 90/100 | HIGH 62/100 | Watch |
| 10 | UNI/USD | 3.9233 | 86.40 | +0.67% | 0.71x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD ⭐ | 0.5825 | 85.31 | +0.67% | 1.18x | STRONG 88/100 | HIGH 62/100 | Watch |
| 12 | TAO/USD | 151.9822 | 84.57 | +0.33% | 0.45x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.81 | 100.00 | +0.18% | 7.77x | 42273 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 45092 | 100.00 | +0.38% | 1.04x | 264700 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 60.23 | 99.54 | +0.45% | 1.38x | 70752 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5831 | 98.60 | +0.67% | 1.18x | 20502 | STRONG 94/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, SOL/USD, XBT/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
