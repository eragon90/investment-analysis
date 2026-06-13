# 알파+베타 통합 투자분석 시스템 (Claude Code)

정성욱(Supreme Arbiter)을 위한 11인 가상 투자팀 — 알파팀 5명(분석) + 베타팀 6명(레드팀) — 을 Claude Code에 이식한 시스템입니다.

## 설치

1. 이 폴더를 원하는 위치에 복사합니다. 예: `~/investment-analysis/`
2. 터미널에서 해당 디렉토리로 이동:
   ```bash
   cd ~/investment-analysis
   ```
3. Claude Code 실행:
   ```bash
   claude
   ```
4. 첫 실행 시 `CLAUDE.md`가 자동으로 로드됩니다. `portfolio.md`, `watchlist.md`, `playbook.md`를 본인 데이터로 채워 넣으세요.
5. MCP 서버를 사용하려면 `.mcp.json`을 본인 환경에 맞게 수정합니다(인증 토큰 등).

## 폴더 구조

```
investment-analysis/
├── CLAUDE.md             # 팀 헌법: 운영 모드, 출력 포맷, 발동 규칙
├── portfolio.md          # 현재 보유 종목 (직접 채우기)
├── watchlist.md          # 관심 종목
├── playbook.md           # 매매 규칙, 손절/익절, 포지션 한도
├── .mcp.json             # MCP 서버 연결 설정
├── .claude/
│   ├── agents/           # 11명의 서브에이전트 (각자 독립 컨텍스트)
│   │   ├── alpha-macro.md       정매크로
│   │   ├── alpha-pro.md         정프로
│   │   ├── alpha-trader.md      정트레이더
│   │   ├── alpha-quant.md       정퀀트
│   │   ├── alpha-news.md        정뉴스
│   │   ├── beta-cro.md          정상무
│   │   ├── beta-senti.md        정센티
│   │   ├── beta-bias.md         정바이어스
│   │   ├── beta-catal.md        정카탈
│   │   ├── beta-sector.md       정섹터
│   │   └── beta-command.md      정커맨드
│   └── skills/           # 슬래시 커맨드
│       ├── gamma-execute/SKILL.md     /gamma-execute
│       ├── deep-dive/SKILL.md         /deep-dive
│       ├── rapid-response/SKILL.md    /rapid-response
│       ├── crisis-protocol/SKILL.md   /crisis-protocol
│       ├── bias-audit/SKILL.md        /bias-audit
│       └── portfolio-check/SKILL.md   /portfolio-check
└── reports/              # 분석 결과 누적 (post-mortem 학습 루프)
```

## 주요 명령어

| 명령 | 용도 |
|------|------|
| `/gamma-execute [티커]` | 풀 통합 분석 (모드 자동 판단) |
| `/deep-dive [티커]` | 장기 관점 심층 분석 |
| `/rapid-response [이벤트]` | 이벤트 발생 시 빠른 대응 |
| `/crisis-protocol` | 시장 위기 시 포트폴리오 방어 |
| `/bias-audit` | 보유 종목 편향 감사 |
| `/portfolio-check` | 일일 포트폴리오 점검 |

자연어로 "프로젝트 감마 실행"이라고 입력해도 `/gamma-execute`와 동일하게 동작합니다.

## 단일 멤버 호출

특정 멤버에게만 의견을 받고 싶을 때:

```
@alpha-macro 지금 한미 금리차가 포트에 미치는 영향은?
@beta-cro 지금 3단계 필터 걸리는 보유 종목 있어?
@beta-bias 내가 최근 매수한 결정 편향 감사 좀
```

## 핵심 원칙

1. **Supreme Arbiter는 정성욱** — 시스템은 권고만, 매매 실행 멘트 금지
2. **프리모템 필수** — 알파팀 예비 결론 후 반드시 반론 단계 거침
3. **레드팀이 후행** — 베타팀이 알파팀 결론을 공격, 정바이어스는 양 팀 모두 감사
4. **소수의견 보호** — 정커맨드는 다수결 직전 한 번 더 소수 입장 청취
5. **분석 누적** — `reports/` 폴더에 날짜별로 저장, 정바이어스가 post-mortem 학습에 활용

## 점진적 도입 권장

전부 한 번에 안 쓰셔도 됩니다. 처음에는 메인 에이전트로만 돌려보고, 익숙해지면 서브에이전트를 하나씩 호출해보세요.

처음 1주: CLAUDE.md + portfolio.md만 채워서 메인 분석
다음 1주: `@beta-command`, `@beta-cro` 두 명 호출 위주
그 다음: 알파팀 5명 추가
마지막: `/gamma-execute` 풀 시스템
