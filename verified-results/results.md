# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T03:20:18.850943+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47602229542
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6ad54520c3aaed634ca7b4b97383ca61a9613519 (atomic ledger/results publication)
**Ledger generation:** 3193 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 258.23 | 109.236 | 79.249 | +4.32% | +3.00% | 3.84x | 12.0 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1381.66 | 102.041 | 82.368 | +4.05% | +0.93% | 5.79x | 2.0 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 44053.7 | 91.195 | 70.941 | +2.38% | +1.05% | 3.64x | 1.5 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 59.05 | 89.146 | 84.251 | +4.42% | +0.39% | 1.29x | 3.4 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LTC/USD | 33 | 87.742 | 68.468 | +2.36% | +0.85% | 4.75x | 6.1 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.42525 | 86.860 | 67.687 | +2.12% | +0.83% | 3.21x | 4.3 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | UNI/USD | 3.8263 | 85.779 | 66.442 | +2.18% | +0.87% | 4.43x | 7.6 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0454741 | 85.594 | 68.885 | +2.21% | +1.03% | 2.15x | 3.2 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | BNB/USD | 439.78 | 82.652 | 75.709 | +3.54% | +0.97% | 1.21x | 2.0 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.569 | 82.405 | 63.223 | +1.43% | +0.90% | 2.47x | 3.5 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XRP/USD | 0.7446 | 81.096 | 61.537 | +1.02% | +0.91% | 3.89x | 1.2 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | HYPE/USD | 60.8 | 80.772 | 78.027 | +3.52% | +0.96% | 0.79x | 3.3 | 2026-12-06T03:20:11.188488+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 84.251 | 59.05 | +0.39% | 1.29x |
| 2 | ETH/USD | 82.368 | 1381.66 | +0.93% | 5.79x |
| 3 | XMR/USD | 79.249 | 258.23 | +3.00% | 3.84x |
| 4 | HYPE/USD | 78.027 | 60.8 | +0.96% | 0.79x |
| 5 | BNB/USD | 75.709 | 439.78 | +0.97% | 1.21x |
| 6 | XBT/USD | 70.941 | 44053.7 | +1.05% | 3.64x |
| 7 | XDG/USD | 68.885 | 0.0454741 | +1.03% | 2.15x |
| 8 | LTC/USD | 68.468 | 33 | +0.85% | 4.75x |
| 9 | LINK/USD | 67.687 | 7.42525 | +0.83% | 3.21x |
| 10 | UNI/USD | 66.442 | 3.8263 | +0.87% | 4.43x |
| 11 | SUI/USD | 63.223 | 0.569 | +0.90% | 2.47x |
| 12 | XRP/USD | 61.537 | 0.7446 | +0.91% | 3.89x |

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

- Persisted scans: 3193; predictions: 29277; observations: 1936497.
- Matured sampled outcomes across 1/6/24/48h: 81837; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 467 (sampled only; not a success-rate estimate).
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

**Writer:** 47602229542 · **Generation:** 3193 · **Legacy run:** 47602229542
**Main quote time:** 2026-12-06T03:20:18.850943+00:00 · **Legacy report time:** 2026-12-06T03:20:43.714655+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 258.23 | 109.24 | +3.00% | 3.84x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1381.66 | 102.04 | +0.93% | 5.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 44053.7 | 91.19 | +1.05% | 3.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 59.05 | 89.15 | +0.39% | 1.29x | STRONG 90/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 33 | 87.74 | +0.85% | 4.75x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 7.42525 | 86.86 | +0.83% | 3.21x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 7 | UNI/USD | 3.8263 | 85.78 | +0.87% | 4.43x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD | 0.0454741 | 85.59 | +1.03% | 2.15x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 9 | BNB/USD ⭐ | 439.78 | 82.65 | +0.97% | 1.21x | STRONG 86/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.569 | 82.40 | +0.90% | 2.47x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 11 | XRP/USD | 0.7446 | 81.10 | +0.91% | 3.89x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 12 | HYPE/USD | 60.8 | 80.77 | +0.96% | 0.79x | STRONG 70/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1383.43 | 100.00 | +0.93% | 5.79x | 99841 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 258.23 | 100.00 | +3.00% | 3.84x | 15347 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 59.06 | 98.96 | +0.39% | 1.29x | 78697 | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | BNB/USD ⭐ | 439.62 | 91.84 | +0.97% | 1.21x | 15145 | STRONG 91/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD ⭐ | 44073.5 | 89.73 | +1.05% | 3.64x | 322439 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | DRV/USD | 0.3419 | 81.75 | +0.49% | 6.71x | 8167 | STRONG 91/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XMR/USD, ETH/USD, XBT/USD, SOL/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
