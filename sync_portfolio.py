#!/usr/bin/env python3
"""Sync live Toss Securities data into portfolio.md for the advisor team."""
import json
import subprocess
from datetime import datetime

PORTFOLIO_MD = "portfolio.md"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"Error: {r.stderr.strip()}")
        return None
    return json.loads(r.stdout)

def fmt_krw(n):
    return f"₩{int(n):,}"

def fmt_pct(n):
    sign = "+" if n >= 0 else ""
    return f"{sign}{n*100:.2f}%"

def main():
    print("Fetching live data from tossctl...")
    summary = run(["tossctl", "account", "summary", "--output", "json"])
    positions = run(["tossctl", "portfolio", "positions", "--output", "json"])
    allocation = run(["tossctl", "portfolio", "allocation", "--output", "json"])

    if not all([summary, positions, allocation]):
        print("Failed to fetch data. Is tossctl authenticated?")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    total = summary["total_asset_amount"]

    # Build positions table
    rows = []
    for p in positions:
        name = p["name"]
        symbol = p["symbol"]
        market = "KR" if p.get("market_type", "").startswith("KR") else "US"
        val = p.get("market_value", 0)
        weight = f"{val/total*100:.1f}%" if total else "—"
        avg = fmt_krw(p["average_price"])
        cur = fmt_krw(p["current_price"])
        pnl = p.get("unrealized_pnl", 0)
        rate = fmt_pct(p.get("profit_rate", 0))
        day = fmt_pct(p.get("daily_profit_rate", 0))
        rows.append(f"| {name} | {symbol} | {market} | {weight} | {avg} | {cur} | {fmt_krw(pnl) if pnl>=0 else '−'+fmt_krw(-pnl)} | {rate} | {day} |")

    positions_table = "\n".join(rows)

    # Allocation summary
    kr = allocation.get("kr", {})
    us = allocation.get("us", {})
    kr_val = kr.get("evaluated_amount", 0)
    us_val = us.get("evaluated_amount", 0)
    kr_pct = kr_val / (kr_val + us_val) * 100 if (kr_val + us_val) else 0
    us_pct = us_val / (kr_val + us_val) * 100 if (kr_val + us_val) else 0

    content = f"""# 현재 포트폴리오

> 마지막 업데이트: {now} (tossctl 자동 동기화)
> 본 파일은 `sync_portfolio.py`로 자동 생성됩니다.

## 계좌 요약

| 항목 | 수치 |
|------|------|
| 총 자산 | {fmt_krw(summary['total_asset_amount'])} |
| 평가 손익 | {fmt_krw(summary['evaluated_profit_amount'])} ({fmt_pct(summary['profit_rate'])}) |
| 주문 가능 KRW | {fmt_krw(summary['orderable_amount_krw'])} |
| 주문 가능 USD | ${summary['orderable_amount_usd']:,.2f} |
| KR 자산 비중 | {kr_pct:.1f}% (평가금액 {fmt_krw(kr_val)}, 수익률 {fmt_pct(kr.get('profit_rate',0))}) |
| US 자산 비중 | {us_pct:.1f}% (평가금액 {fmt_krw(us_val)}, 수익률 {fmt_pct(us.get('profit_rate',0))}) |

## 보유 종목

| 종목명 | 티커 | 시장 | 비중 | 평단 | 현재가 | 평가손익 | 수익률 | 당일등락 |
|--------|------|------|------|------|--------|---------|--------|---------|
{positions_table}

## 현금/예수금
- 주문 가능 KRW: {fmt_krw(summary['orderable_amount_krw'])}
- 주문 가능 USD: ${summary['orderable_amount_usd']:,.2f}

## 최근 매매 (지난 30일)
> tossctl 동기화 대상 아님 — 직접 입력해주세요.

| 날짜 | 종목 | 매수/매도 | 수량 | 가격 | 사유 |
|------|------|-----------|------|------|------|
| — | — | — | — | — | — |

## 노트
- 단일 종목 비중 상한: 20% (코어 ETF 제외)
- 섹터 집중도 상한: 35%
- 통화 헷지: USD 노출 30~40% 유지
"""

    with open(PORTFOLIO_MD, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✓ portfolio.md updated at {now}")
    print(f"  {len(positions)} positions | Total: {fmt_krw(total)} | P&L: {fmt_pct(summary['profit_rate'])}")

if __name__ == "__main__":
    main()
