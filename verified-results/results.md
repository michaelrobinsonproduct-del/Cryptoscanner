# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T05:42:23.047107+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50449574864
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 470e94ed14b9af69af6271c908ec26fa290b6a3b (atomic ledger/results publication)
**Ledger generation:** 4652 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4519 | 99.176 | 82.889 | +4.16% | +0.26% | 2.65x | 2.4 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 60.01 | 99.154 | 82.317 | +4.02% | +0.37% | 2.52x | 1.7 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 4.099e-06 | 89.036 | 74.888 | +3.54% | -0.17% | 8.22x | 2.4 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 46926.8 | 85.159 | 73.779 | +2.68% | +0.06% | 2.11x | 0.0 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 172.8845 | 83.191 | 89.148 | +5.27% | -0.24% | 0.52x | 5.5 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LINK/USD | 7.97376 | 80.850 | 66.742 | +1.77% | -0.18% | 23.08x | 1.4 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1557.13 | 80.122 | 74.624 | +2.81% | +0.11% | 1.49x | 0.1 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6104 | 79.407 | 76.829 | +3.35% | -0.03% | 1.27x | 3.3 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2616 | 78.843 | 75.204 | +11.51% | -0.87% | 1.80x | 15.3 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 10 | XLM/USD | 0.120039 | 75.634 | 66.795 | +1.69% | -0.23% | 2.00x | 0.1 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79095 | 73.664 | 73.683 | +2.71% | -0.03% | 1.01x | 0.6 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03734 | 66.998 | 75.776 | +4.07% | -0.43% | 0.34x | 2.7 | 2026-12-19T05:42:17.047221+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 89.148 | 172.8845 | -0.24% | 0.52x |
| 2 | NEAR/USD | 82.889 | 2.4519 | +0.26% | 2.65x |
| 3 | SOL/USD | 82.317 | 60.01 | +0.37% | 2.52x |
| 4 | SUI/USD | 76.829 | 0.6104 | -0.03% | 1.27x |
| 5 | NIGHT/USD | 75.776 | 0.03734 | -0.43% | 0.34x |
| 6 | WLD/USD | 75.204 | 0.2616 | -0.87% | 1.80x |
| 7 | PEPE/USD | 74.888 | 4.099e-06 | -0.17% | 8.22x |
| 8 | ETH/USD | 74.624 | 1557.13 | +0.11% | 1.49x |
| 9 | XBT/USD | 73.779 | 46926.8 | +0.06% | 2.11x |
| 10 | XRP/USD | 73.683 | 0.79095 | -0.03% | 1.01x |
| 11 | XLM/USD | 66.795 | 0.120039 | -0.23% | 2.00x |
| 12 | LINK/USD | 66.742 | 7.97376 | -0.18% | 23.08x |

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

- Persisted scans: 4652; predictions: 45688; observations: 2811243.
- Matured sampled outcomes across 1/6/24/48h: 135370; gap abstentions: 43521. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50449574864 · **Generation:** 4652 · **Legacy run:** 50449574864
**Main quote time:** 2026-12-19T05:42:23.047107+00:00 · **Legacy report time:** 2026-12-19T05:43:00.617094+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4519 | 99.18 | +0.26% | 2.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.01 | 99.15 | +0.37% | 2.52x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD | 4.099e-06 | 89.04 | -0.17% | 8.22x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD ⭐ | 46926.8 | 85.16 | +0.06% | 2.11x | STRONG 98/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 172.8845 | 83.19 | -0.24% | 0.52x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 6 | LINK/USD | 7.97376 | 80.85 | -0.18% | 23.08x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD ⭐ | 1557.13 | 80.12 | +0.11% | 1.49x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.6104 | 79.41 | -0.03% | 1.27x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 9 | WLD/USD | 0.2616 | 78.84 | -0.87% | 1.80x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 10 | XLM/USD | 0.120039 | 75.63 | -0.23% | 2.00x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.79095 | 73.66 | -0.03% | 1.01x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 12 | NIGHT/USD | 0.03734 | 67.00 | -0.43% | 0.34x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4486 | 100.00 | +0.26% | 2.65x | 15260 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60 | 100.00 | +0.37% | 2.52x | 42036 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 46920.3 | 88.61 | +0.06% | 2.11x | 176405 | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1557.14 | 87.89 | +0.11% | 1.49x | 57563 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, SOL/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
