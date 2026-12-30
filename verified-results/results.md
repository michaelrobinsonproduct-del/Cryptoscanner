# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T16:31:50.514434+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52791121902
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c065d8d947af757356a6e60f12600c86991fab20 (atomic ledger/results publication)
**Ledger generation:** 5962 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.7845 | 107.950 | 95.318 | +6.01% | +0.73% | 1.90x | 3.6 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 940.73 | 104.317 | 98.246 | +8.78% | +0.35% | 1.43x | 3.5 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4272 | 95.872 | 96.291 | +6.48% | +0.42% | 0.75x | 7.4 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.09509 | 91.559 | 96.480 | +6.15% | -0.71% | 0.86x | 2.1 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003509 | 91.034 | 89.600 | +7.08% | +0.29% | 1.00x | 5.7 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XPL/USD | 0.02526 | 90.848 | 74.458 | +6.76% | +0.28% | 22.83x | 4.0 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 7 | LIGHTER/USD | 2.345 | 89.076 | 84.308 | +6.64% | +0.51% | 1.22x | 12.8 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1241 | 85.413 | 78.532 | +6.25% | +0.41% | 1.49x | 8.1 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0421 | 80.879 | 75.940 | +3.16% | +0.26% | 1.36x | 2.4 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.11902 | 76.888 | 81.824 | +4.73% | +0.20% | 0.41x | 12.6 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1575.34 | 67.902 | 72.268 | +2.55% | +0.32% | 0.40x | 1.1 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 48780.5 | 63.437 | 66.031 | +1.58% | +0.19% | 0.65x | 0.0 | 2026-12-30T16:31:42.236504+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.246 | 940.73 | +0.35% | 1.43x |
| 2 | CC/USD | 96.480 | 0.09509 | -0.71% | 0.86x |
| 3 | NEAR/USD | 96.291 | 2.4272 | +0.42% | 0.75x |
| 4 | UNI/USD | 95.318 | 4.7845 | +0.73% | 1.90x |
| 5 | PENGU/USD | 89.600 | 0.003509 | +0.29% | 1.00x |
| 6 | LIGHTER/USD | 84.308 | 2.345 | +0.51% | 1.22x |
| 7 | ALGO/USD | 81.824 | 0.11902 | +0.20% | 0.41x |
| 8 | ENA/USD | 78.532 | 0.1241 | +0.41% | 1.49x |
| 9 | NIGHT/USD | 75.940 | 0.0421 | +0.26% | 1.36x |
| 10 | XPL/USD | 74.458 | 0.02526 | +0.28% | 22.83x |
| 11 | ETH/USD | 72.268 | 1575.34 | +0.32% | 0.40x |
| 12 | XBT/USD | 66.031 | 48780.5 | +0.19% | 0.65x |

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

- Persisted scans: 5962; predictions: 57574; observations: 3600537.
- Matured sampled outcomes across 1/6/24/48h: 175638; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52791121902 · **Generation:** 5962 · **Legacy run:** 52791121902
**Main quote time:** 2026-12-30T16:31:50.514434+00:00 · **Legacy report time:** 2026-12-30T16:32:29.104154+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7845 | 107.95 | +0.73% | 1.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 940.73 | 104.32 | +0.35% | 1.43x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.4272 | 95.87 | +0.42% | 0.75x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.09509 | 91.56 | -0.71% | 0.86x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD ⭐ | 0.003509 | 91.03 | +0.29% | 1.00x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | XPL/USD ⭐ | 0.02526 | 90.85 | +0.28% | 22.83x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 7 | LIGHTER/USD ⭐ | 2.345 | 89.08 | +0.51% | 1.22x | STRONG 85/100 | HIGH 68/100 | Watch |
| 8 | ENA/USD ⭐ | 0.1241 | 85.41 | +0.41% | 1.49x | STRONG 98/100 | HIGH 55/100 | Watch |
| 9 | NIGHT/USD ⭐ | 0.0421 | 80.88 | +0.26% | 1.36x | STRONG 95/100 | HIGH 55/100 | Watch |
| 10 | ALGO/USD | 0.11902 | 76.89 | +0.20% | 0.41x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1575.34 | 67.90 | +0.32% | 0.40x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 48780.5 | 63.44 | +0.19% | 0.65x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.7837 | 95.33 | +0.73% | 1.90x | 6461 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 943.32 | 87.78 | +0.35% | 1.43x | 55224 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003509 | 84.92 | +0.29% | 1.00x | 9986 | STRONG 87/100 | HIGH 62/100 | Watch |
| 4 | LIGHTER/USD ⭐ | 2.345 | 81.85 | +0.51% | 1.22x | 7744 | STRONG 81/100 | HIGH 68/100 | Watch |
| 5 | XPL/USD ⭐ | 0.02526 | 79.70 | +0.28% | 22.83x | 2767 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | ENA/USD ⭐ | 0.1241 | 78.45 | +0.41% | 1.49x | 4202 | STRONG 89/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04208 | 76.58 | +0.26% | 1.36x | 33752 | STRONG 88/100 | HIGH 61/100 | Watch |
| 8 | MON/USD | 0.00947 | 73.68 | +0.42% | 1.06x | 4345 | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** UNI/USD, ZEC/USD, PENGU/USD, XPL/USD, LIGHTER/USD, ENA/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
