# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T01:35:11.950493+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48690565087
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9a317397d2c1a49c75305b433a16db5b6a5ec50 (atomic ledger/results publication)
**Ledger generation:** 3742 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09894 | 72.564 | 65.684 | +2.46% | +1.02% | 1.18x | 13.1 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 2 | SOL/USD | 58.37 | 53.746 | 59.216 | +0.72% | -0.29% | 0.60x | 1.7 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ETH/USD | 1455.12 | 52.312 | 58.291 | +0.48% | -0.32% | 0.56x | 0.1 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | LTC/USD | 36.31 | 51.880 | 57.684 | +0.78% | -0.06% | 0.45x | 5.5 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | XBT/USD | 47167.3 | 51.753 | 59.271 | +0.62% | -0.36% | 0.43x | 0.1 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | STRK/USD | 0.04386 | 51.497 | 59.596 | +4.08% | -0.97% | 0.68x | 20.6 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.11768 | 50.865 | 48.928 | +0.33% | -0.19% | 1.29x | 5.7 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 35/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.6362 | 48.876 | 57.808 | +0.67% | -0.37% | 0.29x | 3.8 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.5773 | 47.287 | 56.613 | +1.25% | -0.05% | 0.09x | 3.5 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LINK/USD | 7.2564 | 46.791 | 55.373 | +1.16% | +0.09% | 0.10x | 3.0 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0473528 | 46.639 | 48.440 | +0.98% | -0.10% | 0.87x | 3.4 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XMR/USD | 347.69 | 44.252 | 48.265 | +1.23% | -0.36% | 0.78x | 19.8 | 2026-12-11T01:35:05.527952+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 65.684 | 0.09894 | +1.02% | 1.18x |
| 2 | STRK/USD | 59.596 | 0.04386 | -0.97% | 0.68x |
| 3 | XBT/USD | 59.271 | 47167.3 | -0.36% | 0.43x |
| 4 | SOL/USD | 59.216 | 58.37 | -0.29% | 0.60x |
| 5 | ETH/USD | 58.291 | 1455.12 | -0.32% | 0.56x |
| 6 | NEAR/USD | 57.808 | 2.6362 | -0.37% | 0.29x |
| 7 | LTC/USD | 57.684 | 36.31 | -0.06% | 0.45x |
| 8 | SUI/USD | 56.613 | 0.5773 | -0.05% | 0.09x |
| 9 | LINK/USD | 55.373 | 7.2564 | +0.09% | 0.10x |
| 10 | XLM/USD | 48.928 | 0.11768 | -0.19% | 1.29x |
| 11 | XDG/USD | 48.440 | 0.0473528 | -0.10% | 0.87x |
| 12 | XMR/USD | 48.265 | 347.69 | -0.36% | 0.78x |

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

- Persisted scans: 3742; predictions: 35166; observations: 2265601.
- Matured sampled outcomes across 1/6/24/48h: 100029; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 656 (sampled only; not a success-rate estimate).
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

**Writer:** 48690565087 · **Generation:** 3742 · **Legacy run:** 48690565087
**Main quote time:** 2026-12-11T01:35:11.950493+00:00 · **Legacy report time:** 2026-12-11T01:36:01.648503+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09894 | 72.56 | +1.02% | 1.18x | STRONG 76/100 | HIGH 68/100 | Watch |
| 2 | SOL/USD | 58.37 | 53.75 | -0.29% | 0.60x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | ETH/USD | 1455.12 | 52.31 | -0.32% | 0.56x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | LTC/USD | 36.31 | 51.88 | -0.06% | 0.45x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | XBT/USD | 47167.3 | 51.75 | -0.36% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | STRK/USD | 0.04386 | 51.50 | -0.97% | 0.68x | WEAK 21/100 | EXTREME 88/100 | Do nothing |
| 7 | XLM/USD | 0.11768 | 50.87 | -0.19% | 1.29x | WEAK 35/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 2.6362 | 48.88 | -0.37% | 0.29x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SUI/USD | 0.5773 | 47.29 | -0.05% | 0.09x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LINK/USD | 7.2564 | 46.79 | +0.09% | 0.10x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0473528 | 46.64 | -0.10% | 0.87x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 12 | XMR/USD | 347.69 | 44.25 | -0.36% | 0.78x | WEAK 22/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09915 | 72.96 | +1.02% | 1.18x | 13799 | STRONG 76/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
