# =====================================================================
#  01단원 새 문제 - 파이썬 기초로 설비 센서 표 분석하기   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법
#    - csv.reader / next / list : 표 글자를 줄·칸으로 끊어 읽기
#    - 리스트 컴프리헨션 [식 for row in rows if 조건] : 한 줄로 리스트 만들기
#    - sum / len / max / min / abs : 평균·최대·최소·거리 재기
#    - 딕셔너리 .get(키, 0) + 1 : 종류별로 세기, set 으로 종류만 뽑기
#    - 빈 칸 처리(건너뛰기 / 0 으로 채우기)와 줄 수 검산
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
# =====================================================================

import csv
import io

# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만,
# 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
TEXT = """시각,라인,온도,진동,상태
08:00,P1,850.2,1.1,정상
08:10,P2,852.0,1.3,정상
08:20,P3,849.5,0.9,정상
08:30,P1,851.1,1.2,정상
08:40,P2,853.4,1.6,승온
08:50,P3,850.0,1.0,정상
09:00,P1,851.8,,정상
09:10,P2,861.0,2.8,승온
09:20,P3,849.9,1.1,정상
09:30,P1,850.6,1.2,정상
09:40,P2,854.2,1.7,승온
09:50,P3,850.3,,정상
10:00,P1,848.9,1.0,정상
10:10,P2,852.7,1.4,정상
"""
# 칸 번호: row[0]=시각, row[1]=라인, row[2]=온도, row[3]=진동(빈 칸 2개), row[4]=상태
r = csv.reader(io.StringIO(TEXT))
header = next(r)  # 첫 줄은 열 이름
rows = list(r)  # 나머지 14줄이 데이터


# ─────────────────────────────────────────────
# 문제 ① [초급] 온도 평균·최대·최소
# ─────────────────────────────────────────────
# [쓰는 함수]
#   float() -> 글자 "850.2" 를 숫자 850.2 로 바꿉니다.
#   sum() -> 리스트 숫자를 모두 더합니다.
#   max() -> 가장 큰 값을 줍니다.
#   min() -> 가장 작은 값을 줍니다.
# [문제]
#   온도(row[2])를 숫자 리스트 temps 로 모으고, 평균·최대·최소를 한 줄로 출력하세요.
#   평균은 f-문자열의 :.2f 로 소수 둘째 자리까지 보여 주세요.
#   형식: 평균 ... / 최대 ... / 최소 ...
# [예상 결과]
#   평균 851.83 / 최대 861.0 / 최소 848.9
# [해설]
#   원리) CSV 칸은 글자라서 float() 로 바꿔야 계산이 됩니다.
#   함정) float() 를 빼면 sum() 에서 TypeError 가 납니다.
#   검산) 개수는 len(temps) = 14 여야 합니다.
# [풀이 자리]
temp = []
for row in rows:
    temp.append(float(row[2]))
print(f"평균 {(sum(temp) / len(temp)):.2f} / 최대 {max(temp)} / 최소 {min(temp)}")
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ② [초급] 상태별 개수 세기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   .get(키, 0) -> 딕셔너리에 키가 있으면 그 값을, 없으면 0 을 줍니다.
#   set() -> 중복을 지우고 종류만 남깁니다.
#   sorted() -> 작은 것(가나다) 순으로 줄 세운 새 리스트를 만듭니다.
# [문제]
#   상태(row[4])가 '정상'·'승온'인 줄이 각각 몇 개인지 딕셔너리 kinds 로 세어 출력하세요.
#   이어서 같은 줄에 " | 종류: " 와 함께 set 으로 뽑은 종류를 가나다순 리스트로 출력하세요.
#   형식: {...} | 종류: [...]
# [예상 결과]
#   {'정상': 11, '승온': 3} | 종류: ['승온', '정상']
# [해설]
#   원리) kinds = {} 로 빈 종이를 펴고, 줄마다 .get(키, 0) + 1 을 적어 넣습니다.
#   함정) kinds[키] 로 바로 꺼내면 처음 보는 키에서 KeyError 가 납니다.
#   검산) 두 개수를 더하면 14 가 되어야 합니다.
# [풀이 자리]
kinds = {}
for row in rows:
    kinds[row[4]] = kinds.get(row[4], 0) + 1
print(f"{kinds} | 종류 : {sorted(set(row[4] for row in rows))}")
# sorted 가나다순 - set 중복 제거 - row[4] for row in rows rows(전체 데이터)의 row 각 줄 데이터에서
# row[4] 승온 정상
print("=" * 60)


