# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T10:45:10.090989+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50033658534
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2ea289cb0e7e5d63564d147c125f0a57a4e6a586 (atomic ledger/results publication)
**Ledger generation:** 4484 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 160.6025 | 110.206 | 94.883 | +6.21% | +0.72% | 2.17x | 7.1 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | GEN/USD | 0.02993 | 109.585 | 89.450 | +7.47% | +5.61% | 0.51x | 6.7 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5591 | 108.221 | 96.884 | +6.11% | +0.85% | 1.71x | 1.8 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 56.83 | 106.419 | 88.764 | +4.95% | +0.53% | 4.95x | 1.8 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1420.44 | 104.859 | 86.714 | +4.54% | +0.63% | 2.82x | 0.1 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.44228 | 103.241 | 98.018 | +6.99% | +0.23% | 1.41x | 4.0 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 7 | VVV/USD | 26.483 | 98.062 | 83.647 | +7.11% | -0.12% | 2.84x | 21.9 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | FARTCOIN/USD | 0.07032 | 98.056 | 81.125 | +11.89% | +1.01% | 2.19x | 12.8 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 9 | ADA/USD | 0.127368 | 95.680 | 93.064 | +5.74% | +0.72% | 0.90x | 3.5 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 45423 | 94.914 | 77.942 | +3.28% | +0.39% | 2.75x | 0.0 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | ENA/USD | 0.1105 | 91.236 | 87.082 | +8.02% | +0.27% | 1.28x | 18.1 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AAVE/USD | 92.17 | 82.244 | 91.720 | +6.80% | -0.08% | 0.09x | 5.4 | 2026-12-17T10:45:03.566976+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 98.018 | 7.44228 | +0.23% | 1.41x |
| 2 | SUI/USD | 96.884 | 0.5591 | +0.85% | 1.71x |
| 3 | TAO/USD | 94.883 | 160.6025 | +0.72% | 2.17x |
| 4 | ADA/USD | 93.064 | 0.127368 | +0.72% | 0.90x |
| 5 | AAVE/USD | 91.720 | 92.17 | -0.08% | 0.09x |
| 6 | GEN/USD | 89.450 | 0.02993 | +5.61% | 0.51x |
| 7 | SOL/USD | 88.764 | 56.83 | +0.53% | 4.95x |
| 8 | ENA/USD | 87.082 | 0.1105 | +0.27% | 1.28x |
| 9 | ETH/USD | 86.714 | 1420.44 | +0.63% | 2.82x |
| 10 | VVV/USD | 83.647 | 26.483 | -0.12% | 2.84x |
| 11 | FARTCOIN/USD | 81.125 | 0.07032 | +1.01% | 2.19x |
| 12 | XBT/USD | 77.942 | 45423 | +0.39% | 2.75x |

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

- Persisted scans: 4484; predictions: 43680; observations: 2710546.
- Matured sampled outcomes across 1/6/24/48h: 128859; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50033658534 · **Generation:** 4484 · **Legacy run:** 50033658534
**Main quote time:** 2026-12-17T10:45:10.090989+00:00 · **Legacy report time:** 2026-12-17T10:45:34.808135+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 160.6025 | 110.21 | +0.72% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GEN/USD | 0.02993 | 109.59 | +5.61% | 0.51x | STRONG 80/100 | VERY_HIGH 80/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5591 | 108.22 | +0.85% | 1.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 56.83 | 106.42 | +0.53% | 4.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1420.44 | 104.86 | +0.63% | 2.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD ⭐ | 7.44228 | 103.24 | +0.23% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | VVV/USD | 26.483 | 98.06 | -0.12% | 2.84x | MODERATE 69/100 | VERY_HIGH 73/100 | Watch |
| 8 | FARTCOIN/USD | 0.07032 | 98.06 | +1.01% | 2.19x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 9 | ADA/USD | 0.127368 | 95.68 | +0.72% | 0.90x | STRONG 78/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD ⭐ | 45423 | 94.91 | +0.39% | 2.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | ENA/USD ⭐ | 0.1105 | 91.24 | +0.27% | 1.28x | STRONG 86/100 | HIGH 61/100 | Watch |
| 12 | AAVE/USD | 92.17 | 82.24 | -0.08% | 0.09x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1420.14 | 100.00 | +0.63% | 2.82x | 52969 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 56.81 | 100.00 | +0.53% | 4.95x | 31069 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 45421.2 | 99.42 | +0.39% | 2.75x | 199401 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5591 | 98.23 | +0.85% | 1.71x | 8036 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 7.4401 | 94.53 | +0.23% | 1.41x | 8782 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD ⭐ | 160.4883 | 91.85 | +0.72% | 2.17x | 8336 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XMR/USD | 360.35 | 91.82 | +0.41% | 1.30x | 10624 | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | NIGHT/USD | 0.0337 | 88.82 | +0.63% | 1.03x | 21341 | STRONG 79/100 | HIGH 62/100 | Watch |
| 9 | ENA/USD ⭐ | 0.1105 | 84.62 | +0.27% | 1.28x | 6935 | STRONG 82/100 | HIGH 61/100 | Watch |

**Same-run overlap:** TAO/USD, SUI/USD, SOL/USD, ETH/USD, LINK/USD, XBT/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
