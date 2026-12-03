# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T00:28:57.501249+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47003019785
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 00c66007806a182f0be7a33b1c82b5befded1acd (atomic ledger/results publication)
**Ledger generation:** 2794 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 70.7 | 73.537 | 56.478 | +0.31% | +0.41% | 3.42x | 1.4 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 182.7249 | 68.904 | 50.687 | +0.60% | +0.64% | 5.46x | 6.3 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1654.33 | 64.791 | 58.782 | +0.54% | +0.33% | 1.44x | 0.1 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.1828 | 62.928 | 63.102 | +1.31% | +1.14% | 0.41x | 2.2 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.93012 | 62.735 | 57.818 | +0.41% | +0.37% | 1.31x | 0.1 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.121242 | 61.333 | 56.475 | +0.33% | +0.32% | 1.32x | 1.6 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEC/USD | 773.84 | 57.188 | 58.038 | +0.51% | +0.71% | 0.56x | 1.0 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | VVV/USD | 23.572 | 54.765 | 44.404 | +1.49% | +1.11% | 1.48x | 11.5 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6621 | 51.713 | 52.411 | +0.59% | +0.46% | 0.70x | 3.0 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 390.09 | 50.769 | 57.446 | +0.39% | +0.25% | 0.21x | 0.5 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 59120.8 | 50.651 | 58.023 | +0.43% | +0.25% | 0.14x | 0.0 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0579186 | 50.519 | 45.312 | +0.33% | +0.32% | 1.36x | 0.2 | 2026-12-03T00:28:49.612003+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 63.102 | 3.1828 | +1.14% | 0.41x |
| 2 | ETH/USD | 58.782 | 1654.33 | +0.33% | 1.44x |
| 3 | ZEC/USD | 58.038 | 773.84 | +0.71% | 0.56x |
| 4 | XBT/USD | 58.023 | 59120.8 | +0.25% | 0.14x |
| 5 | XRP/USD | 57.818 | 0.93012 | +0.37% | 1.31x |
| 6 | XMR/USD | 57.446 | 390.09 | +0.25% | 0.21x |
| 7 | SOL/USD | 56.478 | 70.7 | +0.41% | 3.42x |
| 8 | XLM/USD | 56.475 | 0.121242 | +0.32% | 1.32x |
| 9 | SUI/USD | 52.411 | 0.6621 | +0.46% | 0.70x |
| 10 | TAO/USD | 50.687 | 182.7249 | +0.64% | 5.46x |
| 11 | XDG/USD | 45.312 | 0.0579186 | +0.32% | 1.36x |
| 12 | VVV/USD | 44.404 | 23.572 | +1.11% | 1.48x |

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

- Persisted scans: 2794; predictions: 25569; observations: 1694429.
- Matured sampled outcomes across 1/6/24/48h: 71104; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 357 (sampled only; not a success-rate estimate).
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

**Writer:** 47003019785 · **Generation:** 2794 · **Legacy run:** 47003019785
**Main quote time:** 2026-12-03T00:28:57.501249+00:00 · **Legacy report time:** 2026-12-03T00:29:52.512244+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 70.7 | 73.54 | +0.41% | 3.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 182.7249 | 68.90 | +0.64% | 5.46x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1654.33 | 64.79 | +0.33% | 1.44x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 3.1828 | 62.93 | +1.14% | 0.41x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD ⭐ | 0.93012 | 62.74 | +0.37% | 1.31x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD ⭐ | 0.121242 | 61.33 | +0.32% | 1.32x | STRONG 86/100 | HIGH 55/100 | Watch |
| 7 | ZEC/USD | 773.84 | 57.19 | +0.71% | 0.56x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | VVV/USD | 23.572 | 54.76 | +1.11% | 1.48x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | SUI/USD | 0.6621 | 51.71 | +0.46% | 0.70x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 390.09 | 50.77 | +0.25% | 0.21x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 59120.8 | 50.65 | +0.25% | 0.14x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD ⭐ | 0.0579186 | 50.52 | +0.32% | 1.36x | STRONG 80/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 70.74 | 62.83 | +0.41% | 3.42x | 32882 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1654.35 | 61.16 | +0.33% | 1.44x | 39000 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.93035 | 58.69 | +0.37% | 1.31x | 20071 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD ⭐ | 0.121199 | 55.80 | +0.32% | 1.32x | 8230 | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD ⭐ | 182.7249 | 53.53 | +0.64% | 5.46x | 5312 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.057886 | 50.54 | +0.32% | 1.36x | 5580 | STRONG 80/100 | HIGH 55/100 | Watch |
| 7 | UNI/USD | 4.7757 | 47.06 | +0.72% | 1.20x | 4014 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, TAO/USD, ETH/USD, XRP/USD, XLM/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