# ─────────────────────────────────────────────
# 문제 ③ [중급] 라인별로 나눠 재기 + 줄 수 검산
# ─────────────────────────────────────────────
# [쓰는 함수]
#   set() -> 중복을 지우고 종류만 남깁니다.
#   sorted() -> 줄 세운 새 리스트를 만듭니다.
#   round() -> 소수를 원하는 자리까지 반올림합니다.
#   float() -> 글자로 읽은 숫자를 계산할 수 있는 소수(float)로 바꿉니다.
#   sum() -> 숫자 묶음의 합을 구합니다.
# [문제]
#   라인(row[1])별로 온도 줄 수와 평균을 출력하세요. 라인 순서는 가나다(P1, P2, P3)순입니다.
#   형식: P1 : 줄 수 ..., 평균 ...   (평균은 round(..., 2))
#   마지막에 라인별 줄 수를 모두 더한 값과 전체 줄 수가 같은지 "검산: ... == ..." 로 출력하세요.
#   (라인 이름을 오타 내면 0줄이 되어도 오류가 안 나므로 합계로 확인합니다)
# [예상 결과]
#   P1 : 줄 수 5 , 평균 850.52
#   P2 : 줄 수 5 , 평균 854.66
#   P3 : 줄 수 4 , 평균 849.92
#   검산: 14 == 14
# [해설]
#   원리) 라인 이름마다 [온도 for row in rows if row[1] == 라인] 으로 나눠서 잽니다.
#   함정) 이름 오타는 오류 없이 0줄이 됩니다. 평균 계산에서 0 으로 나눠 ZeroDivisionError 가 날 수도 있습니다.
#   검산) 줄 수 합계 = 14 = 전체 줄 수.
# [풀이 자리]
line = sorted(set((row[1] for row in rows)))
# P1, P2, P3만 남기기
for name in line:
    temps = [float(row[2]) for row in rows if row[1] == name]
    print(f"{name} : 줄 수 {len(temps)}, 평균 {sum(temps) / len(temps):.2f}")
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ④ [중급] 평균에서 멀리 떨어진 수상한 줄 찾기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   abs() -> 부호를 떼고 크기(거리)만 줍니다.
#   round() -> 소수를 원하는 자리까지 반올림합니다.
#   float() -> 글자로 읽은 숫자를 계산할 수 있는 소수(float)로 바꿉니다.
#   sum() -> 숫자 묶음의 합을 구합니다.
# [문제]
#   온도 평균 avg 를 구하고, 각 온도가 평균에서 떨어진 거리 gaps = [abs(t - avg) ...] 의 평균을 spread(흩어진 정도)로 하세요.
#   온도가 평균에서 spread 의 2배보다 더 멀리 있는 줄을 far 로 모으고, 그 줄의 시각과 온도를 출력하세요.
#   먼저 "흩어진 정도 ...(round 2)"를 출력하고, 이어서 far 의 줄마다 "시각 온도" 를 한 줄씩 출력합니다.
# [예상 결과]
#   흩어진 정도 2.02
#   09:10 861.0
# [해설]
#   원리) 정답 칸(라벨) 없이 숫자만으로 "평소와 다른 줄"을 찾는 것이 이상 탐지입니다.
#   함정) abs() 를 빼면 평균보다 낮은 값은 음수라서 한쪽만 찾습니다.
#   검산) far 의 줄 수는 전체 14줄보다 훨씬 적어야 합니다.
# [풀이 자리]
avg_sum = [float(row[2]) for row in rows]
avg = round(sum(avg_sum) / len(avg_sum), 2)
gaps = [round(abs(a - avg), 2) for a in avg_sum]
spread = round(sum(gaps) / len(gaps), 2)

