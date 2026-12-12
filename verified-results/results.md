# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T04:00:23.542558+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48927742399
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ef7eb918096e3b0859670af54bfa3b8d3e4f4fb6 (atomic ledger/results publication)
**Ledger generation:** 3863 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1042 | 108.836 | 79.961 | +8.20% | +2.77% | 28.10x | 19.2 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 729.09 | 77.571 | 64.049 | +1.69% | -0.30% | 45.24x | 5.6 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.07084 | 62.607 | 63.056 | +5.54% | +0.06% | 0.93x | 14.1 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | ETH/USD | 1456.91 | 58.639 | 58.884 | +0.56% | -0.05% | 1.00x | 0.1 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5829 | 57.875 | 60.196 | +0.99% | +0.09% | 0.72x | 3.4 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.788 | 57.074 | 48.032 | +1.90% | +0.31% | 1.75x | 3.5 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 7 | XBT/USD | 47434.4 | 56.570 | 62.472 | +1.07% | -0.11% | 0.47x | 0.0 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5472 | 54.324 | 38.225 | +0.77% | +0.22% | 5.81x | 3.7 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | SOL/USD | 57.68 | 53.826 | 58.898 | +0.68% | -0.05% | 0.52x | 1.7 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.8093 | 52.831 | 42.431 | +1.00% | +0.22% | 1.93x | 0.3 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | TAO/USD | 147.284 | 52.284 | 52.179 | +0.39% | +0.25% | 0.89x | 3.4 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.7781 | 52.169 | 57.984 | +0.52% | -0.09% | 0.46x | 1.3 | 2026-12-12T04:00:16.115559+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 79.961 | 0.1042 | +2.77% | 28.10x |
| 2 | ZEC/USD | 64.049 | 729.09 | -0.30% | 45.24x |
| 3 | SYRUP/USD | 63.056 | 0.07084 | +0.06% | 0.93x |
| 4 | XBT/USD | 62.472 | 47434.4 | -0.11% | 0.47x |
| 5 | SUI/USD | 60.196 | 0.5829 | +0.09% | 0.72x |
| 6 | SOL/USD | 58.898 | 57.68 | -0.05% | 0.52x |
| 7 | ETH/USD | 58.884 | 1456.91 | -0.05% | 1.00x |
| 8 | XRP/USD | 57.984 | 0.7781 | -0.09% | 0.46x |
| 9 | TAO/USD | 52.179 | 147.284 | +0.25% | 0.89x |
| 10 | AVAX/USD | 48.032 | 5.788 | +0.31% | 1.75x |
| 11 | UNI/USD | 42.431 | 3.8093 | +0.22% | 1.93x |
| 12 | DOT/USD | 38.225 | 0.5472 | +0.22% | 5.81x |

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

- Persisted scans: 3863; predictions: 36593; observations: 2337948.
- Matured sampled outcomes across 1/6/24/48h: 105498; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 770 (sampled only; not a success-rate estimate).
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

**Writer:** 48927742399 · **Generation:** 3863 · **Legacy run:** 48927742399
**Main quote time:** 2026-12-12T04:00:23.542558+00:00 · **Legacy report time:** 2026-12-12T04:01:07.079699+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1042 | 108.84 | +2.77% | 28.10x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 729.09 | 77.57 | -0.30% | 45.24x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | SYRUP/USD | 0.07084 | 62.61 | +0.06% | 0.93x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 4 | ETH/USD | 1456.91 | 58.64 | -0.05% | 1.00x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | SUI/USD | 0.5829 | 57.88 | +0.09% | 0.72x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | AVAX/USD ⭐ | 5.788 | 57.07 | +0.31% | 1.75x | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 7 | XBT/USD | 47434.4 | 56.57 | -0.11% | 0.47x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DOT/USD | 0.5472 | 54.32 | +0.22% | 5.81x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | SOL/USD | 57.68 | 53.83 | -0.05% | 0.52x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | UNI/USD | 3.8093 | 52.83 | +0.22% | 1.93x | STRONG 71/100 | HIGH 60/100 | Watch |
| 11 | TAO/USD | 147.284 | 52.28 | +0.25% | 0.89x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.7781 | 52.17 | -0.09% | 0.46x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1041 | 94.92 | +2.77% | 28.10x | 3452 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AVAX/USD ⭐ | 5.788 | 59.55 | +0.31% | 1.75x | 2501 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ENA/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
