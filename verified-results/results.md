# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T04:53:17.140522+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47751943799
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4e3f21427bd136a7b7c7ea08abf32fcb19678f72 (atomic ledger/results publication)
**Ledger generation:** 3343 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1477.22 | 94.794 | 77.355 | +3.25% | +0.49% | 5.06x | 0.8 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47429.1 | 86.322 | 70.734 | +2.25% | +0.13% | 2.49x | 0.0 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5942 | 80.766 | 62.387 | +1.30% | +0.68% | 2.65x | 3.4 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0496932 | 77.868 | 62.141 | +1.42% | +0.15% | 2.78x | 5.6 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.64614 | 76.956 | 60.589 | +1.34% | +0.27% | 2.80x | 7.6 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ADA/USD | 0.130077 | 75.571 | 57.947 | +0.92% | +0.52% | 4.73x | 7.0 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | NIGHT/USD | 0.04627 | 72.611 | 57.611 | +1.96% | +0.00% | 3.46x | 2.2 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 35.43 | 67.743 | 67.317 | +2.16% | +0.94% | 0.57x | 5.6 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 62.86 | 67.154 | 57.663 | +0.72% | +1.65% | 1.12x | 4.8 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78101 | 65.462 | 65.684 | +1.54% | +0.22% | 0.87x | 0.1 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.559e-06 | 65.269 | 63.570 | +1.42% | +0.71% | 0.82x | 2.8 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BNB/USD | 461.78 | 62.534 | 46.612 | +0.80% | +0.18% | 12.09x | 2.4 | 2026-12-07T04:53:08.972953+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 77.355 | 1477.22 | +0.49% | 5.06x |
| 2 | XBT/USD | 70.734 | 47429.1 | +0.13% | 2.49x |
| 3 | LTC/USD | 67.317 | 35.43 | +0.94% | 0.57x |
| 4 | XRP/USD | 65.684 | 0.78101 | +0.22% | 0.87x |
| 5 | PEPE/USD | 63.570 | 3.559e-06 | +0.71% | 0.82x |
| 6 | SUI/USD | 62.387 | 0.5942 | +0.68% | 2.65x |
| 7 | XDG/USD | 62.141 | 0.0496932 | +0.15% | 2.78x |
| 8 | LINK/USD | 60.589 | 7.64614 | +0.27% | 2.80x |
| 9 | ADA/USD | 57.947 | 0.130077 | +0.52% | 4.73x |
| 10 | HYPE/USD | 57.663 | 62.86 | +1.65% | 1.12x |
| 11 | NIGHT/USD | 57.611 | 0.04627 | +0.00% | 3.46x |
| 12 | BNB/USD | 46.612 | 461.78 | +0.18% | 12.09x |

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

- Persisted scans: 3343; predictions: 31040; observations: 2027608.
- Matured sampled outcomes across 1/6/24/48h: 87702; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47751943799 · **Generation:** 3343 · **Legacy run:** 47751943799
**Main quote time:** 2026-12-07T04:53:17.140522+00:00 · **Legacy report time:** 2026-12-07T04:53:58.389280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1477.22 | 94.79 | +0.49% | 5.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47429.1 | 86.32 | +0.13% | 2.49x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5942 | 80.77 | +0.68% | 2.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0496932 | 77.87 | +0.15% | 2.78x | STRONG 94/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD ⭐ | 7.64614 | 76.96 | +0.27% | 2.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD | 0.130077 | 75.57 | +0.52% | 4.73x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | NIGHT/USD | 0.04627 | 72.61 | +0.00% | 3.46x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 35.43 | 67.74 | +0.94% | 0.57x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 62.86 | 67.15 | +1.65% | 1.12x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.78101 | 65.46 | +0.22% | 0.87x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 3.559e-06 | 65.27 | +0.71% | 0.82x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 12 | BNB/USD | 461.78 | 62.53 | +0.18% | 12.09x | STRONG 76/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1478.43 | 100.00 | +0.49% | 5.06x | 55164 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47455.6 | 86.00 | +0.13% | 2.49x | 189631 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5942 | 72.81 | +0.68% | 2.65x | 11083 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.65211 | 67.82 | +0.27% | 2.80x | 13164 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0497272 | 65.90 | +0.15% | 2.78x | 15181 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD, SUI/USD, XDG/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