far = [row for row in rows if abs(float(row[2]) - avg) > spread * 2]
print(f"흩어진 정도 {spread}")
print(f"시각 {far[0][0]} / 온도 {far[0][2]}")
# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 빈 칸이 섞인 진동 평균: 건너뛰기 vs 0 으로 채우기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   .append() -> 리스트 맨 뒤에 값을 하나 붙입니다.
#   round() -> 소수를 원하는 자리까지 반올림합니다.
#   float() -> 글자로 읽은 숫자를 계산할 수 있는 소수(float)로 바꿉니다.
#   sum() -> 숫자 묶음의 합을 구합니다.
# [문제]
#   진동(row[3])에는 빈 칸("")이 있습니다. 빈 칸을 처리하는 두 방법으로 평균을 비교하세요.
#     방법 1) 건너뛰기: 빈 칸 줄을 빼고 vib_skip 에 모으기
#     방법 2) 0 으로 채우기: 빈 칸은 0.0 으로 넣어 vib_zero 에 모으기
#   빈 칸 개수 blank 도 세세요(blank += 1).
#   출력 (각 줄 평균은 round(..., 2)):
#     건너뛰기: 개수 ..., 평균 ...
#     0 채우기: 개수 ..., 평균 ...
#     차이 ...  (건너뛴 평균 - 0 채운 평균, round 2)
#     검산: 개수 ... + 빈 칸 ... == 전체 ...   (형식은 예상 결과 그대로)
# [예상 결과]
#   건너뛰기: 개수 12 , 평균 1.36
#   0 채우기: 개수 14 , 평균 1.16
#   차이 0.19
#   검산: 개수 12 + 빈 칸 2 == 전체 14
# [해설]
#   원리) 빈 칸은 0 이 아니라 "모르는 값"입니다. float("") 는 ValueError 가 납니다.
#   함정) 0 으로 채우면 평균이 내려갑니다. 어떻게 처리했는지는 보고서에 적어야 합니다.
#   검산) 건너뛴 개수 + 빈 칸 수 = 전체 줄 수, 0 채우기 개수 = 전체 줄 수.
# [풀이 자리]
count = 0
vib_skip = [float(row[3]) for row in rows if row[3] != ""]
vib_zero = []
for row in rows:
    if row[3] == "":
        count += 1
        row[3] = 0.0
    vib_zero.append(float(row[3]))
print(f"건너뛰기: 개수 {len(vib_skip)}, 평균 {sum(vib_skip) / len(vib_skip):.2f}")
print(f"0 채우기: 개수 {len(vib_zero)}, 평균 {sum(vib_zero) / len(vib_zero):.2f}")
print(
    f"평균 차이: {((sum(vib_skip) / len(vib_skip)) - (sum(vib_zero) / len(vib_zero))):.2f}"
)
print(f"검산 개수{len(vib_skip)} + 빈칸{count} = {len(vib_zero)}")
print("=" * 60)
# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# 풀이 자리에서 rows 를 바꿨어도 정답이 같게 나오도록 표를 새로 읽습니다.
rows = list(csv.reader(io.StringIO(TEXT)))[1:]

# ── 정답 ① ──
print("[정답 ①]")
temps = [float(row[2]) for row in rows]
print(f"평균 {sum(temps) / len(temps):.2f} / 최대 {max(temps)} / 최소 {min(temps)}")

# ── 정답 ② ──
print("[정답 ②]")
kinds = {}
for row in rows:
    kinds[row[4]] = kinds.get(row[4], 0) + 1
print(kinds, "| 종류:", sorted(set(row[4] for row in rows)))

# ── 정답 ③ ──
print("[정답 ③]")
lines = sorted(set(row[1] for row in rows))
total = 0
for line in lines:
    ts = [float(row[2]) for row in rows if row[1] == line]
    print(line, ": 줄 수", len(ts), ", 평균", round(sum(ts) / len(ts), 2))
    total += len(ts)
print("검산:", total, "==", len(rows))

# ── 정답 ④ ──
print("[정답 ④]")
temps = [float(row[2]) for row in rows]
avg = sum(temps) / len(temps)
gaps = [abs(t - avg) for t in temps]
spread = sum(gaps) / len(gaps)
far = [row for row in rows if abs(float(row[2]) - avg) > 2 * spread]
print("흩어진 정도", round(spread, 2))
for row in far:
    print(row[0], row[2])

# ── 정답 ⑤ ──
print("[정답 ⑤]")
vib_skip = []
vib_zero = []
blank = 0
for row in rows:
    if row[3] == "":
        blank += 1
        vib_zero.append(0.0)
    else:
        vib_skip.append(float(row[3]))
        vib_zero.append(float(row[3]))
m_skip = sum(vib_skip) / len(vib_skip)
m_zero = sum(vib_zero) / len(vib_zero)
print("건너뛰기: 개수", len(vib_skip), ", 평균", round(m_skip, 2))
print("0 채우기: 개수", len(vib_zero), ", 평균", round(m_zero, 2))
print("차이", round(m_skip - m_zero, 2))
print("검산: 개수", len(vib_skip), "+ 빈 칸", blank, "==", "전체", len(rows))
