# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T05:00:25.513235+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52682538405
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 86b88bce2cc3b8bc201382aa369031da20046a12 (atomic ledger/results publication)
**Ledger generation:** 5898 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09409 | 92.757 | 87.422 | +5.03% | +0.53% | 1.27x | 1.1 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 36.346 | 77.545 | 63.905 | +1.94% | -0.27% | 3.08x | 9.4 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003415 | 74.166 | 72.935 | +4.21% | -0.18% | 1.21x | 2.9 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 4 | STRK/USD | 0.06161 | 67.495 | 76.527 | +4.99% | -0.40% | 0.30x | 9.7 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.042 | 60.452 | 64.130 | +2.92% | +0.05% | 0.61x | 2.4 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BASED/USD | 0.06325 | 59.396 | 59.063 | +5.01% | -0.14% | 1.10x | 17.4 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | ZEC/USD | 875.67 | 56.319 | 61.484 | +1.25% | -0.14% | 0.55x | 4.6 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 65.13 | 56.149 | 58.015 | +0.54% | +0.20% | 0.71x | 1.5 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1543.5 | 53.940 | 58.299 | +0.48% | +0.01% | 0.56x | 0.1 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AKT/USD | 0.355 | 53.873 | 38.592 | +1.52% | +0.06% | 2.66x | 5.6 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 11 | KMNO/USD | 0.01846 | 49.795 | 51.164 | +3.65% | +0.60% | 0.56x | 10.9 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | TIA/USD | 0.2375 | 40.525 | 32.185 | +0.51% | -0.17% | 1.92x | 4.2 | 2026-12-30T05:00:16.929202+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 87.422 | 0.09409 | +0.53% | 1.27x |
| 2 | STRK/USD | 76.527 | 0.06161 | -0.40% | 0.30x |
| 3 | PENGU/USD | 72.935 | 0.003415 | -0.18% | 1.21x |
| 4 | NIGHT/USD | 64.130 | 0.042 | +0.05% | 0.61x |
| 5 | VVV/USD | 63.905 | 36.346 | -0.27% | 3.08x |
| 6 | ZEC/USD | 61.484 | 875.67 | -0.14% | 0.55x |
| 7 | BASED/USD | 59.063 | 0.06325 | -0.14% | 1.10x |
| 8 | ETH/USD | 58.299 | 1543.5 | +0.01% | 0.56x |
| 9 | HYPE/USD | 58.015 | 65.13 | +0.20% | 0.71x |
| 10 | KMNO/USD | 51.164 | 0.01846 | +0.60% | 0.56x |
| 11 | AKT/USD | 38.592 | 0.355 | +0.06% | 2.66x |
| 12 | TIA/USD | 32.185 | 0.2375 | -0.17% | 1.92x |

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

- Persisted scans: 5898; predictions: 56806; observations: 3561867.
- Matured sampled outcomes across 1/6/24/48h: 173104; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1162 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52682538405 · **Generation:** 5898 · **Legacy run:** 52682538405
**Main quote time:** 2026-12-30T05:00:25.513235+00:00 · **Legacy report time:** 2026-12-30T05:01:00.583414+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09409 | 92.76 | +0.53% | 1.27x | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 36.346 | 77.55 | -0.27% | 3.08x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD | 0.003415 | 74.17 | -0.18% | 1.21x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 4 | STRK/USD | 0.06161 | 67.50 | -0.40% | 0.30x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.042 | 60.45 | +0.05% | 0.61x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | BASED/USD | 0.06325 | 59.40 | -0.14% | 1.10x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 7 | ZEC/USD | 875.67 | 56.32 | -0.14% | 0.55x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | HYPE/USD | 65.13 | 56.15 | +0.20% | 0.71x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1543.5 | 53.94 | +0.01% | 0.56x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | AKT/USD | 0.355 | 53.87 | +0.06% | 2.66x | STRONG 72/100 | HIGH 67/100 | Watch |
| 11 | KMNO/USD | 0.01846 | 49.80 | +0.60% | 0.56x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 12 | TIA/USD | 0.2375 | 40.53 | -0.17% | 1.92x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09388 | 90.61 | +0.53% | 1.27x | 17251 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
