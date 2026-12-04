# =====================================================================
#  08단원 새 문제 - 이상치와 중복 데이터   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법
#    quantile 로 Q1·Q3 을 구하고 IQR 경계(1.5배)를 계산한다
#    Z-score 3시그마 = (값 - 평균) / 표준편차
#    clip(lower, upper) 로 경계 밖 값을 경계값으로 누르고, mask 로 빈 칸으로 바꾼다
#    duplicated / drop_duplicates 와 subset · keep
#    pd.crosstab 으로 경계 밖 여부와 상태 라벨을 맞대 본다
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
# =====================================================================

# ---- 데이터 준비 (미리 실행되는 코드입니다. 풀이 자리가 아닙니다) ----
import io
import pandas as pd

# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만, 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
text = """샷,사이클타임,압력,상태
1,21.0,210,0
2,21.4,212,0
3,21.2,211,0
4,21.2,211,0
5,22.0,213,0
6,21.8,212,0
7,22.4,214,0
8,21.6,211,0
8,21.6,211,0
9,22.1,213,0
10,21.9,212,0
11,,,0
12,,,1
13,22.5,215,0
14,21.7,212,0
15,23.0,216,0
15,23.4,217,0
16,22.3,214,0
17,48.5,260,1
18,21.5,211,0
19,22.8,215,0
20,21.1,210,0
21,92.0,300,1
22,21.3,211,0
"""
df = pd.read_csv(io.StringIO(text))  # 24줄 4열. 상태: 0=정상 1=이상
MEAS = ["사이클타임", "압력"]  # 측정값 열 두 개
cycle = df["사이클타임"]  # 자주 쓰는 열
# 이 표에는 일부러 넣은 것이 있습니다: 샷 8 이 똑같이 두 줄, 샷 15 가 값이 다르게 두 줄,
# 샷 11·12 는 측정값이 모두 빈 칸, 샷 3·4 는 샷은 다르지만 측정값이 같습니다.


# ─────────────────────────────────────────────
# 문제 ① [초급] IQR 경계 구하기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   quantile(0.25) -> 작은 순으로 세웠을 때 25% 자리의 값(Q1)을 줍니다. 0.75 를 쓰면 Q3 입니다.
#   round(값, 3) -> 소수 셋째 자리까지만 보여 줍니다(계산에는 영향 없음).
# [문제]
#   cycle(사이클타임 열)의 Q1, Q3 으로 IQR 을 구하고, 아래 경계와 위 경계(1.5배)를 구하세요.
#   아래 두 줄로 출력하세요(모두 round 3자리).
#     Q1 ... Q3 ... IQR ...
#     경계 ... ~ ...
# [예상 결과]
#   Q1 21.425 Q3 22.475 IQR 1.05
#   경계 19.85 ~ 24.05
# [해설]
#   원리) IQR = Q3 - Q1, 경계 = Q1 - 1.5 x IQR ~ Q3 + 1.5 x IQR 입니다.
#   함정) 빈 칸 2개는 말없이 빠지고 22개로 계산됩니다.
#   검산) 위 경계 22.475 + 1.5 x 1.05 = 24.05 입니다.
# [풀이 자리]
q1 = cycle.quantile(0.25)
q3 = cycle.quantile(0.75)
iqr = q3 - q1
print(f"Q1 {round(q1, 3)} Q3 {round(q3, 3)} IQR {round(iqr, 2)}")
print(f"경계 {round(q1 - 1.5 * iqr, 2)} ~ {round(q3 + 1.5 * iqr, 2)}")
# np = percentile 사용 pd = quantile
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ② [초급] 똑같은 줄 찾기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   duplicated() -> 앞에 같은 줄이 이미 있으면 참, 아니면 거짓인 열을 줍니다(두 번째 줄부터 참).
#   sum() -> 참거짓 열에서 참의 개수를 셉니다.
#   drop_duplicates() -> 중복 줄을 지운 새 표를 줍니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
# [문제]
#   df 에서 7열 전체가 똑같은 중복 줄이 몇 개인지 세고, 지운 뒤 줄 수를 출력하세요.
#     전체 중복: ... 줄
#     지운 뒤: ... 줄
# [예상 결과]
#   전체 중복: 1 줄
#   지운 뒤: 23 줄
# [해설]
#   원리) duplicated 는 두 번째로 나온 줄부터 참이라서 개수는 '지워질 줄 수'입니다.
#   함정) 샷 15 는 두 줄이지만 값이 달라서 전체 비교에서는 중복이 아닙니다.
#   검산) 24 - 1 = 23 입니다.
# [풀이 자리]

