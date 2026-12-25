# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T13:08:20.074449+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51788830606
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b8c339058373b9771ec5b23a5b1cd624fd17da2 (atomic ledger/results publication)
**Ledger generation:** 5379 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03872 | 97.922 | 84.592 | +6.64% | -0.33% | 3.96x | 2.6 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.70836 | 89.389 | 86.995 | +7.62% | +0.57% | 0.95x | 3.0 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CAP/USD | 0.100193 | 84.044 | 66.625 | +4.53% | +0.48% | 4.71x | 1.2 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1593.27 | 81.757 | 69.459 | +2.11% | -0.54% | 5.20x | 0.6 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5924 | 75.803 | 64.231 | +1.56% | -0.69% | 3.02x | 3.4 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XMR/USD | 390.11 | 75.641 | 62.123 | +1.55% | -0.30% | 3.16x | 7.4 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.82113 | 75.297 | 63.441 | +1.32% | -0.63% | 5.77x | 1.6 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 61.78 | 73.279 | 60.130 | +0.96% | -0.37% | 4.10x | 3.2 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0504653 | 70.879 | 58.424 | +0.58% | -0.51% | 2.91x | 1.2 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 49779.3 | 63.501 | 63.477 | +1.21% | -0.47% | 1.24x | 0.0 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5715 | 60.335 | 49.568 | +2.24% | -0.85% | 4.14x | 3.5 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 12 | ADA/USD | 0.131376 | 54.661 | 49.665 | +0.29% | -0.59% | 1.80x | 6.2 | 2026-12-25T13:08:12.388598+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 86.995 | 0.70836 | +0.57% | 0.95x |
| 2 | NIGHT/USD | 84.592 | 0.03872 | -0.33% | 3.96x |
| 3 | ETH/USD | 69.459 | 1593.27 | -0.54% | 5.20x |
| 4 | CAP/USD | 66.625 | 0.100193 | +0.48% | 4.71x |
| 5 | SUI/USD | 64.231 | 0.5924 | -0.69% | 3.02x |
| 6 | XBT/USD | 63.477 | 49779.3 | -0.47% | 1.24x |
| 7 | XRP/USD | 63.441 | 0.82113 | -0.63% | 5.77x |
| 8 | XMR/USD | 62.123 | 390.11 | -0.30% | 3.16x |
| 9 | SOL/USD | 60.130 | 61.78 | -0.37% | 4.10x |
| 10 | XDG/USD | 58.424 | 0.0504653 | -0.51% | 2.91x |
| 11 | ADA/USD | 49.665 | 0.131376 | -0.59% | 1.80x |
| 12 | DOT/USD | 49.568 | 0.5715 | -0.85% | 4.14x |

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

- Persisted scans: 5379; predictions: 52246; observations: 3248347.
- Matured sampled outcomes across 1/6/24/48h: 155512; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51788830606 · **Generation:** 5379 · **Legacy run:** 51788830606
**Main quote time:** 2026-12-25T13:08:20.074449+00:00 · **Legacy report time:** 2026-12-25T13:08:49.273833+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03872 | 97.92 | -0.33% | 3.96x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD | 0.70836 | 89.39 | +0.57% | 0.95x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | CAP/USD ⭐ | 0.100193 | 84.04 | +0.48% | 4.71x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | ETH/USD | 1593.27 | 81.76 | -0.54% | 5.20x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5924 | 75.80 | -0.69% | 3.02x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | XMR/USD | 390.11 | 75.64 | -0.30% | 3.16x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.82113 | 75.30 | -0.63% | 5.77x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 61.78 | 73.28 | -0.37% | 4.10x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0504653 | 70.88 | -0.51% | 2.91x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 49779.3 | 63.50 | -0.47% | 1.24x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | DOT/USD | 0.5715 | 60.33 | -0.85% | 4.14x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 12 | ADA/USD | 0.131376 | 54.66 | -0.59% | 1.80x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100174 | 85.57 | +0.48% | 4.71x | 7274 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
