# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T07:33:03.326506+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51535545469
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e061a408431dee28f06ae916f5d5992fc321d586 (atomic ledger/results publication)
**Ledger generation:** 5250 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03803 | 93.447 | 71.224 | +4.36% | +1.44% | 5.89x | 2.6 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 69.36 | 82.711 | 66.917 | +1.81% | +0.16% | 4.47x | 1.4 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 33.208 | 82.332 | 63.754 | +2.49% | +0.72% | 5.56x | 9.3 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0500219 | 75.698 | 58.926 | +0.57% | +0.35% | 5.88x | 0.1 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 726.72 | 71.624 | 67.471 | +2.11% | +0.39% | 1.22x | 4.5 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78708 | 66.572 | 66.518 | +1.65% | +0.19% | 0.91x | 0.1 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 42.43 | 65.020 | 48.721 | +0.38% | +0.26% | 6.56x | 2.4 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1547.02 | 61.700 | 65.285 | +1.47% | +0.46% | 0.41x | 0.1 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 47721.6 | 59.805 | 65.667 | +1.53% | +0.15% | 0.34x | 0.0 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 59.65 | 57.773 | 59.959 | +0.83% | +0.27% | 0.65x | 1.7 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 170.8364 | 55.725 | 58.923 | +1.23% | +0.17% | 0.59x | 9.3 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.08178 | 55.666 | 58.432 | +3.52% | +0.20% | 0.63x | 3.7 | 2026-12-24T07:32:54.969150+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 71.224 | 0.03803 | +1.44% | 5.89x |
| 2 | ZEC/USD | 67.471 | 726.72 | +0.39% | 1.22x |
| 3 | HYPE/USD | 66.917 | 69.36 | +0.16% | 4.47x |
| 4 | XRP/USD | 66.518 | 0.78708 | +0.19% | 0.91x |
| 5 | XBT/USD | 65.667 | 47721.6 | +0.15% | 0.34x |
| 6 | ETH/USD | 65.285 | 1547.02 | +0.46% | 0.41x |
| 7 | VVV/USD | 63.754 | 33.208 | +0.72% | 5.56x |
| 8 | SOL/USD | 59.959 | 59.65 | +0.27% | 0.65x |
| 9 | XDG/USD | 58.926 | 0.0500219 | +0.35% | 5.88x |
| 10 | TAO/USD | 58.923 | 170.8364 | +0.17% | 0.59x |
| 11 | CC/USD | 58.432 | 0.08178 | +0.20% | 0.63x |
| 12 | LTC/USD | 48.721 | 42.43 | +0.26% | 6.56x |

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

- Persisted scans: 5250; predictions: 50742; observations: 3170563.
- Matured sampled outcomes across 1/6/24/48h: 149810; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51535545469 · **Generation:** 5250 · **Legacy run:** 51535545469
**Main quote time:** 2026-12-24T07:33:03.326506+00:00 · **Legacy report time:** 2026-12-24T07:34:04.127365+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03803 | 93.45 | +1.44% | 5.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.36 | 82.71 | +0.16% | 4.47x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 33.208 | 82.33 | +0.72% | 5.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0500219 | 75.70 | +0.35% | 5.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 726.72 | 71.62 | +0.39% | 1.22x | STRONG 81/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.78708 | 66.57 | +0.19% | 0.91x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 42.43 | 65.02 | +0.26% | 6.56x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1547.02 | 61.70 | +0.46% | 0.41x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 47721.6 | 59.80 | +0.15% | 0.34x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 59.65 | 57.77 | +0.27% | 0.65x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 170.8364 | 55.72 | +0.17% | 0.59x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.08178 | 55.67 | +0.20% | 0.63x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03795 | 89.52 | +1.44% | 5.89x | 14676 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 69.31 | 78.38 | +0.16% | 4.47x | 11615 | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 33.219 | 75.06 | +0.72% | 5.56x | 8741 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 726.73 | 72.46 | +0.39% | 1.22x | 36938 | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | MON/USD | 0.00864 | 72.31 | +0.47% | 2.11x | 5323 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0500394 | 67.78 | +0.35% | 5.88x | 9993 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | INJ/USD | 5.116 | 66.06 | +0.65% | 2.55x | 2378 | STRONG 88/100 | HIGH 60/100 | Watch |
| 8 | ONDO/USD | 0.16584 | 64.41 | +0.39% | 1.94x | 8500 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, HYPE/USD, VVV/USD, XDG/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
