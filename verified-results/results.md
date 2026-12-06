# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T10:26:39.703887+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47638282479
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c40e0a84a6601db065db2c9c6d0daeb93cc1e1f5 (atomic ledger/results publication)
**Ledger generation:** 3231 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07038 | 113.727 | 90.013 | +10.78% | +4.80% | 0.97x | 20.0 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | ETH/USD | 1412.28 | 112.288 | 98.672 | +6.36% | +0.34% | 2.19x | 1.6 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 59.98 | 110.141 | 96.624 | +6.07% | +1.03% | 1.84x | 1.7 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | BCH/USD | 172.61 | 107.588 | 86.685 | +9.34% | +1.42% | 2.38x | 11.0 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 61.89 | 105.399 | 91.856 | +5.38% | +0.47% | 2.12x | 1.6 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XDG/USD | 0.0465993 | 99.900 | 87.734 | +4.74% | +0.56% | 1.94x | 0.9 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | UNI/USD | 3.9084 | 99.046 | 83.403 | +4.37% | +0.78% | 2.18x | 4.4 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | INJ/USD | 5.231 | 98.454 | 96.173 | +7.21% | +1.73% | 0.36x | 7.7 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 151.7447 | 95.527 | 86.299 | +5.29% | +0.75% | 1.55x | 11.4 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 10 | LTC/USD | 33.17 | 92.788 | 73.683 | +2.88% | +0.82% | 3.37x | 3.0 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | PEPE/USD | 3.197e-06 | 91.671 | 87.823 | +6.35% | +0.95% | 0.91x | 15.7 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 44905.1 | 91.661 | 85.530 | +4.36% | +0.46% | 1.38x | 0.0 | 2026-12-06T10:26:31.446696+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 98.672 | 1412.28 | +0.34% | 2.19x |
| 2 | SOL/USD | 96.624 | 59.98 | +1.03% | 1.84x |
| 3 | INJ/USD | 96.173 | 5.231 | +1.73% | 0.36x |
| 4 | HYPE/USD | 91.856 | 61.89 | +0.47% | 2.12x |
| 5 | STRK/USD | 90.013 | 0.07038 | +4.80% | 0.97x |
| 6 | PEPE/USD | 87.823 | 3.197e-06 | +0.95% | 0.91x |
| 7 | XDG/USD | 87.734 | 0.0465993 | +0.56% | 1.94x |
| 8 | BCH/USD | 86.685 | 172.61 | +1.42% | 2.38x |
| 9 | TAO/USD | 86.299 | 151.7447 | +0.75% | 1.55x |
| 10 | XBT/USD | 85.530 | 44905.1 | +0.46% | 1.38x |
| 11 | UNI/USD | 83.403 | 3.9084 | +0.78% | 2.18x |
| 12 | LTC/USD | 73.683 | 33.17 | +0.82% | 3.37x |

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

- Persisted scans: 3231; predictions: 29733; observations: 1959563.
- Matured sampled outcomes across 1/6/24/48h: 83345; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 514 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47638282479 · **Generation:** 3231 · **Legacy run:** 47638282479
**Main quote time:** 2026-12-06T10:26:39.703887+00:00 · **Legacy report time:** 2026-12-06T10:27:10.611741+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.07038 | 113.73 | +4.80% | 0.97x | STRONG 75/100 | VERY_HIGH 78/100 | Watch |
| 2 | ETH/USD ⭐ | 1412.28 | 112.29 | +0.34% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 59.98 | 110.14 | +1.03% | 1.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | BCH/USD ⭐ | 172.61 | 107.59 | +1.42% | 2.38x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 61.89 | 105.40 | +0.47% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0465993 | 99.90 | +0.56% | 1.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | UNI/USD ⭐ | 3.9084 | 99.05 | +0.78% | 2.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | INJ/USD | 5.231 | 98.45 | +1.73% | 0.36x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD ⭐ | 151.7447 | 95.53 | +0.75% | 1.55x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 10 | LTC/USD | 33.17 | 92.79 | +0.82% | 3.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | PEPE/USD | 3.197e-06 | 91.67 | +0.95% | 0.91x | STRONG 71/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD ⭐ | 44905.1 | 91.66 | +0.46% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1412.75 | 100.00 | +0.34% | 2.19x | 96102 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.92 | 100.00 | +1.03% | 1.84x | 75759 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 44909.5 | 100.00 | +0.46% | 1.38x | 293148 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0465696 | 100.00 | +0.56% | 1.94x | 25149 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 61.92 | 99.43 | +0.47% | 2.12x | 48366 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD | 443.64 | 96.91 | +0.25% | 1.95x | 12912 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | UNI/USD ⭐ | 3.9034 | 95.25 | +0.78% | 2.18x | 21068 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | AAVE/USD | 80.13 | 93.31 | +1.25% | 12.58x | 9409 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | ARB/USD | 0.1063 | 90.37 | +0.76% | 4.02x | 5222 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 10 | BCH/USD ⭐ | 172.47 | 90.09 | +1.42% | 2.38x | 8519 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | TAO/USD ⭐ | 151.7447 | 89.44 | +0.75% | 1.55x | 18657 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | AVAX/USD | 5.519 | 86.35 | +0.40% | 4.54x | 10603 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SOL/USD, BCH/USD, HYPE/USD, XDG/USD, UNI/USD, TAO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
