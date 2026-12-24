# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T05:45:08.491912+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51519572576
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0464d42f0721756d686cde46c83f23930d684812 (atomic ledger/results publication)
**Ledger generation:** 5241 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78589 | 82.114 | 65.442 | +1.50% | +0.33% | 3.56x | 0.1 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 69.11 | 80.506 | 64.346 | +1.44% | +0.23% | 16.06x | 1.4 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47529.3 | 79.151 | 62.803 | +1.12% | +0.27% | 4.84x | 0.0 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1539.4 | 76.916 | 61.786 | +0.97% | +0.03% | 4.40x | 0.1 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 721.32 | 76.329 | 61.869 | +1.35% | -0.11% | 3.21x | 5.1 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 59.43 | 72.522 | 57.353 | +0.46% | +0.03% | 2.59x | 1.7 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0500441 | 71.802 | 59.158 | +0.62% | -0.18% | 2.35x | 0.3 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.16562 | 71.180 | 50.686 | +2.49% | +1.10% | 3.25x | 12.7 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 9 | CC/USD | 0.08209 | 59.761 | 60.142 | +3.91% | -0.05% | 0.99x | 6.1 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | UNI/USD | 4.4156 | 58.962 | 44.189 | +1.32% | -0.05% | 3.73x | 1.1 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03692 | 51.553 | 48.283 | +1.32% | -0.19% | 1.42x | 2.7 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TAO/USD | 170.8565 | 48.901 | 57.980 | +1.24% | +0.04% | 0.07x | 11.4 | 2026-12-24T05:45:03.351737+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 65.442 | 0.78589 | +0.33% | 3.56x |
| 2 | HYPE/USD | 64.346 | 69.11 | +0.23% | 16.06x |
| 3 | XBT/USD | 62.803 | 47529.3 | +0.27% | 4.84x |
| 4 | ZEC/USD | 61.869 | 721.32 | -0.11% | 3.21x |
| 5 | ETH/USD | 61.786 | 1539.4 | +0.03% | 4.40x |
| 6 | CC/USD | 60.142 | 0.08209 | -0.05% | 0.99x |
| 7 | XDG/USD | 59.158 | 0.0500441 | -0.18% | 2.35x |
| 8 | TAO/USD | 57.980 | 170.8565 | +0.04% | 0.07x |
| 9 | SOL/USD | 57.353 | 59.43 | +0.03% | 2.59x |
| 10 | ONDO/USD | 50.686 | 0.16562 | +1.10% | 3.25x |
| 11 | NIGHT/USD | 48.283 | 0.03692 | -0.19% | 1.42x |
| 12 | UNI/USD | 44.189 | 4.4156 | -0.05% | 3.73x |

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

- Persisted scans: 5241; predictions: 50634; observations: 3165136.
- Matured sampled outcomes across 1/6/24/48h: 149502; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51519572576 · **Generation:** 5241 · **Legacy run:** 51519572576
**Main quote time:** 2026-12-24T05:45:08.491912+00:00 · **Legacy report time:** 2026-12-24T05:45:51.497607+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78589 | 82.11 | +0.33% | 3.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.11 | 80.51 | +0.23% | 16.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47529.3 | 79.15 | +0.27% | 4.84x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1539.4 | 76.92 | +0.03% | 4.40x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 721.32 | 76.33 | -0.11% | 3.21x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 59.43 | 72.52 | +0.03% | 2.59x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD | 0.0500441 | 71.80 | -0.18% | 2.35x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | ONDO/USD ⭐ | 0.16562 | 71.18 | +1.10% | 3.25x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 9 | CC/USD | 0.08209 | 59.76 | -0.05% | 0.99x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 10 | UNI/USD | 4.4156 | 58.96 | -0.05% | 3.73x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 11 | NIGHT/USD | 0.03692 | 51.55 | -0.19% | 1.42x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 12 | TAO/USD | 170.8565 | 48.90 | +0.04% | 0.07x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78591 | 78.03 | +0.33% | 3.56x | 20662 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.11 | 75.07 | +0.23% | 16.06x | 11516 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 47504.6 | 73.53 | +0.27% | 4.84x | 134552 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ONDO/USD ⭐ | 0.16579 | 70.23 | +1.10% | 3.25x | 8386 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD | 0.05602 | 56.85 | +0.75% | 2.02x | 6136 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD, HYPE/USD, XBT/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
