# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T17:45:53.686278+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51636311653
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0f7e57df88ce60b92cf5355dbfc8dcaaadfcd0cf (atomic ledger/results publication)
**Ledger generation:** 5296 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 788.87 | 117.878 | 94.043 | +10.84% | +1.77% | 8.89x | 11.9 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1318 | 97.672 | 83.429 | +4.60% | -0.15% | 4.00x | 7.6 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04819 | 91.227 | 75.186 | +5.68% | +0.21% | 2.64x | 2.1 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 49688.5 | 90.481 | 94.335 | +5.71% | +0.12% | 0.56x | 1.3 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81141 | 86.157 | 88.085 | +4.80% | +0.08% | 0.77x | 1.0 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | MON/USD | 0.00888 | 81.396 | 72.434 | +6.22% | +0.23% | 1.78x | 11.3 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | LIGHTER/USD | 2.472 | 78.774 | 76.298 | +7.15% | +0.53% | 0.98x | 8.1 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003036 | 78.126 | 87.564 | +8.74% | -0.62% | 0.37x | 9.9 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1576.83 | 77.079 | 78.973 | +3.43% | -0.02% | 0.82x | 0.1 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 10 | VVV/USD | 33.442 | 76.031 | 73.624 | +3.22% | -0.22% | 1.35x | 7.8 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SOL/USD | 61.14 | 73.637 | 77.610 | +3.35% | +0.03% | 0.59x | 1.6 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0506701 | 67.660 | 66.884 | +1.87% | +0.15% | 1.00x | 2.5 | 2026-12-24T17:45:44.809809+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 94.335 | 49688.5 | +0.12% | 0.56x |
| 2 | ZEC/USD | 94.043 | 788.87 | +1.77% | 8.89x |
| 3 | XRP/USD | 88.085 | 0.81141 | +0.08% | 0.77x |
| 4 | PUMP/USD | 87.564 | 0.003036 | -0.62% | 0.37x |
| 5 | ENA/USD | 83.429 | 0.1318 | -0.15% | 4.00x |
| 6 | ETH/USD | 78.973 | 1576.83 | -0.02% | 0.82x |
| 7 | SOL/USD | 77.610 | 61.14 | +0.03% | 0.59x |
| 8 | LIGHTER/USD | 76.298 | 2.472 | +0.53% | 0.98x |
| 9 | HBAR/USD | 75.186 | 0.04819 | +0.21% | 2.64x |
| 10 | VVV/USD | 73.624 | 33.442 | -0.22% | 1.35x |
| 11 | MON/USD | 72.434 | 0.00888 | +0.23% | 1.78x |
| 12 | XDG/USD | 66.884 | 0.0506701 | +0.15% | 1.00x |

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

- Persisted scans: 5296; predictions: 51294; observations: 3198300.
- Matured sampled outcomes across 1/6/24/48h: 151874; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1120 (sampled only; not a success-rate estimate).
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

**Writer:** 51636311653 · **Generation:** 5296 · **Legacy run:** 51636311653
**Main quote time:** 2026-12-24T17:45:53.686278+00:00 · **Legacy report time:** 2026-12-24T17:46:23.519700+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 788.87 | 117.88 | +1.77% | 8.89x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD | 0.1318 | 97.67 | -0.15% | 4.00x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.04819 | 91.23 | +0.21% | 2.64x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | XBT/USD | 49688.5 | 90.48 | +0.12% | 0.56x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.81141 | 86.16 | +0.08% | 0.77x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | MON/USD | 0.00888 | 81.40 | +0.23% | 1.78x | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 7 | LIGHTER/USD | 2.472 | 78.77 | +0.53% | 0.98x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 8 | PUMP/USD | 0.003036 | 78.13 | -0.62% | 0.37x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1576.83 | 77.08 | -0.02% | 0.82x | WEAK 44/100 | HIGH 68/100 | Watch |
| 10 | VVV/USD | 33.442 | 76.03 | -0.22% | 1.35x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | SOL/USD | 61.14 | 73.64 | +0.03% | 0.59x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0506701 | 67.66 | +0.15% | 1.00x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 788.71 | 98.30 | +1.77% | 8.89x | 45101 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HBAR/USD ⭐ | 0.04824 | 87.77 | +0.21% | 2.64x | 4289 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | AAVE/USD | 95.58 | 87.35 | +0.53% | 9.62x | 3409 | STRONG 99/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
