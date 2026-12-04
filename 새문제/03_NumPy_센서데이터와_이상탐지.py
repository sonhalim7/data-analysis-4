# =====================================================================
#  03단원 새 문제 - NumPy 센서데이터와 이상 탐지   (초급 2 · 중급 2 · 고급 1)
# =====================================================================
#  이 단원에서 쓰는 문법
#    column_stack / vstack  - 1차원 센서 여러 개를 칸(열)으로 세우기 / 위아래로 쌓기
#    genfromtxt / isnan     - 빈 칸을 nan 으로 읽기 / nan 인 자리 찾기
#    nanmean / nanstd       - nan 을 빼고 재기 (몇 개로 나눈 값인지 확인)
#    정규화 · 표준화(Z-score) · 3시그마 · 사분위수(percentile) - 자 통일과 이상 고르기
#    convolve / diff / cumsum - 이동평균 / 차분 / 차분 되돌리기 검산
#  푸는 법: 각 문제 밑 [풀이 자리]에 직접 코드를 쓰고, 다 풀었으면 맨 아래 [정답 모음]과 비교하세요.
# =====================================================================

import io

import numpy as np

# [주의] io.StringIO(text) -> 글자 덩어리를 파일처럼 읽게 해 줍니다. 이 단원에서 안 배운 문법이지만, 데이터를 파일 없이 문제 안에 넣으려고 씁니다.
#        (파일 이름 자리에 넣으면 loadtxt/genfromtxt 가 글자 덩어리를 파일 내용처럼 읽습니다.)

np.set_printoptions(precision=2, suppress=True)

# 데이터 A: 유압 설비 12시점. 진동 칸 2곳이 비어 있습니다 (시점, 유온, 진동, 냉각효율)
TEXT_A = """시점,유온,진동,냉각효율
1,41.2,0.52,44.8
2,41.5,0.53,45.1
3,41.1,,44.9
4,41.8,0.55,45.4
5,42.0,0.54,45.0
6,41.6,,44.7
7,41.9,0.56,45.3
8,42.2,0.58,44.6
9,41.7,0.57,45.2
10,42.4,0.95,44.9
11,42.1,0.59,45.5
12,42.3,0.60,45.1
"""
A = np.genfromtxt(io.StringIO(TEXT_A), delimiter=",", skip_header=1)
tick = A[:, 0]
oil = A[:, 1]
vib = A[:, 2]
eff = A[:, 3]

# 데이터 B: 사출 사이클타임(초) 16시점. 튀는 값이 둘 있습니다 (시점, 사이클타임)
TEXT_B = """시점,사이클타임
1,20.4
2,20.6
3,20.5
4,20.7
5,20.5
6,20.8
7,20.6
8,20.9
9,40.0
10,20.7
11,20.6
12,20.8
13,20.5
14,20.7
15,90.0
16,20.6
"""
B = np.genfromtxt(io.StringIO(TEXT_B), delimiter=",", skip_header=1)
tick_b = B[:, 0]
ct = B[:, 1]

# 데이터 C: 문제 ⑤ 에서 직접 읽습니다 (시점, 유온, 압력). 유온 한 칸이 비어 있습니다
TEXT_C = """시점,유온,압력
1,60.1,150
2,60.4,151
3,60.2,150
4,60.9,152
5,61.0,151
6,,153
7,61.3,152
8,61.1,154
9,61.6,153
10,61.8,175
11,61.5,176
12,62.0,177
13,61.9,152
14,62.2,153
"""