# duplicated() -> 앞에 같은 줄이 이미 있으면 참, 아니면 거짓인 열을 줍니다(두 번째 줄부터 참).
count = df.duplicated()
print("같은 열 개수", count.sum())
# drop_duplicates() -> 중복 줄을 지운 새 표를 줍니다.
new = df.drop_duplicates()
print("중복을 지운 후 줄 수", len(new))
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ③ [중급] 3시그마와 IQR 비교 (극단값이 기준을 흔드는 함정)
# ─────────────────────────────────────────────
# [쓰는 함수]
#   mean() -> 평균을 구합니다.
#   std() -> 표준편차(퍼진 정도)를 구합니다.
#   quantile() -> 분위수를 구합니다.
#   round() -> 소수 자리를 정해 보여 줍니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
#   sum() -> 값을 모두 더합니다. 참/거짓에 쓰면 True 의 개수가 됩니다. axis 로 방향을 정할 수 있습니다.
# [문제]
#   cycle 에서 이상치 후보 개수를 두 방법으로 세어 비교하세요.
#   (1) Z-score = (값 - 평균) / 표준편차 가 3 보다 크거나 -3 보다 작은 칸
#   (2) IQR 1.5배 경계 밖인 칸
#   출력 형식(평균·표준편차는 round 3자리):
#     평균 ... 표준편차 ...
#     Z-score 3시그마: ... 개
#     IQR 1.5배: ... 개
# [예상 결과]
#   평균 26.286 표준편차 15.746
#   Z-score 3시그마: 1 개
#   IQR 1.5배: 2 개
# [해설]
#   원리) Z-score 는 평균과 표준편차로 기준을 잡고, IQR 은 가운데 절반만 씁니다.
#   함정) 92.0 이 평균과 표준편차를 끌어올려서 자기 자신을 숨기고 48.5 는 놓칩니다.
#   검산) 48.5 의 Z-score 는 약 1.41 로 3 에 못 미칩니다.
# [풀이 자리]

z = (cycle - cycle.mean()) / cycle.std()
count = z[abs(z) > 3].count()
q1 = cycle.quantile(0.25)
q3 = cycle.quantile(0.75)
iqr = q3 - q1
num = cycle[cycle > iqr * 3].count()

print(f"평균 {round(cycle.mean(), 3)} / 표준편차 {round(cycle.std(), 3)}")
print(f"Z-score 3 시그마 {count}개")
print(f"IQR 1.5배 {num}개")
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ④ [중급] 중복 기준(subset)과 keep
# ─────────────────────────────────────────────
# [쓰는 함수]
#   duplicated(subset=열 목록) -> 고른 열만 비교해서 중복을 찾습니다.
#   drop_duplicates(subset=, keep=) -> 고른 열 기준으로 중복을 지웁니다. keep="last" 는 마지막 줄을 남깁니다.
#   loc[조건, 열이름] -> 조건이 참인 줄의 고른 열을 꺼냅니다.
#   tolis으로 t() -> 열을 파이썬 리스트로 바꿉니다.
#   sum() -> 참의 개수를 셉니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
# [문제]
#   (1) 샷 기준(subset=["샷"])과 측정 두 열 기준(subset=MEAS)의 중복 줄 수를 출력하세요.
#   (2) 측정 두 열 기준으로 중복인 줄의 샷 번호를 리스트로 출력하세요.
#   (3) 샷 기준중복을 지우되 마지막 줄을 남긴 표에서, 샷 15 의 사이클타임을 출력하세요.
#     샷 기준: ... 줄 / 측정 기준: ... 줄
#     측정 기준 중복의 샷: [...]
#     샷 15 사이클타임(keep last): ...
# [예상 결과]
#   샷 기준: 2 줄 / 측정 기준: 3 줄
#   측정 기준 중복의 샷: [4, 8, 12]
#   샷 15 사이클타임(keep last): [23.4]
# [해설]
#   원리) subset 이 '무엇을 같은 줄로 볼지'를 정하고, keep 이 '어느 줄을 남길지'를 정합니다.
#   함정) 측정 기준에는 빈 칸끼리 같다고 보는 샷 12 와, 샷이 달라 멀쩡한 샷 4 도 걸립니다. 진짜 중복은 샷 8 뿐입니다.
#   검산) 샷 기준 2줄 = 샷 8 과 샷 15 입니다.
# [풀이 자리]

