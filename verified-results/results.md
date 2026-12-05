# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T09:40:27.085158+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47504951437
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f3de207b10a88d349c1c023e85c7e26b5f1ae7ca (atomic ledger/results publication)
**Ledger generation:** 3110 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.372 | 95.425 | 75.808 | +3.48% | +0.92% | 3.87x | 7.1 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BILL/USD | 0.003532 | 95.133 | 70.612 | +11.07% | +1.90% | 3.48x | 14.2 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 98/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | TRUMP/USD | 0.7397 | 94.120 | 78.917 | +7.33% | +0.04% | 4.36x | 8.1 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XLM/USD | 0.106645 | 90.541 | 74.119 | +2.80% | +0.33% | 2.48x | 0.9 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.74998 | 83.439 | 68.213 | +1.99% | +0.13% | 2.46x | 1.5 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 3.7849 | 80.975 | 65.085 | +1.78% | +0.36% | 2.41x | 4.8 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ASTER/USD | 0.36321 | 77.551 | 77.248 | +6.69% | +0.87% | 0.59x | 14.3 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | BNB/USD | 440.21 | 76.667 | 70.969 | +2.44% | +0.21% | 1.47x | 2.3 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 33.99 | 75.963 | 59.340 | +1.04% | +0.32% | 3.50x | 5.9 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | HBAR/USD | 0.04444 | 74.205 | 59.430 | +0.95% | -0.04% | 9.84x | 4.5 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ADA/USD | 0.121692 | 68.981 | 51.839 | +0.26% | +0.43% | 7.76x | 9.9 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5622 | 64.054 | 62.559 | +1.33% | +0.37% | 0.96x | 3.6 | 2026-12-05T09:40:20.615544+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 78.917 | 0.7397 | +0.04% | 4.36x |
| 2 | ASTER/USD | 77.248 | 0.36321 | +0.87% | 0.59x |
| 3 | VVV/USD | 75.808 | 22.372 | +0.92% | 3.87x |
| 4 | XLM/USD | 74.119 | 0.106645 | +0.33% | 2.48x |
| 5 | BNB/USD | 70.969 | 440.21 | +0.21% | 1.47x |
| 6 | BILL/USD | 70.612 | 0.003532 | +1.90% | 3.48x |
| 7 | XRP/USD | 68.213 | 0.74998 | +0.13% | 2.46x |
| 8 | UNI/USD | 65.085 | 3.7849 | +0.36% | 2.41x |
| 9 | SUI/USD | 62.559 | 0.5622 | +0.37% | 0.96x |
| 10 | HBAR/USD | 59.430 | 0.04444 | -0.04% | 9.84x |
| 11 | LTC/USD | 59.340 | 33.99 | +0.32% | 3.50x |
| 12 | ADA/USD | 51.839 | 0.121692 | +0.43% | 7.76x |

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

- Persisted scans: 3110; predictions: 28319; observations: 1886116.
- Matured sampled outcomes across 1/6/24/48h: 78162; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47504951437 · **Generation:** 3110 · **Legacy run:** 47504951437
**Main quote time:** 2026-12-05T09:40:27.085158+00:00 · **Legacy report time:** 2026-12-05T09:41:01.310528+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.372 | 95.43 | +0.92% | 3.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BILL/USD ⭐ | 0.003532 | 95.13 | +1.90% | 3.48x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | TRUMP/USD | 0.7397 | 94.12 | +0.04% | 4.36x | STRONG 92/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD ⭐ | 0.106645 | 90.54 | +0.33% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.74998 | 83.44 | +0.13% | 2.46x | STRONG 97/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 3.7849 | 80.97 | +0.36% | 2.41x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | ASTER/USD | 0.36321 | 77.55 | +0.87% | 0.59x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 8 | BNB/USD ⭐ | 440.21 | 76.67 | +0.21% | 1.47x | STRONG 93/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 33.99 | 75.96 | +0.32% | 3.50x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 10 | HBAR/USD | 0.04444 | 74.20 | -0.04% | 9.84x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 11 | ADA/USD | 0.121692 | 68.98 | +0.43% | 7.76x | STRONG 89/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5622 | 64.05 | +0.37% | 0.96x | MODERATE 62/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 22.406 | 91.45 | +0.92% | 3.87x | 14135 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD ⭐ | 0.10666 | 85.52 | +0.33% | 2.48x | 32018 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BILL/USD ⭐ | 0.003532 | 85.34 | +1.90% | 3.48x | 3603 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | BNB/USD ⭐ | 440.52 | 79.23 | +0.21% | 1.47x | 19522 | STRONG 95/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.75012 | 78.89 | +0.13% | 2.46x | 128870 | STRONG 94/100 | HIGH 55/100 | Watch |
| 6 | LIGHTER/USD | 2.127 | 73.98 | +0.76% | 1.48x | 9073 | MODERATE 67/100 | HIGH 67/100 | Watch |

**Same-run overlap:** VVV/USD, BILL/USD, XLM/USD, XRP/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
