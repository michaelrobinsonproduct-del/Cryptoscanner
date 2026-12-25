# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T22:25:02.238418+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51856300108
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a1da3db8602826db5366ce05fd88c3d48b1da08f (atomic ledger/results publication)
**Ledger generation:** 5416 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.13103 | 95.059 | 74.567 | +10.50% | +1.10% | 10.53x | 12.2 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | STRONG 98/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 413.44 | 92.106 | 95.763 | +7.62% | +0.38% | 0.45x | 8.5 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70863 | 79.034 | 79.135 | +7.66% | +0.20% | 0.89x | 18.5 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XBT/USD | 50113 | 74.434 | 68.226 | +1.89% | +0.20% | 1.52x | 0.0 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | CAP/USD | 0.106112 | 74.226 | 81.612 | +10.71% | +0.10% | 0.21x | 2.7 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 61.71 | 72.983 | 60.138 | +0.85% | +0.39% | 2.09x | 1.6 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | CC/USD | 0.08677 | 71.758 | 74.500 | +5.18% | +0.05% | 0.70x | 1.2 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03783 | 69.047 | 66.354 | +4.19% | +0.37% | 1.08x | 2.6 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1598.02 | 67.718 | 70.620 | +2.41% | +0.23% | 0.60x | 2.5 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 822.94 | 62.156 | 64.996 | +1.83% | -0.08% | 0.76x | 5.6 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.82133 | 58.961 | 63.614 | +1.34% | +0.20% | 0.44x | 1.6 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0505101 | 58.339 | 58.743 | +0.67% | +0.13% | 0.89x | 1.9 | 2026-12-25T22:24:54.186364+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.763 | 413.44 | +0.38% | 0.45x |
| 2 | CAP/USD | 81.612 | 0.106112 | +0.10% | 0.21x |
| 3 | DGAI/USD | 79.135 | 0.70863 | +0.20% | 0.89x |
| 4 | USELESS/USD | 74.567 | 0.13103 | +1.10% | 10.53x |
| 5 | CC/USD | 74.500 | 0.08677 | +0.05% | 0.70x |
| 6 | ETH/USD | 70.620 | 1598.02 | +0.23% | 0.60x |
| 7 | XBT/USD | 68.226 | 50113 | +0.20% | 1.52x |
| 8 | NIGHT/USD | 66.354 | 0.03783 | +0.37% | 1.08x |
| 9 | ZEC/USD | 64.996 | 822.94 | -0.08% | 0.76x |
| 10 | XRP/USD | 63.614 | 0.82133 | +0.20% | 0.44x |
| 11 | SOL/USD | 60.138 | 61.71 | +0.39% | 2.09x |
| 12 | XDG/USD | 58.743 | 0.0505101 | +0.13% | 0.89x |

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

- Persisted scans: 5416; predictions: 52663; observations: 3270658.
- Matured sampled outcomes across 1/6/24/48h: 157262; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51856300108 · **Generation:** 5416 · **Legacy run:** 51856300108
**Main quote time:** 2026-12-25T22:25:02.238418+00:00 · **Legacy report time:** 2026-12-25T22:25:33.913528+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.13103 | 95.06 | +1.10% | 10.53x | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 2 | XMR/USD | 413.44 | 92.11 | +0.38% | 0.45x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | DGAI/USD | 0.70863 | 79.03 | +0.20% | 0.89x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 4 | XBT/USD | 50113 | 74.43 | +0.20% | 1.52x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | CAP/USD | 0.106112 | 74.23 | +0.10% | 0.21x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 61.71 | 72.98 | +0.39% | 2.09x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | CC/USD | 0.08677 | 71.76 | +0.05% | 0.70x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.03783 | 69.05 | +0.37% | 1.08x | STRONG 70/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1598.02 | 67.72 | +0.23% | 0.60x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 822.94 | 62.16 | -0.08% | 0.76x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.82133 | 58.96 | +0.20% | 0.44x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0505101 | 58.34 | +0.13% | 0.89x | MODERATE 49/100 | HIGH 62/100 | Watch |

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