# duplicated(subset=열 목록) -> 고른 열만 비교해서 중복을 찾습니다
shot = df.duplicated(subset=["샷"])
mea = df.duplicated(subset=MEAS)
print(f"샷 기준 중복 수 {shot.sum()} / 측정기준 {mea.sum()}")
# loc[조건, 열이름] -> 조건이 참인 줄의 고른 열을 꺼냅니다.
num = df.loc[mea, "샷"]
print(num.tolist())
# drop_duplicates(subset = 열 목록, keep ="last") 중복 줄을 지우고 마지막 줄을 남긴다
sho = df.drop_duplicates(subset="샷", keep="last")
print("샷 15 사이클타임", sho.loc[sho["샷"] == 15, "사이클타임"].tolist())
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 중복 제거 -> 경계 -> clip·mask -> 라벨 대조
# ─────────────────────────────────────────────
# [쓰는 함수]
#   drop_duplicates(subset=, keep=) -> 중복 줄을 지웁니다.
#   quantile() -> Q1·Q3 을 구합니다.
#   clip(lower=, upper=) -> 경계 밖 값을 경계값으로 눌러 담습니다. 줄은 안 지워집니다.
#   mask(조건) -> 조건이 참인 칸을 빈 칸(NaN)으로 바꿉니다.
#   isna() -> 빈 칸이면 참인 열을 줍니다.
#   max() -> 가장 큰 값을 줍니다.
#   pd.crosstab(A, B) -> 두 분류를 가로·세로로 놓고 줄 수를 센 표를 줍니다.
#   sum() -> 개수를 셉니다.
#   int() -> NumPy 숫자 타입(np.int64)을 일반 파이썬 정수(int)로 바꿉니다.
#   round() -> 소수 자리를 정해 반올림합니다.
# [문제]
#   순서를 지켜서 하세요(중복 먼저, 경계는 그다음).
#   (1) 샷 기준으로 중복을 지우고 마지막 줄을 남긴 표 clean 을 만들어 줄 수를 출력하세요.
#   (2) clean 의 사이클타임으로 IQR 1.5배 경계를 구하고, 경계 밖 칸 수를 출력하세요.
#   (3) clip 한 열의 최댓값(round 3자리)과, mask 한 열의 빈 칸 수(원래 빈 칸 수 포함)를 출력하세요.
#   (4) pd.crosstab(경계 밖 여부, 상태)를 출력하고, 표 숫자의 합이 clean 줄 수와 같은지(True/False) 출력하세요.
# [예상 결과]
#   줄 수: 22
#   경계 밖: 2 개
#   clip 최댓값: 24.0 / mask 빈 칸: 4 개
#   상태      0  1
#   사이클타임
#   False  19  1
#   True    0  2
#   교차표 합 == 줄 수: True
# [해설]
#   원리) 중복을 먼저 지워야 같은 값이 두 번 세어져 Q1·Q3 이 흔들리는 일이 없습니다.
#   함정) 빈 칸 줄(샷 11·12)은 크기 비교가 거짓이라 '경계 밖 아님'에 섞입니다. 상태 1 인 샷 12 가 그쪽에 있습니다.
#   검산) 교차표 숫자의 합 = clean 줄 수 22 입니다.
# [풀이 자리]

