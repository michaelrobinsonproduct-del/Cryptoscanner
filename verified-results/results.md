# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T02:21:08.959021+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49055301584
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a57c3da286cf8d9b458211cac66ef6a1b04a4532 (atomic ledger/results publication)
**Ledger generation:** 3960 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 724.56 | 80.344 | 64.327 | +1.48% | +0.20% | 4.32x | 2.1 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 3.9132 | 77.669 | 57.394 | +3.35% | +1.06% | 79.11x | 6.6 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 59.76 | 75.466 | 59.712 | +0.79% | +0.15% | 7.04x | 1.7 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 40.45 | 72.408 | 63.246 | +1.53% | +0.57% | 1.63x | 4.9 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 57.51 | 70.233 | 59.280 | +0.74% | +0.28% | 1.96x | 1.7 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.78143 | 69.860 | 58.508 | +0.55% | +0.21% | 2.03x | 0.6 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LINK/USD | 7.21442 | 69.010 | 53.047 | +1.23% | +0.19% | 10.42x | 2.5 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XMR/USD | 351.53 | 64.881 | 59.429 | +2.03% | -0.34% | 1.72x | 19.6 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.778 | 58.885 | 45.003 | +1.07% | +0.16% | 2.31x | 1.7 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ETH/USD | 1466.96 | 57.012 | 59.505 | +0.65% | +0.07% | 0.71x | 0.1 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0480267 | 55.392 | 43.750 | +0.98% | +0.10% | 2.11x | 0.7 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 47885 | 54.559 | 59.141 | +0.59% | +0.07% | 0.50x | 0.0 | 2026-12-13T02:21:02.885663+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 64.327 | 724.56 | +0.20% | 4.32x |
| 2 | LTC/USD | 63.246 | 40.45 | +0.57% | 1.63x |
| 3 | HYPE/USD | 59.712 | 59.76 | +0.15% | 7.04x |
| 4 | ETH/USD | 59.505 | 1466.96 | +0.07% | 0.71x |
| 5 | XMR/USD | 59.429 | 351.53 | -0.34% | 1.72x |
| 6 | SOL/USD | 59.280 | 57.51 | +0.28% | 1.96x |
| 7 | XBT/USD | 59.141 | 47885 | +0.07% | 0.50x |
| 8 | XRP/USD | 58.508 | 0.78143 | +0.21% | 2.03x |
| 9 | UNI/USD | 57.394 | 3.9132 | +1.06% | 79.11x |
| 10 | LINK/USD | 53.047 | 7.21442 | +0.19% | 10.42x |
| 11 | AVAX/USD | 45.003 | 5.778 | +0.16% | 2.31x |
| 12 | XDG/USD | 43.750 | 0.0480267 | +0.10% | 2.11x |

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

- Persisted scans: 3960; predictions: 37748; observations: 2396276.
- Matured sampled outcomes across 1/6/24/48h: 110106; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 888 (sampled only; not a success-rate estimate).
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

**Writer:** 49055301584 · **Generation:** 3960 · **Legacy run:** 49055301584
**Main quote time:** 2026-12-13T02:21:08.959021+00:00 · **Legacy report time:** 2026-12-13T02:22:01.468645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 724.56 | 80.34 | +0.20% | 4.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 3.9132 | 77.67 | +1.06% | 79.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 59.76 | 75.47 | +0.15% | 7.04x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD ⭐ | 40.45 | 72.41 | +0.57% | 1.63x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 57.51 | 70.23 | +0.28% | 1.96x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.78143 | 69.86 | +0.21% | 2.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | LINK/USD ⭐ | 7.21442 | 69.01 | +0.19% | 10.42x | STRONG 90/100 | HIGH 55/100 | Watch |
| 8 | XMR/USD | 351.53 | 64.88 | -0.34% | 1.72x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 9 | AVAX/USD | 5.778 | 58.89 | +0.16% | 2.31x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | ETH/USD | 1466.96 | 57.01 | +0.07% | 0.71x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0480267 | 55.39 | +0.10% | 2.11x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 47885 | 54.56 | +0.07% | 0.50x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9132 | 85.04 | +1.06% | 79.11x | 5716 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BLESS/USD | 0.013666 | 81.76 | +6.92% | 1.47x | 2692 | STRONG 71/100 | EXTREME 92/100 | Do nothing |
| 3 | ZEC/USD ⭐ | 724.25 | 69.00 | +0.20% | 4.32x | 12969 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 59.76 | 66.62 | +0.15% | 7.04x | 6532 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD ⭐ | 7.21232 | 64.70 | +0.19% | 10.42x | 4764 | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.78168 | 62.16 | +0.21% | 2.03x | 14834 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 57.48 | 61.38 | +0.28% | 1.96x | 24761 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 8 | LTC/USD ⭐ | 40.42 | 58.86 | +0.57% | 1.63x | 15116 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, UNI/USD, HYPE/USD, LTC/USD, SOL/USD, XRP/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
