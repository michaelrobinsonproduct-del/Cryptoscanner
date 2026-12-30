# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T22:05:54.101040+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52848508184
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d0041232ebe772294035bff860ab4bdc89986e11 (atomic ledger/results publication)
**Ledger generation:** 5987 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.8856 | 109.629 | 95.798 | +8.25% | -0.23% | 2.74x | 8.4 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09656 | 96.917 | 99.482 | +7.79% | +0.28% | 0.60x | 1.0 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003473 | 96.676 | 82.973 | +5.98% | -0.26% | 2.89x | 8.6 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 962.8 | 91.067 | 98.337 | +11.33% | -0.70% | 0.62x | 3.3 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5226 | 89.399 | 95.248 | +10.66% | -0.43% | 0.63x | 9.5 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LIGHTER/USD | 2.451 | 88.017 | 83.587 | +11.46% | +0.86% | 1.01x | 8.2 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1263 | 86.264 | 72.871 | +8.13% | -0.32% | 2.74x | 23.8 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04214 | 76.686 | 71.876 | +3.26% | -0.24% | 1.60x | 11.9 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ETH/USD | 1570.99 | 68.939 | 70.826 | +2.27% | -0.24% | 0.93x | 0.1 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 48971.6 | 68.082 | 68.817 | +1.98% | -0.18% | 1.02x | 0.0 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.48 | 59.766 | 61.800 | +1.08% | -0.34% | 0.96x | 1.5 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 12 | LTC/USD | 39.5 | 54.831 | 47.431 | +0.28% | -0.38% | 1.93x | 2.5 | 2026-12-30T22:05:46.962524+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.482 | 0.09656 | +0.28% | 0.60x |
| 2 | ZEC/USD | 98.337 | 962.8 | -0.70% | 0.62x |
| 3 | UNI/USD | 95.798 | 4.8856 | -0.23% | 2.74x |
| 4 | NEAR/USD | 95.248 | 2.5226 | -0.43% | 0.63x |
| 5 | LIGHTER/USD | 83.587 | 2.451 | +0.86% | 1.01x |
| 6 | PENGU/USD | 82.973 | 0.003473 | -0.26% | 2.89x |
| 7 | ENA/USD | 72.871 | 0.1263 | -0.32% | 2.74x |
| 8 | NIGHT/USD | 71.876 | 0.04214 | -0.24% | 1.60x |
| 9 | ETH/USD | 70.826 | 1570.99 | -0.24% | 0.93x |
| 10 | XBT/USD | 68.817 | 48971.6 | -0.18% | 1.02x |
| 11 | HYPE/USD | 61.800 | 65.48 | -0.34% | 0.96x |
| 12 | LTC/USD | 47.431 | 39.5 | -0.38% | 1.93x |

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

- Persisted scans: 5987; predictions: 57870; observations: 3615656.
- Matured sampled outcomes across 1/6/24/48h: 176903; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52848508184 · **Generation:** 5987 · **Legacy run:** 52848508184
**Main quote time:** 2026-12-30T22:05:54.101040+00:00 · **Legacy report time:** 2026-12-30T22:06:43.315640+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.8856 | 109.63 | -0.23% | 2.74x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.09656 | 96.92 | +0.28% | 0.60x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | PENGU/USD | 0.003473 | 96.68 | -0.26% | 2.89x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 962.8 | 91.07 | -0.70% | 0.62x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.5226 | 89.40 | -0.43% | 0.63x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | LIGHTER/USD ⭐ | 2.451 | 88.02 | +0.86% | 1.01x | STRONG 89/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD | 0.1263 | 86.26 | -0.32% | 2.74x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 8 | NIGHT/USD | 0.04214 | 76.69 | -0.24% | 1.60x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 9 | ETH/USD | 1570.99 | 68.94 | -0.24% | 0.93x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 48971.6 | 68.08 | -0.18% | 1.02x | WEAK 44/100 | HIGH 68/100 | Watch |
| 11 | HYPE/USD | 65.48 | 59.77 | -0.34% | 0.96x | WEAK 35/100 | HIGH 68/100 | Watch |
| 12 | LTC/USD | 39.5 | 54.83 | -0.38% | 1.93x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD | 33.348 | 89.27 | +0.66% | 1.27x | 7267 | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | LIGHTER/USD ⭐ | 2.45 | 80.24 | +0.86% | 1.01x | 5726 | STRONG 80/100 | HIGH 68/100 | Watch |

**Same-run overlap:** LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
