# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T16:54:27.493767+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47871208239
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a883abd369f71c82d14ede79cdc839da549ecb03 (atomic ledger/results publication)
**Ledger generation:** 3414 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02239 | 93.784 | 71.713 | +11.01% | +1.41% | 5.27x | 22.4 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 310.65 | 89.142 | 77.064 | +4.16% | +0.37% | 2.02x | 14.2 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.122923 | 84.412 | 67.154 | +2.73% | +0.90% | 2.28x | 4.0 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 47575.2 | 77.238 | 71.919 | +2.56% | +0.01% | 1.53x | 2.1 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XPL/USD | 0.02545 | 76.172 | 77.805 | +8.67% | +1.40% | 0.14x | 3.9 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78819 | 74.681 | 71.648 | +2.47% | +0.17% | 1.22x | 1.3 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CT/USD | 0.1428 | 74.495 | 64.688 | +5.86% | -1.04% | 6.54x | 14.0 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4701 | 66.299 | 72.493 | +5.84% | +0.03% | 0.37x | 4.8 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | VVV/USD | 24.105 | 63.835 | 65.381 | +2.72% | -0.86% | 1.27x | 9.1 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.612e-06 | 63.738 | 70.013 | +2.94% | -0.06% | 0.40x | 11.1 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.265125 | 57.651 | 57.282 | +0.50% | -0.04% | 1.06x | 2.4 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1448.32 | 57.085 | 63.586 | +1.23% | -0.34% | 0.52x | 0.1 | 2026-12-07T16:54:21.234663+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XPL/USD | 77.805 | 0.02545 | +1.40% | 0.14x |
| 2 | XMR/USD | 77.064 | 310.65 | +0.37% | 2.02x |
| 3 | PEARL/USD | 72.493 | 1.4701 | +0.03% | 0.37x |
| 4 | XBT/USD | 71.919 | 47575.2 | +0.01% | 1.53x |
| 5 | FIGHT/USD | 71.713 | 0.02239 | +1.41% | 5.27x |
| 6 | XRP/USD | 71.648 | 0.78819 | +0.17% | 1.22x |
| 7 | PEPE/USD | 70.013 | 3.612e-06 | -0.06% | 0.40x |
| 8 | XLM/USD | 67.154 | 0.122923 | +0.90% | 2.28x |
| 9 | VVV/USD | 65.381 | 24.105 | -0.86% | 1.27x |
| 10 | CT/USD | 64.688 | 0.1428 | -1.04% | 6.54x |
| 11 | ETH/USD | 63.586 | 1448.32 | -0.34% | 0.52x |
| 12 | TRX/USD | 57.282 | 0.265125 | -0.04% | 1.06x |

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

- Persisted scans: 3414; predictions: 31892; observations: 2070656.
- Matured sampled outcomes across 1/6/24/48h: 90924; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 624 (sampled only; not a success-rate estimate).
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

**Writer:** 47871208239 · **Generation:** 3414 · **Legacy run:** 47871208239
**Main quote time:** 2026-12-07T16:54:27.493767+00:00 · **Legacy report time:** 2026-12-07T16:55:09.434844+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02239 | 93.78 | +1.41% | 5.27x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 2 | XMR/USD | 310.65 | 89.14 | +0.37% | 2.02x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.122923 | 84.41 | +0.90% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 47575.2 | 77.24 | +0.01% | 1.53x | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | XPL/USD | 0.02545 | 76.17 | +1.40% | 0.14x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 6 | XRP/USD | 0.78819 | 74.68 | +0.17% | 1.22x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | CT/USD | 0.1428 | 74.49 | -1.04% | 6.54x | MODERATE 62/100 | VERY_HIGH 83/100 | Watch |
| 8 | PEARL/USD | 1.4701 | 66.30 | +0.03% | 0.37x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 9 | VVV/USD | 24.105 | 63.83 | -0.86% | 1.27x | WEAK 42/100 | HIGH 61/100 | Watch |
| 10 | PEPE/USD | 3.612e-06 | 63.74 | -0.06% | 0.40x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | TRX/USD | 0.265125 | 57.65 | -0.04% | 1.06x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1448.32 | 57.08 | -0.34% | 0.52x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47589.1 | 86.28 | +0.56% | 1.38x | 177871 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD | 3.794 | 83.47 | +0.51% | 2.69x | 3686 | STRONG 82/100 | VERY_HIGH 77/100 | Watch |
| 3 | XLM/USD ⭐ | 0.12304 | 76.59 | +0.18% | 2.61x | 9347 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
