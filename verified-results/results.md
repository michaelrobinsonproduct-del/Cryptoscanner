# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T23:46:36.440264+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51865531383
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c1d2330313705231fbf52a385a0311d9cb5ea90 (atomic ledger/results publication)
**Ledger generation:** 5422 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 412.88 | 98.002 | 99.879 | +7.48% | +0.19% | 0.72x | 0.2 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CC/USD | 0.08775 | 85.412 | 82.661 | +6.36% | -0.42% | 1.49x | 2.3 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70722 | 75.238 | 75.708 | +7.44% | -0.63% | 1.27x | 25.2 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.13263 | 70.460 | 65.398 | +11.85% | +1.93% | 0.54x | 31.0 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1590.95 | 66.327 | 68.669 | +1.96% | +0.17% | 0.68x | 0.1 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03786 | 63.346 | 67.056 | +4.27% | +0.40% | 0.43x | 2.6 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 49943.6 | 62.275 | 65.815 | +1.55% | +0.17% | 0.56x | 0.0 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81946 | 62.006 | 62.486 | +1.11% | +0.24% | 0.83x | 0.6 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZEC/USD | 814.98 | 60.927 | 60.837 | +0.84% | +0.34% | 0.84x | 0.1 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BNB/USD | 467.91 | 56.799 | 40.964 | +0.97% | +0.17% | 2.70x | 1.9 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SOL/USD | 61.46 | 53.562 | 56.461 | +0.44% | +0.21% | 0.60x | 3.3 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5881 | 50.763 | 55.329 | +0.82% | +0.27% | 0.41x | 3.4 | 2026-12-25T23:46:28.260464+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 99.879 | 412.88 | +0.19% | 0.72x |
| 2 | CC/USD | 82.661 | 0.08775 | -0.42% | 1.49x |
| 3 | DGAI/USD | 75.708 | 0.70722 | -0.63% | 1.27x |
| 4 | ETH/USD | 68.669 | 1590.95 | +0.17% | 0.68x |
| 5 | NIGHT/USD | 67.056 | 0.03786 | +0.40% | 0.43x |
| 6 | XBT/USD | 65.815 | 49943.6 | +0.17% | 0.56x |
| 7 | USELESS/USD | 65.398 | 0.13263 | +1.93% | 0.54x |
| 8 | XRP/USD | 62.486 | 0.81946 | +0.24% | 0.83x |
| 9 | ZEC/USD | 60.837 | 814.98 | +0.34% | 0.84x |
| 10 | SOL/USD | 56.461 | 61.46 | +0.21% | 0.60x |
| 11 | SUI/USD | 55.329 | 0.5881 | +0.27% | 0.41x |
| 12 | BNB/USD | 40.964 | 467.91 | +0.17% | 2.70x |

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

- Persisted scans: 5422; predictions: 52735; observations: 3274276.
- Matured sampled outcomes across 1/6/24/48h: 157562; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51865531383 · **Generation:** 5422 · **Legacy run:** 51865531383
**Main quote time:** 2026-12-25T23:46:36.440264+00:00 · **Legacy report time:** 2026-12-25T23:47:05.745020+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 412.88 | 98.00 | +0.19% | 0.72x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 2 | CC/USD | 0.08775 | 85.41 | -0.42% | 1.49x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD | 0.70722 | 75.24 | -0.63% | 1.27x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 4 | USELESS/USD | 0.13263 | 70.46 | +1.93% | 0.54x | MODERATE 55/100 | EXTREME 87/100 | Do nothing |
| 5 | ETH/USD | 1590.95 | 66.33 | +0.17% | 0.68x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD | 0.03786 | 63.35 | +0.40% | 0.43x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 49943.6 | 62.27 | +0.17% | 0.56x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.81946 | 62.01 | +0.24% | 0.83x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | ZEC/USD | 814.98 | 60.93 | +0.34% | 0.84x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | BNB/USD | 467.91 | 56.80 | +0.17% | 2.70x | STRONG 73/100 | HIGH 60/100 | Watch |
| 11 | SOL/USD | 61.46 | 53.56 | +0.21% | 0.60x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5881 | 50.76 | +0.27% | 0.41x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