# ─────────────────────────────────────────────
# 문제 ① [초급] 센서 세 개를 표 하나로
# ─────────────────────────────────────────────
# [쓰는 함수]
#   np.column_stack() -> 1차원 배열 여러 개를 칸(열)으로 세워 2차원 배열 하나로 만듭니다.
#   np.vstack() -> 1차원 배열 여러 개를 위아래로 쌓아 줄이 여럿인 배열로 만듭니다.
#   shape -> 배열의 (줄 수, 칸 수)를 알려 줍니다.
#   size -> 배열 안의 값이 모두 몇 개인지 알려 줍니다.
# [문제]
#   유온(oil), 진동(vib), 냉각효율(eff) 세 배열을 column_stack 으로 묶어 shape 와 size 를 찍으세요.
#   같은 세 배열을 vstack 으로 쌓은 shape 도 찍고, 마지막에 "검산: 12 x 3 = 36" 을 계산해서 찍으세요.
# [예상 결과]
#   column_stack shape (12, 3) / size 36
#   vstack shape (3, 12)
#   검산: 12 x 3 = 36
# [해설]
#   원리) column_stack 은 센서를 칸으로 세워 (줄=시점, 칸=센서) 모양을 만듭니다. vstack 은 센서가 줄이 됩니다.
#   함정) 오류 없이 모양만 달라지므로 합친 뒤에는 shape 를 꼭 봅니다.
#   검산) size 가 12 x 3 = 36 이면 값이 하나도 안 빠진 것입니다.
# [풀이 자리]
stack = np.column_stack([oil, vib, eff])
print("모양:", stack.shape, "크기:", stack.size)
v_stack = np.vstack([oil, vib, eff])
print("vstack 모양:", v_stack.shape)
print(f"검산 {stack.shape[0]} x {stack.shape[1]} = {stack.size}")
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ② [초급] 빈 칸을 세고 평균 내기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   np.isnan() -> 값마다 "nan 이야?" 를 물어 True/False 배열을 줍니다.
#   sum() -> True 를 1 로 세어 개수를 줍니다.
#   mean() -> 평균을 줍니다. nan 이 섞이면 결과도 nan 입니다.
#   np.nanmean() -> nan 을 빼고 평균을 줍니다.
# [문제]
#   진동(vib)의 빈 칸(nan) 개수를 찍으세요.
#   그냥 vib.mean() 과, nan 을 빼고 잰 평균을 소수 넷째 자리까지 나란히 찍으세요.
# [예상 결과]
#   빈 칸 개수: 2
#   mean nan / nanmean 0.5990
# [해설]
#   원리) isnan 으로 빈 칸을 찾고, 평균은 nan 을 빼는 nanmean 으로 냅니다.
#   함정) mean() 은 오류 없이 nan 을 줍니다. nan 이 보이면 어딘가 비었다는 신호입니다.
#   검산) 빈 칸은 12시점 중 2개이므로 nanmean 은 10개의 평균입니다.
# [풀이 자리]
print("빈칸 개수:", np.isnan(vib).sum())
print(
    "그냥 평균:",
    np.round(vib.mean(), 4),
    "/ nan을 뺸 평균",
    np.round(np.nanmean(vib), 4),
)
print("=" * 60)

# ─────────────────────────────────────────────
# 문제 ③ [중급] nan 이 조용히 빠지는 함정과 평균으로 채우기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   np.isnan() -> nan 인 자리만 True 로 알려 줍니다.
#   astype() -> 배열의 값을 다른 종류(예: 정수)로 바꿉니다.
#   np.where() -> 조건이 맞는 자리는 앞의 값으로, 아니면 뒤의 값으로 채운 새 배열을 줍니다.
#   np.nanmean() -> nan 을 빼고 평균을 줍니다.
#   np.nanstd() -> nan 을 빼고 표준편차를 줍니다.
#   std() -> 표준편차를 줍니다.
#   size -> 배열에 들어 있는 값의 전체 개수를 알려 줍니다. 괄호 없이 씁니다.
#   sum() -> 값을 모두 더합니다. 참/거짓에 쓰면 True 의 개수가 됩니다. axis 로 방향을 정할 수 있습니다.
# [문제]
#   ㉠ 진동이 0.6 보다 작은 개수와 0.6 이상인 개수를 각각 찍고, 둘의 합과 전체 개수(vib.size)도 찍으세요.
#   ㉡ 빈 칸이 난 시점(tick 값)을 정수로 찍으세요.
#   ㉢ 빈 칸을 nanmean 값으로 채운 filled 를 만들고, 채우기 전(nanstd)과 후(std)의 표준편차를
#      소수 넷째 자리까지 찍으세요. 남은 nan 개수도 찍으세요.
# [예상 결과]
#   0.6 미만 8 / 0.6 이상 2 / 합 10 / 전체 12
#   빈 칸 시점: [3 6]
#   표준편차 채우기 전 0.1195 / 후 0.1091
#   남은 nan: 0
# [해설]
#   원리) nan 은 어떤 비교에도 False 라서 조건으로 세면 조용히 빠집니다. 찾을 때는 isnan 을 씁니다.
#   함정) 평균으로 채우면 평균은 그대로인데 표준편차는 줄어듭니다. 이상 탐지 기준이 좁아집니다.
#   검산) 센 개수의 합이 전체와 다르면(10 != 12) 빠진 값이 있다는 뜻입니다.
# [풀이 자리]
small = [a for a in vib if a < 0.6]
big = [b for b in vib if b >= 0.6]
print(f"진동이 0.6보다 작은 개수 {len(small)} / 0.6 이상인 개수 {len(big)}")
print(
    f"둘의 합 = {len(small)} + {len(big)} = {len(small) + len(big)} / 전체 {len(vib)}"
)
num = []
for i in range(len(vib)):
    if np.isnan(vib[i]) == True:
        num.append(tick[i])
