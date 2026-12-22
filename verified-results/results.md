# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T21:53:21.367307+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51178758055
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3405d327a1df5ad58a54d2d8e2131e9ebf13f794 (atomic ledger/results publication)
**Ledger generation:** 5072 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10719 | 110.706 | 92.067 | +11.20% | +1.33% | 2.20x | 15.9 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47997 | 97.595 | 99.479 | +6.67% | -0.15% | 0.89x | 1.0 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0511468 | 95.918 | 96.509 | +7.24% | -0.23% | 1.06x | 7.0 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SOL/USD | 61.12 | 93.655 | 92.219 | +5.43% | +0.36% | 0.96x | 1.6 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 5 | HYPE/USD | 68.76 | 88.090 | 91.379 | +5.51% | -0.06% | 0.70x | 4.4 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2564 | 87.193 | 78.190 | +3.66% | +0.54% | 1.63x | 4.9 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ONDO/USD | 0.15588 | 85.368 | 87.131 | +5.55% | -0.02% | 0.83x | 13.5 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ETH/USD | 1547.96 | 80.944 | 84.009 | +4.19% | -0.03% | 0.71x | 0.6 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 43.22 | 80.539 | 80.045 | +3.74% | -0.76% | 1.43x | 2.3 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.7829 | 77.375 | 81.549 | +3.88% | +0.17% | 0.50x | 1.3 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TIA/USD | 0.243 | 77.121 | 66.541 | +5.33% | +0.21% | 1.95x | 4.1 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | STRONG 84/100 | HIGH 67/100 | Consider small entry | WATCH |
| 12 | OP/USD | 0.06356 | 75.248 | 73.854 | +8.84% | +0.19% | 1.04x | 4.7 | 2026-12-22T21:53:12.644705+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.479 | 47997 | -0.15% | 0.89x |
| 2 | XDG/USD | 96.509 | 0.0511468 | -0.23% | 1.06x |
| 3 | SOL/USD | 92.219 | 61.12 | +0.36% | 0.96x |
| 4 | ALGO/USD | 92.067 | 0.10719 | +1.33% | 2.20x |
| 5 | HYPE/USD | 91.379 | 68.76 | -0.06% | 0.70x |
| 6 | ONDO/USD | 87.131 | 0.15588 | -0.02% | 0.83x |
| 7 | ETH/USD | 84.009 | 1547.96 | -0.03% | 0.71x |
| 8 | XRP/USD | 81.549 | 0.7829 | +0.17% | 0.50x |
| 9 | LTC/USD | 80.045 | 43.22 | -0.76% | 1.43x |
| 10 | NEAR/USD | 78.190 | 2.2564 | +0.54% | 1.63x |
| 11 | OP/USD | 73.854 | 0.06356 | +0.19% | 1.04x |
| 12 | TIA/USD | 66.541 | 0.243 | +0.21% | 1.95x |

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

- Persisted scans: 5072; predictions: 49489; observations: 3063603.
- Matured sampled outcomes across 1/6/24/48h: 144544; gap abstentions: 49294. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1011 (sampled only; not a success-rate estimate).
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

**Writer:** 51178758055 · **Generation:** 5072 · **Legacy run:** 51178758055
**Main quote time:** 2026-12-22T21:53:21.367307+00:00 · **Legacy report time:** 2026-12-22T21:53:59.126107+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10719 | 110.71 | +1.33% | 2.20x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XBT/USD | 47997 | 97.60 | -0.15% | 0.89x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 3 | XDG/USD | 0.0511468 | 95.92 | -0.23% | 1.06x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 4 | SOL/USD | 61.12 | 93.66 | +0.36% | 0.96x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | HYPE/USD | 68.76 | 88.09 | -0.06% | 0.70x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.2564 | 87.19 | +0.54% | 1.63x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | ONDO/USD | 0.15588 | 85.37 | -0.02% | 0.83x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 8 | ETH/USD | 1547.96 | 80.94 | -0.03% | 0.71x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 43.22 | 80.54 | -0.76% | 1.43x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.7829 | 77.38 | +0.17% | 0.50x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | TIA/USD | 0.243 | 77.12 | +0.21% | 1.95x | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 12 | OP/USD | 0.06356 | 75.25 | +0.19% | 1.04x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10735 | 93.78 | +1.33% | 2.20x | 14799 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2487 | 86.05 | +0.54% | 1.63x | 17305 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD | 0.115761 | 82.98 | +0.23% | 1.10x | 6512 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
