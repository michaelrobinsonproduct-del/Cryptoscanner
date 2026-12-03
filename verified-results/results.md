# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T15:58:30.168008+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47144216766
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 51607ce1acdb41afda2a0146c6ff89f1886edb1e (atomic ledger/results publication)
**Ledger generation:** 2880 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.5085 | 116.375 | 99.572 | +11.68% | +1.21% | 2.08x | 0.9 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.05136 | 107.891 | 92.441 | +7.72% | +2.06% | 1.52x | 9.7 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SHX/USD | 0.003424 | 96.177 | 75.413 | +7.00% | +1.15% | 6.61x | 2.9 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | XPL/USD | 0.04859 | 90.575 | 77.688 | +6.91% | +0.00% | 2.29x | 2.1 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 5 | INJ/USD | 6.371 | 88.681 | 91.164 | +5.76% | -0.03% | 0.77x | 1.6 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.8591 | 78.748 | 74.728 | +10.77% | +1.03% | 0.89x | 22.1 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.5821 | 76.488 | 78.933 | +8.10% | +0.00% | 0.76x | 25.9 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.41 | 70.719 | 66.776 | +1.90% | +0.31% | 1.24x | 3.1 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | BAT/USD | 0.07604 | 68.829 | 71.999 | +7.36% | +0.16% | 0.60x | 10.5 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.62888 | 68.424 | 67.212 | +5.50% | +0.66% | 0.79x | 13.1 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | PAXG/USD | 3733.39 | 68.023 | 74.448 | +2.87% | -0.17% | 0.44x | 1.2 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.05198 | 66.579 | 71.315 | +4.00% | -0.99% | 1.02x | 3.8 | 2026-12-03T15:58:23.569794+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.572 | 3.5085 | +1.21% | 2.08x |
| 2 | NIGHT/USD | 92.441 | 0.05136 | +2.06% | 1.52x |
| 3 | INJ/USD | 91.164 | 6.371 | -0.03% | 0.77x |
| 4 | PEARL/USD | 78.933 | 1.5821 | +0.00% | 0.76x |
| 5 | XPL/USD | 77.688 | 0.04859 | +0.00% | 2.29x |
| 6 | SHX/USD | 75.413 | 0.003424 | +1.15% | 6.61x |
| 7 | TRUMP/USD | 74.728 | 0.8591 | +1.03% | 0.89x |
| 8 | PAXG/USD | 74.448 | 3733.39 | -0.17% | 0.44x |
| 9 | BAT/USD | 71.999 | 0.07604 | +0.16% | 0.60x |
| 10 | HBAR/USD | 71.315 | 0.05198 | -0.99% | 1.02x |
| 11 | MORPHO/USD | 67.212 | 1.62888 | +0.66% | 0.79x |
| 12 | HYPE/USD | 66.776 | 65.41 | +0.31% | 1.24x |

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

- Persisted scans: 2880; predictions: 26263; observations: 1746881.
- Matured sampled outcomes across 1/6/24/48h: 72895; gap abstentions: 27627. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47144216766 · **Generation:** 2880 · **Legacy run:** 47144216766
**Main quote time:** 2026-12-03T15:58:30.168008+00:00 · **Legacy report time:** 2026-12-03T15:59:18.169497+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.5085 | 116.38 | +1.21% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.05136 | 107.89 | +2.06% | 1.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SHX/USD ⭐ | 0.003424 | 96.18 | +1.15% | 6.61x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | XPL/USD | 0.04859 | 90.58 | +0.00% | 2.29x | STRONG 90/100 | HIGH 60/100 | Watch |
| 5 | INJ/USD | 6.371 | 88.68 | -0.03% | 0.77x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 6 | TRUMP/USD | 0.8591 | 78.75 | +1.03% | 0.89x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 7 | PEARL/USD | 1.5821 | 76.49 | +0.00% | 0.76x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 8 | HYPE/USD | 65.41 | 70.72 | +0.31% | 1.24x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | BAT/USD | 0.07604 | 68.83 | +0.16% | 0.60x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 10 | MORPHO/USD | 1.62888 | 68.42 | +0.66% | 0.79x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 11 | PAXG/USD | 3733.39 | 68.02 | -0.17% | 0.44x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | HBAR/USD | 0.05198 | 66.58 | -0.99% | 1.02x | WEAK 43/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05153 | 98.90 | +2.06% | 1.52x | 20726 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.5155 | 92.93 | +1.21% | 2.08x | 52873 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SHX/USD ⭐ | 0.003439 | 82.04 | +1.15% | 6.61x | 2574 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | CT/USD | 0.144 | 75.89 | +0.63% | 1.74x | 2975 | STRONG 78/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, NIGHT/USD, SHX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