print("빈칸이 난 시점:", num)
filled = []
for i in range(len(vib)):
    if np.isnan(vib[i]) == True:
        filled.append(np.nanmean(vib))
    else:
        filled.append(vib[i])
print(
    f"채우기 전 표준 편차 {np.round(np.nanstd(vib), 4)} / 채운 후 표준펀차 {np.round(np.std(filled), 4)}"
)
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ④ [중급] 3시그마가 놓친 이상을 사분위수로 잡기
# ─────────────────────────────────────────────
# [쓰는 함수]
#   np.abs() -> 절댓값을 줍니다. 위로 튄 것과 아래로 튄 것을 같이 보려고 씁니다.
#   mean() -> 평균을 줍니다.
#   std() -> 표준편차를 줍니다. 이 단원은 N 으로 나누는 기본값을 씁니다.
#   np.median() -> 가운데 값(중앙값)을 줍니다.
#   np.percentile() -> "몇 % 자리의 값"을 꺼냅니다. [25, 75] 를 주면 1·3사분위수가 나옵니다.
#   astype() -> 배열의 값을 정수로 바꿉니다.
#   sum() -> 값을 모두 더합니다. 참/거짓에 쓰면 True 의 개수가 됩니다. axis 로 방향을 정할 수 있습니다.
# [문제]
#   사이클타임(ct)을 표준화(Z-score)해서 절댓값이 3 을 넘는 시점을 찍으세요(개수와 시점).
#   그다음 평균·표준편차·중앙값을 소수 둘째 자리까지 찍으세요.
#   마지막으로 사분위수 방식(q1 - 1.5 x IQR 보다 작거나 q3 + 1.5 x IQR 보다 큰 값)으로 찾은 개수와 시점도 찍으세요.
# [예상 결과]
#   3시그마 밖: 1 개 / 시점 [15]
#   평균 26.18 / 표준편차 17.13 / 중앙값 20.65
#   사분위수 밖: 2 개 / 시점 [ 9 15]
# [해설]
#   원리) Z = (값 - 평균) / 표준편차 로 "표준편차 몇 개만큼 떨어졌나"를 재고, 3 을 넘으면 이상으로 봅니다.
#   함정) 튀는 값 90 이 평균과 표준편차를 끌어올려 다른 이상(40)이 숨습니다. 중앙값과 평균 차이가 크면 의심하세요.
#   검산) 사분위수는 줄 세운 자리로만 재서 극단값에 안 끌려갑니다. 두 방법의 개수를 비교합니다.
# [풀이 자리]
# Z = (값 - 평균) / 표준편차
z_ct = (ct - ct.mean()) / ct.std()
print(f"3시그마 밖: {len(z_ct[abs(z_ct) > 3])}개 / 시점 {tick_b[abs(z_ct) > 3]}")
print(
    f"평균 {round(ct.mean(), 2)} / 표준편차 {round(ct.std(), 2)} / 중앙값 {np.median(ct)}"
)
# q1 - 1.5 x IQR / q3 + 1.5 x IQR q1 = percentize(25), q3 = percentize(75)
# iqr = q3 - q1
q1 = np.percentile(ct, 25)
q3 = np.percentile(ct, 75)
iqr = q3 - q1
small = q1 - 1.5 * iqr
big = q3 + 1.5 * iqr
print(
    f"사분위수 밖: {len(ct[(ct < small) | (ct > big)])}개 / 시점 {tick_b[(ct < small) | (ct > big)]}"
)
print("=" * 60)
# ─────────────────────────────────────────────
# 문제 ⑤ [고급] 읽기 → 채우기 → 이동평균과 차분 → 검산
# ─────────────────────────────────────────────
# [쓰는 함수]
#   io.StringIO() -> 글자 덩어리를 파일처럼 읽게 해 줍니다. (위 [주의] 참고)
#   np.genfromtxt() -> 빈 칸을 nan 으로 넣으며 파일을 읽습니다. 첫 줄 건너뛰기는 skip_header=1 입니다.
#   np.isnan() -> nan 인 자리만 True 로 알려 줍니다.
#   np.where() -> 조건이 맞는 자리는 앞의 값으로, 아니면 뒤의 값으로 채운 새 배열을 줍니다.
#   np.nanmean() -> nan 을 빼고 평균을 줍니다.
#   min() / max() -> 최솟값 / 최댓값을 줍니다.
#   np.convolve() -> 창을 밀며 계산합니다. np.ones(3) / 3 과 mode="valid" 로 3개씩 이동평균을 냅니다.
#   np.ones() -> 모든 칸이 1 인 배열을 줍니다.
#   np.diff() -> 바로 앞 값과의 차이를 줍니다. 14개면 13개가 나옵니다.
#   np.abs() -> 절댓값을 줍니다.
#   np.cumsum() -> 앞에서부터 차례로 더한 값을 줍니다.
#   np.allclose() -> 두 배열이 (소수 오차 안에서) 같은지 True/False 로 알려 줍니다.
#   astype() -> 배열의 값을 정수로 바꿉니다.
#   shape -> 배열의 모양(행, 열)을 알려 줍니다. 괄호 없이 씁니다.
#   size -> 배열에 들어 있는 값의 전체 개수를 알려 줍니다. 괄호 없이 씁니다.
# [문제]
#   TEXT_C 를 genfromtxt 로 읽어 시점(t), 유온(temp), 압력(p) 배열을 만드세요(첫 줄은 건너뜁니다).
#   ㉠ 읽은 shape 와 nan 개수를 찍으세요.
#   ㉡ 유온의 빈 칸을 nanmean 으로 채우고, 채운 유온을 0~1 로 정규화한 뒤 최솟값과 최댓값을 찍으세요.
#   ㉢ 채운 유온을 3개씩 이동평균 낸 개수를 찍고, "검산: 14 - 3 + 1 = 12" 를 계산해서 찍으세요.
#   ㉣ 압력의 차분에서 절댓값이 5 를 넘는 "뒤쪽 시점"(급변이 끝난 시점)을 정수로 찍으세요.
#   ㉤ 압력의 첫 값에 차분의 cumsum 을 더해 압력 2번째~끝과 같은지 np.allclose 로 찍으세요.
# [예상 결과]
#   shape (14, 3) / nan 1
#   정규화 최솟값 0.0 / 최댓값 1.0
#   이동평균 개수 12 / 검산: 14 - 3 + 1 = 12
#   압력 급변이 끝난 시점: [10 13]
#   차분 복원이 원래와 같나: True
# [해설]
#   원리) 읽기(genfromtxt) → 빈 칸 채우기 → 흐름은 이동평균, 급변은 차분으로 봅니다.
#   함정) 이동평균은 개수가 줄고(14 → 12), 차분은 한 개 적어서(14 → 13) 시점 번호가 어긋납니다. t[1:] 로 맞춥니다.
#   검산) 개수 공식(n - k + 1)과 차분을 cumsum 으로 되돌려 원래 값과 맞춰 봅니다.
# [풀이 자리]
data = np.genfromtxt(io.StringIO(TEXT_C), delimiter=",", skip_header=1)
t = data[:, 0]
temp = data[:, 1]
p = data[:, 2]
print("모양", data.shape, "/ 개수", np.isnan(data).sum())
temp = np.where(np.isnan(temp), np.nanmean(temp), temp)
# nan인곳은 nanmean, 아닌곳은 temp로 채우기
# 정규화 - 최솟값 0, 최댓값 1로 맞춤	(oil - oil.min()) / (oil.max() - oil.min())
temp_s = (temp - temp.min()) / (temp.max() - temp.min())
print(f"정규화 최댓값 {temp_s.max()} / 최소값 {temp_s.min()}")
# np.convolve	이동평균 계산 (창을 밀며 평균)	mode="valid"면 50개가 46개로 줄어요
temp_con = np.convolve(temp, np.ones(3) / 3, mode="valid")
# np.ones(3) / 3: [1/3, 1/3, 1/3] (약 [0.333, 0.333, 0.333]) 배열을 만듭니다.
# 각 원소에 1/3씩 가중치를 줘서 합치면 곧 평균이 됩니다.
print(f"3개씩 이동 평균 개수: {len(temp_con)}")

