# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T21:35:30.045906+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47571469273
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ff88a62f75aff36da1cd922f13a0f4c99650b4ba (atomic ledger/results publication)
**Ledger generation:** 3168 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.110496 | 113.488 | 98.461 | +6.51% | +0.27% | 2.37x | 3.1 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HBAR/USD | 0.04753 | 111.550 | 97.894 | +7.97% | +1.39% | 1.67x | 4.2 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.0683 | 108.654 | 87.878 | +5.81% | +1.16% | 2.98x | 5.9 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ENA/USD | 0.0889 | 103.899 | 81.487 | +4.59% | +1.48% | 2.96x | 11.3 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 24.047 | 102.831 | 96.251 | +11.23% | +2.12% | 0.60x | 7.5 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.007e-06 | 100.059 | 95.008 | +8.13% | +0.30% | 1.36x | 10.0 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7632 | 89.603 | 80.497 | +10.74% | +1.35% | 1.23x | 1.3 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1204 | 86.904 | 62.597 | +4.60% | +1.86% | 2.94x | 8.3 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 98/100 | HIGH 60/100 | Consider small entry | WATCH |
| 9 | SKY/USD | 0.04432 | 77.954 | 70.846 | +10.80% | +0.77% | 1.33x | 18.1 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.0746 | 76.171 | 70.434 | +9.00% | +1.77% | 0.69x | 28.2 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | XRP/USD | 0.73967 | 75.932 | 58.456 | +0.59% | +0.50% | 8.05x | 1.4 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | SUI/USD | 0.5662 | 68.297 | 68.500 | +2.05% | +0.80% | 0.58x | 1.8 | 2026-12-05T21:35:23.489165+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 98.461 | 0.110496 | +0.27% | 2.37x |
| 2 | HBAR/USD | 97.894 | 0.04753 | +1.39% | 1.67x |
| 3 | VVV/USD | 96.251 | 24.047 | +2.12% | 0.60x |
| 4 | PEPE/USD | 95.008 | 3.007e-06 | +0.30% | 1.36x |
| 5 | CC/USD | 87.878 | 0.0683 | +1.16% | 2.98x |
| 6 | ENA/USD | 81.487 | 0.0889 | +1.48% | 2.96x |
| 7 | TRUMP/USD | 80.497 | 0.7632 | +1.35% | 1.23x |
| 8 | SKY/USD | 70.846 | 0.04432 | +0.77% | 1.33x |
| 9 | USELESS/USD | 70.434 | 0.0746 | +1.77% | 0.69x |
| 10 | SUI/USD | 68.500 | 0.5662 | +0.80% | 0.58x |
| 11 | WIF/USD | 62.597 | 0.1204 | +1.86% | 2.94x |
| 12 | XRP/USD | 58.456 | 0.73967 | +0.50% | 8.05x |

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

- Persisted scans: 3168; predictions: 28978; observations: 1921322.
- Matured sampled outcomes across 1/6/24/48h: 80629; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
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

**Writer:** 47571469273 · **Generation:** 3168 · **Legacy run:** 47571469273
**Main quote time:** 2026-12-05T21:35:30.045906+00:00 · **Legacy report time:** 2026-12-05T21:35:59.127837+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.110496 | 113.49 | +0.27% | 2.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HBAR/USD ⭐ | 0.04753 | 111.55 | +1.39% | 1.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.0683 | 108.65 | +1.16% | 2.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.0889 | 103.90 | +1.48% | 2.96x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | VVV/USD | 24.047 | 102.83 | +2.12% | 0.60x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.007e-06 | 100.06 | +0.30% | 1.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | TRUMP/USD ⭐ | 0.7632 | 89.60 | +1.35% | 1.23x | STRONG 90/100 | HIGH 67/100 | Watch |
| 8 | WIF/USD ⭐ | 0.1204 | 86.90 | +1.86% | 2.94x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 9 | SKY/USD ⭐ | 0.04432 | 77.95 | +0.77% | 1.33x | STRONG 89/100 | HIGH 66/100 | Watch |
| 10 | USELESS/USD | 0.0746 | 76.17 | +1.77% | 0.69x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 11 | XRP/USD | 0.73967 | 75.93 | +0.50% | 8.05x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 12 | SUI/USD | 0.5662 | 68.30 | +0.80% | 0.58x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.0889 | 97.28 | +1.48% | 2.96x | 10847 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.110541 | 97.23 | +0.27% | 2.37x | 31168 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HBAR/USD ⭐ | 0.04756 | 94.23 | +1.39% | 1.67x | 34759 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.0683 | 93.82 | +1.16% | 2.98x | 10953 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 3.007e-06 | 87.32 | +0.30% | 1.36x | 16269 | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | WIF/USD ⭐ | 0.1202 | 86.04 | +1.86% | 2.94x | 3180 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 7 | MEGA/USD | 0.03899 | 85.72 | +3.79% | 1.08x | 7541 | MODERATE 63/100 | EXTREME 94/100 | Do nothing |
| 8 | ATOM/USD | 0.996 | 83.67 | +0.89% | 11.25x | 4997 | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 9 | TRUMP/USD ⭐ | 0.7625 | 80.55 | +1.35% | 1.23x | 4829 | STRONG 85/100 | HIGH 67/100 | Watch |
| 10 | SKY/USD ⭐ | 0.04438 | 76.54 | +0.77% | 1.33x | 5427 | STRONG 93/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XLM/USD, HBAR/USD, CC/USD, ENA/USD, PEPE/USD, TRUMP/USD, WIF/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
