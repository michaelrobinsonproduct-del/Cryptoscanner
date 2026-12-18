# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T06:57:53.246401+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50243090444
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ffb2f8c97e11bf40623f7fefb9c545f5f34d40d1 (atomic ledger/results publication)
**Ledger generation:** 4565 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00849 | 93.229 | 83.360 | +6.52% | +1.44% | 1.27x | 23.6 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.77 | 86.958 | 68.325 | +2.02% | +0.73% | 16.41x | 1.6 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.269 | 68.646 | 65.102 | +1.76% | +0.30% | 1.20x | 4.4 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 4 | LINK/USD | 7.59121 | 61.909 | 67.689 | +1.91% | +0.00% | 0.42x | 1.3 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10276 | 56.975 | 55.909 | +0.69% | -0.01% | 1.11x | 7.8 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TAO/USD | 159.8396 | 52.558 | 56.073 | +0.46% | +0.03% | 0.63x | 4.3 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03534 | 51.274 | 52.042 | +0.97% | +0.40% | 0.72x | 2.8 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2265 | 47.422 | 56.155 | +2.35% | -0.26% | 0.26x | 8.8 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0458425 | 47.402 | 54.934 | +0.48% | +0.28% | 0.11x | 2.2 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CC/USD | 0.07398 | 46.318 | 46.416 | +1.08% | +0.19% | 0.90x | 1.4 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ADA/USD | 0.127281 | 43.783 | 50.142 | +0.25% | +0.23% | 0.25x | 5.3 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AUD/USD | 0.64745 | 41.983 | 42.394 | +0.44% | +0.00% | 0.96x | 0.9 | 2026-12-18T06:57:44.643855+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.360 | 0.00849 | +1.44% | 1.27x |
| 2 | HYPE/USD | 68.325 | 63.77 | +0.73% | 16.41x |
| 3 | LINK/USD | 67.689 | 7.59121 | +0.00% | 0.42x |
| 4 | NEAR/USD | 65.102 | 2.269 | +0.30% | 1.20x |
| 5 | WLD/USD | 56.155 | 0.2265 | -0.26% | 0.26x |
| 6 | TAO/USD | 56.073 | 159.8396 | +0.03% | 0.63x |
| 7 | ALGO/USD | 55.909 | 0.10276 | -0.01% | 1.11x |
| 8 | XDG/USD | 54.934 | 0.0458425 | +0.28% | 0.11x |
| 9 | NIGHT/USD | 52.042 | 0.03534 | +0.40% | 0.72x |
| 10 | ADA/USD | 50.142 | 0.127281 | +0.23% | 0.25x |
| 11 | CC/USD | 46.416 | 0.07398 | +0.19% | 0.90x |
| 12 | AUD/USD | 42.394 | 0.64745 | +0.00% | 0.96x |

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

- Persisted scans: 4565; predictions: 44649; observations: 2758934.
- Matured sampled outcomes across 1/6/24/48h: 133354; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50243090444 · **Generation:** 4565 · **Legacy run:** 50243090444
**Main quote time:** 2026-12-18T06:57:53.246401+00:00 · **Legacy report time:** 2026-12-18T06:58:23.064075+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00849 | 93.23 | +1.44% | 1.27x | STRONG 82/100 | HIGH 67/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.77 | 86.96 | +0.73% | 16.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.269 | 68.65 | +0.30% | 1.20x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD | 7.59121 | 61.91 | +0.00% | 0.42x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.10276 | 56.97 | -0.01% | 1.11x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | TAO/USD | 159.8396 | 52.56 | +0.03% | 0.63x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | NIGHT/USD | 0.03534 | 51.27 | +0.40% | 0.72x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.2265 | 47.42 | -0.26% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.0458425 | 47.40 | +0.28% | 0.11x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | CC/USD | 0.07398 | 46.32 | +0.19% | 0.90x | WEAK 43/100 | HIGH 62/100 | Watch |
| 11 | ADA/USD | 0.127281 | 43.78 | +0.23% | 0.25x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | AUD/USD | 0.64745 | 41.98 | +0.00% | 0.96x | WEAK 41/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00852 | 87.53 | +1.44% | 1.27x | 9826 | STRONG 84/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.77 | 83.23 | +0.73% | 16.41x | 16667 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.269 | 64.23 | +0.30% | 1.20x | 12658 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** MON/USD, HYPE/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
