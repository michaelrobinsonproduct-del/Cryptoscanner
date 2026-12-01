# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T09:27:32.505929+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46616147049
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3ff05cfcb17e4b0e225f96597fa5016798919c65 (atomic ledger/results publication)
**Ledger generation:** 2568 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.892 | 110.639 | 94.710 | +6.22% | +0.19% | 2.81x | 7.7 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002926 | 91.727 | 78.600 | +4.39% | -0.37% | 3.17x | 10.2 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 3 | QNT/USD | 146.3 | 86.440 | 70.275 | +4.54% | +0.23% | 12.00x | 5.5 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 3.2754 | 84.546 | 83.630 | +4.40% | -0.23% | 1.21x | 4.3 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1702.3 | 84.424 | 71.306 | +2.33% | -0.38% | 2.66x | 0.1 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.29 | 82.229 | 67.873 | +1.94% | +0.25% | 2.31x | 1.4 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 60836.6 | 75.921 | 70.260 | +2.18% | -0.33% | 1.73x | 0.0 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.95633 | 73.998 | 65.314 | +1.53% | -0.14% | 1.94x | 0.8 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 9 | GBP/USD | 1.30788 | 72.249 | 57.077 | +0.30% | +0.03% | 4.43x | 0.1 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SOL/USD | 73.29 | 63.940 | 62.043 | +1.10% | -0.29% | 1.33x | 1.4 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AUD/USD | 0.66569 | 61.295 | 46.152 | +0.68% | +0.03% | 8.24x | 2.1 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ADA/USD | 0.15083 | 59.444 | 67.647 | +2.48% | -0.11% | 0.23x | 5.0 | 2026-12-01T09:27:24.265706+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.710 | 25.892 | +0.19% | 2.81x |
| 2 | NEAR/USD | 83.630 | 3.2754 | -0.23% | 1.21x |
| 3 | PUMP/USD | 78.600 | 0.002926 | -0.37% | 3.17x |
| 4 | ETH/USD | 71.306 | 1702.3 | -0.38% | 2.66x |
| 5 | QNT/USD | 70.275 | 146.3 | +0.23% | 12.00x |
| 6 | XBT/USD | 70.260 | 60836.6 | -0.33% | 1.73x |
| 7 | HYPE/USD | 67.873 | 69.29 | +0.25% | 2.31x |
| 8 | ADA/USD | 67.647 | 0.15083 | -0.11% | 0.23x |
| 9 | XRP/USD | 65.314 | 0.95633 | -0.14% | 1.94x |
| 10 | SOL/USD | 62.043 | 73.29 | -0.29% | 1.33x |
| 11 | GBP/USD | 57.077 | 1.30788 | +0.03% | 4.43x |
| 12 | AUD/USD | 46.152 | 0.66569 | +0.03% | 8.24x |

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

- Persisted scans: 2568; predictions: 23012; observations: 1556424.
- Matured sampled outcomes across 1/6/24/48h: 60781; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 197 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46616147049 · **Generation:** 2568 · **Legacy run:** 46616147049
**Main quote time:** 2026-12-01T09:27:32.505929+00:00 · **Legacy report time:** 2026-12-01T09:28:29.011869+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.892 | 110.64 | +0.19% | 2.81x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PUMP/USD | 0.002926 | 91.73 | -0.37% | 3.17x | STRONG 71/100 | HIGH 67/100 | Watch |
| 3 | QNT/USD ⭐ | 146.3 | 86.44 | +0.23% | 12.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 3.2754 | 84.55 | -0.23% | 1.21x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1702.3 | 84.42 | -0.38% | 2.66x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD ⭐ | 69.29 | 82.23 | +0.25% | 2.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD | 60836.6 | 75.92 | -0.33% | 1.73x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.95633 | 74.00 | -0.14% | 1.94x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 9 | GBP/USD | 1.30788 | 72.25 | +0.03% | 4.43x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | SOL/USD | 73.29 | 63.94 | -0.29% | 1.33x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | AUD/USD | 0.66569 | 61.29 | +0.03% | 8.24x | STRONG 76/100 | HIGH 55/100 | Watch |
| 12 | ADA/USD | 0.15083 | 59.44 | -0.11% | 0.23x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.892 | 92.81 | +0.19% | 2.81x | 10747 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | QNT/USD ⭐ | 146.44 | 90.90 | +0.23% | 12.00x | 5965 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 69.19 | 73.75 | +0.25% | 2.31x | 21363 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, QNT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