clean = df.drop_duplicates(subset=["샷"], keep="last")
print("clean 줄 수", len(clean))
q1 = clean["사이클타임"].quantile(0.25)
q3 = clean["사이클타임"].quantile(0.75)
iqr = q3 - q1
up = q3 + 1.5 * iqr
low = q1 - 1.5 * iqr
ran = (clean["사이클타임"] < low) | (clean["사이클타임"] > up)
print(
    f"경계 밖 칸 수 {((clean['사이클타임'] < low) | (clean['사이클타임'] > up)).sum()}"
)
# clip(lower=, upper=) -> 경계 밖 값을 경계값으로 눌러 담습니다. 줄은 안 지워집니다.
clip = clean["사이클타임"].clip(lower=low, upper=up)
mas = clean["사이클타임"].mask((clean["사이클타임"] < low) | (clean["사이클타임"] > up))
print(f"clip 최댓값 : {round(clip.max(), 0)} / mask 빈 값 {mas.isna().sum()}")
# mask(조건) -> 조건이 참인 칸을 빈 칸(NaN)으로 바꿉니다.
cross = pd.crosstab(ran, clean["상태"])
print(f"crosstab 합 {cross.sum().sum()} / clean 줄 수 {len(clean)}")
print("=" * 60)

# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# ── 정답 ① ──
print("[정답 ①]")
q1 = cycle.quantile(0.25)
q3 = cycle.quantile(0.75)
iqr = q3 - q1
print("Q1", round(q1, 3), "Q3", round(q3, 3), "IQR", round(iqr, 3))
print("경계", round(q1 - 1.5 * iqr, 3), "~", round(q3 + 1.5 * iqr, 3))

# ── 정답 ② ──
print("[정답 ②]")
print("전체 중복:", int(df.duplicated().sum()), "줄")
print("지운 뒤:", len(df.drop_duplicates()), "줄")

# ── 정답 ③ ──
print("[정답 ③]")
z = (cycle - cycle.mean()) / cycle.std()
q1 = cycle.quantile(0.25)
q3 = cycle.quantile(0.75)
low = q1 - 1.5 * (q3 - q1)
high = q3 + 1.5 * (q3 - q1)
print("평균", round(cycle.mean(), 3), "표준편차", round(cycle.std(), 3))
print("Z-score 3시그마:", int(((z > 3) | (z < -3)).sum()), "개")
print("IQR 1.5배:", int(((cycle < low) | (cycle > high)).sum()), "개")

# ── 정답 ④ ──
print("[정답 ④]")
dup_shot = df.duplicated(subset=["샷"])
dup_meas = df.duplicated(subset=MEAS)
print("샷 기준:", int(dup_shot.sum()), "줄 / 측정 기준:", int(dup_meas.sum()), "줄")
print("측정 기준 중복의 샷:", df.loc[dup_meas, "샷"].tolist())
last = df.drop_duplicates(subset=["샷"], keep="last")
print("샷 15 사이클타임(keep last):", last.loc[last["샷"] == 15, "사이클타임"].tolist())

# ── 정답 ⑤ ──
print("[정답 ⑤]")
clean = df.drop_duplicates(subset=["샷"], keep="last")
c = clean["사이클타임"]
q1 = c.quantile(0.25)
q3 = c.quantile(0.75)
low = q1 - 1.5 * (q3 - q1)
high = q3 + 1.5 * (q3 - q1)
far = (c < low) | (c > high)
print("줄 수:", len(clean))
print("경계 밖:", int(far.sum()), "개")
print(
    "clip 최댓값:",
    round(c.clip(lower=low, upper=high).max(), 3),
    "/ mask 빈 칸:",
    int(c.mask(far).isna().sum()),
    "개",
)
table = pd.crosstab(far, clean["상태"])
print(table)
print("교차표 합 == 줄 수:", int(table.sum().sum()) == len(clean))
