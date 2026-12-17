# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T12:46:19.237114+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50054902315
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fbb26f4560bdb5d37053a2daa480c40dd034abc1 (atomic ledger/results publication)
**Ledger generation:** 4492 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 160.955 | 113.626 | 97.367 | +6.44% | +0.25% | 2.83x | 5.3 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.130147 | 101.902 | 96.461 | +8.05% | +0.58% | 1.25x | 7.1 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 56.93 | 100.469 | 89.179 | +5.13% | -0.11% | 2.18x | 3.5 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.50746 | 94.832 | 96.721 | +7.93% | +0.07% | 0.77x | 6.6 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ETH/USD | 1439.12 | 94.520 | 95.886 | +5.91% | -0.14% | 0.93x | 1.0 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XBT/USD | 45632.6 | 93.017 | 81.278 | +3.76% | -0.33% | 2.34x | 0.0 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5623 | 92.668 | 98.221 | +6.72% | +0.02% | 0.44x | 3.6 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.853e-06 | 88.581 | 94.790 | +6.06% | +0.21% | 0.27x | 5.2 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1132 | 87.935 | 92.734 | +10.65% | -0.18% | 0.61x | 8.8 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XLM/USD | 0.119856 | 85.912 | 91.163 | +5.67% | +0.36% | 0.30x | 7.1 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.76583 | 82.808 | 86.556 | +4.52% | +0.01% | 0.62x | 0.1 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.3278 | 80.470 | 74.790 | +3.07% | -0.10% | 1.62x | 3.4 | 2026-12-17T12:46:12.340079+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SUI/USD | 98.221 | 0.5623 | +0.02% | 0.44x |
| 2 | TAO/USD | 97.367 | 160.955 | +0.25% | 2.83x |
| 3 | LINK/USD | 96.721 | 7.50746 | +0.07% | 0.77x |
| 4 | ADA/USD | 96.461 | 0.130147 | +0.58% | 1.25x |
| 5 | ETH/USD | 95.886 | 1439.12 | -0.14% | 0.93x |
| 6 | PEPE/USD | 94.790 | 3.853e-06 | +0.21% | 0.27x |
| 7 | ENA/USD | 92.734 | 0.1132 | -0.18% | 0.61x |
| 8 | XLM/USD | 91.163 | 0.119856 | +0.36% | 0.30x |
| 9 | SOL/USD | 89.179 | 56.93 | -0.11% | 2.18x |
| 10 | XRP/USD | 86.556 | 0.76583 | +0.01% | 0.62x |
| 11 | XBT/USD | 81.278 | 45632.6 | -0.33% | 2.34x |
| 12 | NEAR/USD | 74.790 | 2.3278 | -0.10% | 1.62x |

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

- Persisted scans: 4492; predictions: 43776; observations: 2715287.
- Matured sampled outcomes across 1/6/24/48h: 129339; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50054902315 · **Generation:** 4492 · **Legacy run:** 50054902315
**Main quote time:** 2026-12-17T12:46:19.237114+00:00 · **Legacy report time:** 2026-12-17T12:46:57.320956+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 160.955 | 113.63 | +0.25% | 2.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.130147 | 101.90 | +0.58% | 1.25x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 56.93 | 100.47 | -0.11% | 2.18x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.50746 | 94.83 | +0.07% | 0.77x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 5 | ETH/USD | 1439.12 | 94.52 | -0.14% | 0.93x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | XBT/USD | 45632.6 | 93.02 | -0.33% | 2.34x | STRONG 77/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5623 | 92.67 | +0.02% | 0.44x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.853e-06 | 88.58 | +0.21% | 0.27x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 9 | ENA/USD | 0.1132 | 87.93 | -0.18% | 0.61x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 10 | XLM/USD | 0.119856 | 85.91 | +0.36% | 0.30x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.76583 | 82.81 | +0.01% | 0.62x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.3278 | 80.47 | -0.10% | 1.62x | MODERATE 60/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 160.955 | 98.34 | +0.25% | 2.83x | 8804 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 41.48 | 94.91 | +1.12% | 6.43x | 17315 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | DOT/USD | 0.5712 | 92.75 | +0.37% | 2.60x | 12448 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ADA/USD ⭐ | 0.130079 | 91.69 | +0.58% | 1.25x | 10113 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
