# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T10:46:46.613451+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53126854608
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 57ccab3f757602eecd405a92c01cfe0356eb4cd4 (atomic ledger/results publication)
**Ledger generation:** 6143 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6553 | 104.829 | 97.032 | +6.33% | +0.47% | 1.54x | 4.5 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1284 | 99.536 | 75.792 | +5.07% | +1.75% | 4.00x | 7.8 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.08084 | 98.300 | 76.188 | +4.80% | +2.26% | 2.08x | 24.8 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | TIA/USD | 0.2617 | 95.635 | 72.877 | +7.92% | +1.55% | 2.74x | 7.6 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | NIGHT/USD | 0.04355 | 92.077 | 88.966 | +7.35% | +0.55% | 1.03x | 2.3 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ADA/USD | 0.127683 | 89.093 | 70.179 | +2.48% | +0.86% | 2.46x | 4.3 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | FARTCOIN/USD | 0.06475 | 88.528 | 79.696 | +8.57% | +1.50% | 1.13x | 12.4 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 7.54301 | 83.919 | 67.235 | +1.92% | +0.34% | 8.02x | 2.4 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ZEC/USD | 1028.85 | 72.333 | 66.109 | +1.75% | +0.42% | 1.41x | 2.3 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.76352 | 67.503 | 67.999 | +4.68% | -0.09% | 1.00x | 19.2 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 71.4 | 63.798 | 67.803 | +2.03% | +0.35% | 0.42x | 2.8 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 60.78 | 62.502 | 66.483 | +1.76% | +0.40% | 0.40x | 1.6 | 2027-01-01T10:46:40.518718+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.032 | 2.6553 | +0.47% | 1.54x |
| 2 | NIGHT/USD | 88.966 | 0.04355 | +0.55% | 1.03x |
| 3 | FARTCOIN/USD | 79.696 | 0.06475 | +1.50% | 1.13x |
| 4 | STRK/USD | 76.188 | 0.08084 | +2.26% | 2.08x |
| 5 | ENA/USD | 75.792 | 0.1284 | +1.75% | 4.00x |
| 6 | TIA/USD | 72.877 | 0.2617 | +1.55% | 2.74x |
| 7 | ADA/USD | 70.179 | 0.127683 | +0.86% | 2.46x |
| 8 | DGAI/USD | 67.999 | 0.76352 | -0.09% | 1.00x |
| 9 | HYPE/USD | 67.803 | 71.4 | +0.35% | 0.42x |
| 10 | LINK/USD | 67.235 | 7.54301 | +0.34% | 8.02x |
| 11 | SOL/USD | 66.483 | 60.78 | +0.40% | 0.40x |
| 12 | ZEC/USD | 66.109 | 1028.85 | +0.42% | 1.41x |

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

- Persisted scans: 6143; predictions: 59607; observations: 3710099.
- Matured sampled outcomes across 1/6/24/48h: 185028; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1401 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53126854608 · **Generation:** 6143 · **Legacy run:** 53126854608
**Main quote time:** 2027-01-01T10:46:46.613451+00:00 · **Legacy report time:** 2027-01-01T10:47:32.737141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6553 | 104.83 | +0.47% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1284 | 99.54 | +1.75% | 4.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.08084 | 98.30 | +2.26% | 2.08x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | TIA/USD ⭐ | 0.2617 | 95.64 | +1.55% | 2.74x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | NIGHT/USD ⭐ | 0.04355 | 92.08 | +0.55% | 1.03x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD ⭐ | 0.127683 | 89.09 | +0.86% | 2.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | FARTCOIN/USD ⭐ | 0.06475 | 88.53 | +1.50% | 1.13x | STRONG 84/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 7.54301 | 83.92 | +0.34% | 8.02x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | ZEC/USD | 1028.85 | 72.33 | +0.42% | 1.41x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | DGAI/USD | 0.76352 | 67.50 | -0.09% | 1.00x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | HYPE/USD | 71.4 | 63.80 | +0.35% | 0.42x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 60.78 | 62.50 | +0.40% | 0.40x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08081 | 96.10 | +2.26% | 2.08x | 11445 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6617 | 96.08 | +0.47% | 1.54x | 21373 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1283 | 91.74 | +1.75% | 4.00x | 4811 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04345 | 86.54 | +0.55% | 1.03x | 12669 | STRONG 88/100 | HIGH 62/100 | Watch |
| 5 | TIA/USD ⭐ | 0.2619 | 82.65 | +1.55% | 2.74x | 2999 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 6 | FARTCOIN/USD ⭐ | 0.06475 | 81.57 | +1.50% | 1.13x | 2958 | STRONG 81/100 | HIGH 68/100 | Watch |
| 7 | ADA/USD ⭐ | 0.12788 | 80.62 | +0.86% | 2.46x | 13238 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | DRIFT/USD | 0.006789 | 77.00 | +1.93% | 1.09x | 6383 | MODERATE 68/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** NEAR/USD, ENA/USD, STRK/USD, TIA/USD, NIGHT/USD, ADA/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
