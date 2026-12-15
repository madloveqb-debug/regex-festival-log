import re

LOG_TEXT = """====================================================================
[2026 전주대학교 대동제 & 밤샘 해커톤 통합 운영 데이터 로그]
작성자: 총학생회 IT기획국 / 보안관제팀
====================================================================

1. 해커톤 참가자 및 팀 등록 현황
- 팀명: 새벽코딩단 | 팀장: 김민준 [202410512 / 인공지능학과]
  연락처: 010-2345-6789 | 이메일: minjun.kim@jj.ac.kr
  GitHub: https://github.com/dawn-coders/campus-mate
  발급 쿠폰: FEST-2026-DC01 (야식 부스 5,000원권)

- 팀명: 버그헌터즈 | 팀장: 이서연 [202521088 / 컴퓨터공학과]
  연락처: 010.8765.4321 | 이메일: seoyeon_ai@gmail.com
  GitHub: https://github.com/bug-hunters-kr/smart-timetable
  발급 쿠폰: FEST-2026-BH99 (야식 부스 5,000원권)

- 팀명: 학점수호대 | 팀장: 박지훈 [202230415 / 전자전기공학부]
  연락처: 010 5544 3322 | 이메일: jihoon99@naver.com
  GitHub: http://github.com/gpa-guardian/lecture-summary.git
  발급 쿠폰: FEST-2026-GP77

- 팀명: 외부참관팀 | 대표: 최유라 [999900000 / 전북대학교]
  연락처: 063-3290-1114 | 이메일: yujin.choi@yonsei.ac.kr
  GitHub: https://gitlab.com/yujin-dev/demo-project
  비고: 학번 형식 예외(외부인), 일반 전화번호 및 GitLab 주소 사용 (필터링 대상)

- 팀명: 미완성신청 | 팀장: 정현우 [20261122 / 데이터공학과]
  연락처: 010-123-4567 | 이메일: hyunwoo@.ac.kr
  발급 쿠폰: FEST-2025-OLD9 (작년 만료 쿠폰 - 사용 불가)

2. 대동제 푸드트럭 및 주점 일일 정산 메모
- 오후 6시 기준 전체 방문객은 약 1,420명이며 평균 대기시간은 25분입니다.
- 타코야끼 푸드트럭 매출: 1,350,000원 (카드 1,100,000원 / 현금 250,000원)
- 불초밥 & 닭꼬치 부스 매출: 2,180,500원 (인기 메뉴 1위, 재료 300인분 소진)
- 수제 추로스 & 에이드 매출: 840,000원 (할인 쿠폰 12건 적용)
- 공과대학 학생회 주점 매출: 1,920,000원 (안주 185개 판매)
※ 정산 문의: 축제운영본부 (010-9988-7766 / festival_admin@korea.ac.kr)

3. 공지사항 및 해시태그
밤샘 코딩하는 학우 여러분 화이팅! 인증샷 업로드 시 필수 태그를 달아주세요.
#2026대동제 #한국대_해커톤 #밤샘코딩 #컴공인의밤 #A+기원
====================================================================
"""


def extract_emails(text: str) -> list[str]:
    # 로컬파트@도메인.최상위도메인(2자 이상) 형식만 매칭하여 hyunwoo@.ac.kr 제외
    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b"
    return re.findall(pattern, text)


def extract_mobile_numbers(text: str) -> list[str]:
    # 010으로 시작하고 중간 4자리, 끝 4자리 (구분자: -, ., 공백)
    pattern = r"\b010[-.\s]\d{4}[-.\s]\d{4}\b"
    return re.findall(pattern, text)


def extract_students(text: str) -> list[tuple[str, str]]:
    # [202로 시작하는 9자리 학번 / 학과명]
    pattern = r"\[(202\d{6})\s*/\s*([^\]]+)\]"
    return re.findall(pattern, text)


def extract_github_repos(text: str) -> list[str]:
    # gitlab.com을 제외한 github.com 저장소 URL
    pattern = r"https?://(?:www\.)?github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?"
    return re.findall(pattern, text)


def extract_valid_coupons(text: str) -> list[str]:
    # 2026년 발급 유효 쿠폰 코드 (FEST-2026-XXXX)
    pattern = r"\bFEST-2026-[A-Za-z0-9]{4}\b"
    return re.findall(pattern, text)


def extract_booth_sales_total(text: str) -> tuple[list[int], int]:
    # '매출:' 뒤에 오는 금액만 추출 (카드/현금 세부 내역 및 쿠폰 금액 제외)
    pattern = r"매출:\s*([\d,]+)원"
    raw_amounts = re.findall(pattern, text)
    amounts = [int(amt.replace(",", "")) for amt in raw_amounts]
    return amounts, sum(amounts)


def main() -> None:
    emails = extract_emails(LOG_TEXT)
    phones = extract_mobile_numbers(LOG_TEXT)
    students = extract_students(LOG_TEXT)
    github_repos = extract_github_repos(LOG_TEXT)
    coupons = extract_valid_coupons(LOG_TEXT)
    sales_list, total_sales = extract_booth_sales_total(LOG_TEXT)

    print("1. 유효한 이메일:", emails)
    print("2. 휴대폰 번호:", phones)
    print("3. 본교 재학생 (학번, 학과):", students)
    print("4-1. GitHub 저장소 URL:", github_repos)
    print("4-2. 2026 유효 쿠폰:", coupons)
    print("5. 부스별 매출액:", sales_list)
    print(f"5. 전체 매출 합계: {total_sales:,}원")


if __name__ == "__main__":
    main()