# np.diff() -> 바로 앞 값과의 차이를 줍니다. 14개면 13개가 나옵니다.
np_d = np.diff(p)
t_over = t[1:][abs(np_d) > 5]  # 뒤쪽 시점이므로 1부터 시작한다, 앞쪽이면 t[:-1]
print(t_over)
# =====================================================================
#  정답 모음  (다 풀고 나서 보세요)
# =====================================================================
# ── 정답 ① ──
print("[정답 ①]")
mix = np.column_stack([oil, vib, eff])
print("column_stack shape", mix.shape, "/ size", mix.size)
print("vstack shape", np.vstack([oil, vib, eff]).shape)
print("검산: 12 x 3 =", 12 * 3)

# ── 정답 ② ──
print("[정답 ②]")
print("빈 칸 개수:", np.isnan(vib).sum())
print("mean %s / nanmean %.4f" % (vib.mean(), np.nanmean(vib)))

# ── 정답 ③ ──
print("[정답 ③]")
low = (vib < 0.6).sum()
high = (vib >= 0.6).sum()
print("0.6 미만", low, "/ 0.6 이상", high, "/ 합", low + high, "/ 전체", vib.size)
print("빈 칸 시점:", tick[np.isnan(vib)].astype(int))
filled = np.where(np.isnan(vib), np.nanmean(vib), vib)
print("표준편차 채우기 전 %.4f / 후 %.4f" % (np.nanstd(vib), filled.std()))
print("남은 nan:", np.isnan(filled).sum())

