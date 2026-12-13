# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T20:47:10.316467+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49160986472
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28b037176a5570d99c2318c49c912477470d55cc (atomic ledger/results publication)
**Ledger generation:** 4039 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.03 | 98.728 | 85.736 | +4.62% | +0.34% | 2.13x | 3.2 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | KAS/USD | 0.0244 | 86.463 | 68.792 | +9.52% | +0.53% | 2.51x | 24.7 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | DOT/USD | 0.5578 | 74.518 | 56.631 | +3.66% | +0.58% | 6.06x | 1.8 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 731.09 | 71.857 | 70.533 | +2.40% | +0.03% | 1.12x | 2.5 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 57.95 | 66.005 | 64.682 | +1.51% | -0.03% | 1.15x | 1.7 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5218 | 61.256 | 66.374 | +1.97% | +0.33% | 0.32x | 4.8 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79084 | 60.631 | 66.671 | +1.76% | +0.10% | 0.34x | 1.3 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1477.11 | 59.695 | 64.379 | +1.34% | +0.05% | 0.51x | 0.1 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.276572 | 59.249 | 44.381 | +1.40% | -0.03% | 5.75x | 1.6 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XBT/USD | 47939.1 | 58.828 | 59.936 | +0.71% | -0.05% | 0.91x | 0.0 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.123697 | 58.650 | 46.630 | +0.64% | +0.11% | 2.15x | 2.0 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0481455 | 43.418 | 46.977 | +1.23% | +0.03% | 0.63x | 0.7 | 2026-12-13T20:47:02.030406+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.736 | 62.03 | +0.34% | 2.13x |
| 2 | ZEC/USD | 70.533 | 731.09 | +0.03% | 1.12x |
| 3 | KAS/USD | 68.792 | 0.0244 | +0.53% | 2.51x |
| 4 | XRP/USD | 66.671 | 0.79084 | +0.10% | 0.34x |
| 5 | NEAR/USD | 66.374 | 2.5218 | +0.33% | 0.32x |
| 6 | SOL/USD | 64.682 | 57.95 | -0.03% | 1.15x |
| 7 | ETH/USD | 64.379 | 1477.11 | +0.05% | 0.51x |
| 8 | XBT/USD | 59.936 | 47939.1 | -0.05% | 0.91x |
| 9 | DOT/USD | 56.631 | 0.5578 | +0.58% | 6.06x |
| 10 | XDG/USD | 46.977 | 0.0481455 | +0.03% | 0.63x |
| 11 | XLM/USD | 46.630 | 0.123697 | +0.11% | 2.15x |
| 12 | TRX/USD | 44.381 | 0.276572 | -0.03% | 5.75x |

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

- Persisted scans: 4039; predictions: 38696; observations: 2443834.
- Matured sampled outcomes across 1/6/24/48h: 113995; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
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

**Writer:** 49160986472 · **Generation:** 4039 · **Legacy run:** 49160986472
**Main quote time:** 2026-12-13T20:47:10.316467+00:00 · **Legacy report time:** 2026-12-13T20:48:00.062916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.03 | 98.73 | +0.34% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | KAS/USD ⭐ | 0.0244 | 86.46 | +0.53% | 2.51x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | DOT/USD ⭐ | 0.5578 | 74.52 | +0.58% | 6.06x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | ZEC/USD | 731.09 | 71.86 | +0.03% | 1.12x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 57.95 | 66.01 | -0.03% | 1.15x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD | 2.5218 | 61.26 | +0.33% | 0.32x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | XRP/USD | 0.79084 | 60.63 | +0.10% | 0.34x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1477.11 | 59.70 | +0.05% | 0.51x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.276572 | 59.25 | -0.03% | 5.75x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 10 | XBT/USD | 47939.1 | 58.83 | -0.05% | 0.91x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | XLM/USD | 0.123697 | 58.65 | +0.11% | 2.15x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0481455 | 43.42 | +0.03% | 0.63x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.98 | 99.08 | +0.34% | 2.13x | 8051 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5567 | 82.17 | +0.58% | 6.06x | 8794 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | KAS/USD ⭐ | 0.0244 | 81.32 | +0.53% | 2.51x | 3677 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 4 | STRK/USD | 0.03872 | 76.80 | +0.57% | 2.85x | 2816 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, KAS/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
