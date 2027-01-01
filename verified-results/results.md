# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T12:01:58.013433+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53134811295
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 35320808f1c7febf8860887a90877198294b69a7 (atomic ledger/results publication)
**Ledger generation:** 6148 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.083 | 115.856 | 92.193 | +7.60% | +1.73% | 4.82x | 15.6 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6714 | 89.039 | 97.941 | +6.97% | -0.35% | 0.28x | 4.1 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | TIA/USD | 0.2641 | 78.469 | 73.263 | +8.91% | +0.11% | 1.46x | 7.6 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1292 | 77.658 | 80.874 | +5.73% | -0.31% | 0.83x | 7.7 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1613.09 | 76.099 | 61.805 | +0.98% | -0.14% | 3.32x | 0.1 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04291 | 72.527 | 76.672 | +5.77% | -0.49% | 0.83x | 2.3 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ADA/USD | 0.128235 | 67.486 | 74.536 | +2.92% | -0.03% | 0.31x | 1.8 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ZEC/USD | 1027.47 | 66.672 | 65.199 | +1.62% | +0.35% | 0.97x | 2.2 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 71.49 | 65.728 | 69.405 | +2.16% | +0.17% | 0.55x | 1.4 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.74914 | 64.052 | 64.492 | +1.40% | -0.17% | 1.04x | 0.7 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | VVV/USD | 35.136 | 61.387 | 53.472 | +1.15% | -0.32% | 1.95x | 1.7 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SOL/USD | 60.65 | 58.848 | 64.957 | +1.54% | -0.10% | 0.44x | 1.6 | 2027-01-01T12:01:51.980969+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.941 | 2.6714 | -0.35% | 0.28x |
| 2 | STRK/USD | 92.193 | 0.083 | +1.73% | 4.82x |
| 3 | ENA/USD | 80.874 | 0.1292 | -0.31% | 0.83x |
| 4 | NIGHT/USD | 76.672 | 0.04291 | -0.49% | 0.83x |
| 5 | ADA/USD | 74.536 | 0.128235 | -0.03% | 0.31x |
| 6 | TIA/USD | 73.263 | 0.2641 | +0.11% | 1.46x |
| 7 | HYPE/USD | 69.405 | 71.49 | +0.17% | 0.55x |
| 8 | ZEC/USD | 65.199 | 1027.47 | +0.35% | 0.97x |
| 9 | SOL/USD | 64.957 | 60.65 | -0.10% | 0.44x |
| 10 | XRP/USD | 64.492 | 0.74914 | -0.17% | 1.04x |
| 11 | ETH/USD | 61.805 | 1613.09 | -0.14% | 3.32x |
| 12 | VVV/USD | 53.472 | 35.136 | -0.32% | 1.95x |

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

- Persisted scans: 6148; predictions: 59667; observations: 3713129.
- Matured sampled outcomes across 1/6/24/48h: 185282; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53134811295 · **Generation:** 6148 · **Legacy run:** 53134811295
**Main quote time:** 2027-01-01T12:01:58.013433+00:00 · **Legacy report time:** 2027-01-01T12:02:48.972166+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.083 | 115.86 | +1.73% | 4.82x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD | 2.6714 | 89.04 | -0.35% | 0.28x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2641 | 78.47 | +0.11% | 1.46x | STRONG 84/100 | HIGH 60/100 | Watch |
| 4 | ENA/USD | 0.1292 | 77.66 | -0.31% | 0.83x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1613.09 | 76.10 | -0.14% | 3.32x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.04291 | 72.53 | -0.49% | 0.83x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | ADA/USD | 0.128235 | 67.49 | -0.03% | 0.31x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | ZEC/USD | 1027.47 | 66.67 | +0.35% | 0.97x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 71.49 | 65.73 | +0.17% | 0.55x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.74914 | 64.05 | -0.17% | 1.04x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | VVV/USD | 35.136 | 61.39 | -0.32% | 1.95x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 12 | SOL/USD | 60.65 | 58.85 | -0.10% | 0.44x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08317 | 98.20 | +1.73% | 4.82x | 11092 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | POPCAT/USD | 0.02973 | 83.91 | +3.48% | 2.13x | 2749 | STRONG 92/100 | VERY_HIGH 76/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2639 | 73.43 | +0.11% | 1.46x | 3621 | STRONG 82/100 | HIGH 60/100 | Watch |

**Same-run overlap:** STRK/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
