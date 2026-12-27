# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T08:50:08.951026+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52083157753
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cfd348d2c2882f98e1b0cf4f7e2a4f29704ae24 (atomic ledger/results publication)
**Ledger generation:** 5556 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1599.68 | 80.788 | 64.063 | +1.37% | +0.34% | 9.12x | 1.0 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.80868 | 74.439 | 58.156 | +0.57% | +0.26% | 3.02x | 1.7 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 4.6865 | 74.186 | 57.387 | +3.14% | +0.36% | 3.22x | 9.2 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 814.12 | 68.080 | 62.102 | +1.30% | +0.40% | 1.40x | 4.1 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 49781.3 | 67.686 | 61.851 | +0.98% | +0.31% | 1.43x | 0.0 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | STRK/USD | 0.06384 | 56.248 | 62.415 | +4.64% | -0.41% | 0.59x | 17.2 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | SOL/USD | 60.5 | 53.029 | 60.949 | +0.97% | +0.20% | 0.11x | 1.7 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03905 | 51.486 | 51.418 | +1.85% | +0.05% | 0.98x | 2.6 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XLM/USD | 0.11629 | 49.019 | 44.547 | +0.69% | +0.10% | 1.40x | 2.0 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 10 | BLESS/USD | 0.011054 | 47.369 | 53.685 | +10.60% | -0.49% | 0.61x | 44.5 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | WEAK 14/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.87959 | 44.034 | 40.679 | +0.81% | +0.29% | 1.19x | 3.7 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CAP/USD | 0.108934 | 41.446 | 38.452 | +0.66% | +0.24% | 1.18x | 0.1 | 2026-12-27T08:50:02.994393+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 64.063 | 1599.68 | +0.34% | 9.12x |
| 2 | STRK/USD | 62.415 | 0.06384 | -0.41% | 0.59x |
| 3 | ZEC/USD | 62.102 | 814.12 | +0.40% | 1.40x |
| 4 | XBT/USD | 61.851 | 49781.3 | +0.31% | 1.43x |
| 5 | SOL/USD | 60.949 | 60.5 | +0.20% | 0.11x |
| 6 | XRP/USD | 58.156 | 0.80868 | +0.26% | 3.02x |
| 7 | UNI/USD | 57.387 | 4.6865 | +0.36% | 3.22x |
| 8 | BLESS/USD | 53.685 | 0.011054 | -0.49% | 0.61x |
| 9 | NIGHT/USD | 51.418 | 0.03905 | +0.05% | 0.98x |
| 10 | XLM/USD | 44.547 | 0.11629 | +0.10% | 1.40x |
| 11 | LINK/USD | 40.679 | 7.87959 | +0.29% | 1.19x |
| 12 | CAP/USD | 38.452 | 0.108934 | +0.24% | 1.18x |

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

- Persisted scans: 5556; predictions: 53548; observations: 3355119.
- Matured sampled outcomes across 1/6/24/48h: 162328; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52083157753 · **Generation:** 5556 · **Legacy run:** 52083157753
**Main quote time:** 2026-12-27T08:50:08.951026+00:00 · **Legacy report time:** 2026-12-27T08:50:35.203038+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1599.68 | 80.79 | +0.34% | 9.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.80868 | 74.44 | +0.26% | 3.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.6865 | 74.19 | +0.36% | 3.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 814.12 | 68.08 | +0.40% | 1.40x | STRONG 89/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 49781.3 | 67.69 | +0.31% | 1.43x | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | STRK/USD | 0.06384 | 56.25 | -0.41% | 0.59x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | SOL/USD | 60.5 | 53.03 | +0.20% | 0.11x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03905 | 51.49 | +0.05% | 0.98x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 9 | XLM/USD ⭐ | 0.11629 | 49.02 | +0.10% | 1.40x | STRONG 70/100 | HIGH 55/100 | Watch |
| 10 | BLESS/USD | 0.011054 | 47.37 | -0.49% | 0.61x | WEAK 14/100 | EXTREME 100/100 | Do nothing |
| 11 | LINK/USD ⭐ | 7.87959 | 44.03 | +0.29% | 1.19x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 12 | CAP/USD ⭐ | 0.108934 | 41.45 | +0.24% | 1.18x | MODERATE 66/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.686 | 75.08 | +0.36% | 3.22x | 3994 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1598.86 | 70.80 | +0.34% | 9.12x | 28552 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 49761.2 | 65.87 | +0.31% | 1.43x | 110112 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD ⭐ | 814.12 | 64.30 | +0.40% | 1.40x | 14532 | STRONG 87/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.80827 | 63.34 | +0.26% | 3.02x | 14246 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | XLM/USD ⭐ | 0.11629 | 51.67 | +0.10% | 1.40x | 5100 | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | LINK/USD ⭐ | 7.88183 | 48.77 | +0.29% | 1.19x | 2864 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | CAP/USD ⭐ | 0.108934 | 48.52 | +0.24% | 1.18x | 4582 | MODERATE 69/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ETH/USD, XRP/USD, UNI/USD, ZEC/USD, XBT/USD, XLM/USD, LINK/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