# ── 정답 ④ ──
print("[정답 ④]")
zabs = np.abs((ct - ct.mean()) / ct.std())
print("3시그마 밖:", (zabs > 3).sum(), "개 / 시점", tick_b[zabs > 3].astype(int))
print("평균 %.2f / 표준편차 %.2f / 중앙값 %.2f" % (ct.mean(), ct.std(), np.median(ct)))
q1, q3 = np.percentile(ct, [25, 75])
iqr = q3 - q1
far = (ct < q1 - 1.5 * iqr) | (ct > q3 + 1.5 * iqr)
print("사분위수 밖:", far.sum(), "개 / 시점", tick_b[far].astype(int))

# ── 정답 ⑤ ──
print("[정답 ⑤]")
data = np.genfromtxt(io.StringIO(TEXT_C), delimiter=",", skip_header=1)
t = data[:, 0]
temp = data[:, 1]
p = data[:, 2]
print("shape", data.shape, "/ nan", np.isnan(data).sum())
temp = np.where(np.isnan(temp), np.nanmean(temp), temp)
norm = (temp - temp.min()) / (temp.max() - temp.min())
print("정규화 최솟값 %.1f / 최댓값 %.1f" % (norm.min(), norm.max()))
ma = np.convolve(temp, np.ones(3) / 3, mode="valid")
print("이동평균 개수", ma.size, "/ 검산: 14 - 3 + 1 =", 14 - 3 + 1)
gap = np.diff(p)
print("압력 급변이 끝난 시점:", t[1:][np.abs(gap) > 5].astype(int))
print("차분 복원이 원래와 같나:", np.allclose(p[0] + np.cumsum(gap), p[1:]))
